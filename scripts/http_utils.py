"""HTTP JSON fetch with custom User-Agent, polite spacing, and exponential backoff (stdlib)."""
import json
import time
import urllib.error
import urllib.request

from config import USER_AGENT

MAX_RETRIES = 6
BASE_DELAY = 2.0      # seconds; doubles each retry
MIN_INTERVAL = 1.0    # polite spacing between requests

_last_request = 0.0


def request_json(req: urllib.request.Request, retry_if=None) -> dict:
    """Send req (User-Agent added if missing); back off on 429/5xx/network errors.

    retry_if: optional predicate on the decoded payload; True means "rate-limited in-body,
    back off and retry" (some APIs report throttling inside a 200/4xx JSON body).
    """
    global _last_request
    if not req.has_header("User-agent"):
        req.add_header("User-Agent", USER_AGENT)
    delay = BASE_DELAY
    for attempt in range(MAX_RETRIES + 1):
        wait = MIN_INTERVAL - (time.monotonic() - _last_request)
        if wait > 0:
            time.sleep(wait)
        _last_request = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                remaining = resp.headers.get("X-Ratelimit-Remaining")
                reset = resp.headers.get("X-Ratelimit-Reset")
                if remaining is not None and reset is not None and float(remaining) < 2:
                    time.sleep(min(float(reset), 120) + 1)
                payload = json.loads(resp.read().decode("utf-8"))
            if retry_if and retry_if(payload) and attempt < MAX_RETRIES:
                print(f"  throttled in body; backing off {delay:.0f}s (attempt {attempt + 1})")
                time.sleep(delay)
                delay *= 2
                continue
            return payload
        except urllib.error.HTTPError as err:
            body = err.read().decode("utf-8", errors="replace")
            try:
                payload = json.loads(body)
            except ValueError:
                payload = None
            if retry_if and isinstance(payload, dict) and retry_if(payload):
                retryable = True
            else:
                retryable = err.code == 429 or 500 <= err.code < 600
            if not retryable or attempt == MAX_RETRIES:
                raise RuntimeError(f"HTTP {err.code} for {req.full_url}: {body[:300]}") from err
            retry_after = err.headers.get("Retry-After") or err.headers.get("X-Ratelimit-Reset")
            try:
                sleep_for = max(delay, float(retry_after)) if retry_after else delay
            except ValueError:
                sleep_for = delay
            print(f"  HTTP {err.code}; backing off {sleep_for:.0f}s (attempt {attempt + 1})")
            time.sleep(sleep_for)
            delay *= 2
        except (urllib.error.URLError, TimeoutError):
            if attempt == MAX_RETRIES:
                raise
            print(f"  network error; backing off {delay:.0f}s (attempt {attempt + 1})")
            time.sleep(delay)
            delay *= 2
    raise RuntimeError("unreachable")
