"""HTTP JSON fetch with custom User-Agent, polite spacing, and backoff (stdlib).

Two kinds of retry:
- throttling (HTTP 429, or a payload `retry_if` flags, e.g. the archive's 422 "slow down"):
  wait until the server's reset time (X-Ratelimit-Reset / Retry-After) when given, else
  exponential backoff. Throttling is expected, so it has its own generous retry budget.
- errors (5xx, network): exponential backoff, MAX_RETRIES attempts.
"""
import json
import time
import urllib.error
import urllib.request

from config import USER_AGENT

MAX_RETRIES = 6          # for 5xx / network errors
MAX_THROTTLE_WAITS = 40  # for rate-limit responses
BASE_DELAY = 2.0         # seconds; doubles each retry
MAX_DELAY = 120.0

_last_request = 0.0


def _server_wait(headers) -> float | None:
    for key in ("Retry-After", "X-Ratelimit-Reset"):
        value = headers.get(key) if headers else None
        if value:
            try:
                return float(value)
            except ValueError:
                pass
    return None


def request_json(req: urllib.request.Request, retry_if=None, min_interval: float = 1.0) -> dict:
    """Send req (User-Agent added if missing) and return decoded JSON.

    retry_if: optional predicate on a decoded payload; True means "throttled, retry".
    min_interval: minimum seconds between consecutive requests from this process.
    """
    global _last_request
    if not req.has_header("User-agent"):
        req.add_header("User-Agent", USER_AGENT)
    errors = throttles = 0
    delay = BASE_DELAY
    while True:
        wait = min_interval - (time.monotonic() - _last_request)
        if wait > 0:
            time.sleep(wait)
        _last_request = time.monotonic()
        headers, payload, status = None, None, 200
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                headers = resp.headers
                payload = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            status, headers = err.code, err.headers
            body = err.read().decode("utf-8", errors="replace")
            try:
                payload = json.loads(body)
            except ValueError:
                payload = {"error": body[:300]}
        except (urllib.error.URLError, TimeoutError) as err:
            errors += 1
            if errors > MAX_RETRIES:
                raise
            print(f"  network error ({err}); backing off {delay:.0f}s")
            time.sleep(delay)
            delay = min(delay * 2, MAX_DELAY)
            continue

        throttled = status == 429 or (retry_if is not None and isinstance(payload, dict) and retry_if(payload))
        if throttled:
            throttles += 1
            if throttles > MAX_THROTTLE_WAITS:
                raise RuntimeError(f"still throttled after {MAX_THROTTLE_WAITS} waits: {req.full_url}")
            server = _server_wait(headers)
            sleep_for = server + 2 if server is not None else delay
            if server is None:
                delay = min(delay * 2, MAX_DELAY)
            print(f"  throttled (HTTP {status}); waiting {sleep_for:.0f}s")
            time.sleep(sleep_for)
            continue
        if 500 <= status < 600:
            errors += 1
            if errors > MAX_RETRIES:
                raise RuntimeError(f"HTTP {status} for {req.full_url}: {payload}")
            print(f"  HTTP {status}; backing off {delay:.0f}s")
            time.sleep(delay)
            delay = min(delay * 2, MAX_DELAY)
            continue
        if status != 200:
            raise RuntimeError(f"HTTP {status} for {req.full_url}: {payload}")
        return payload
