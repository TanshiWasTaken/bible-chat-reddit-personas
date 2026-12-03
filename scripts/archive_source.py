"""Arctic Shift Reddit archive source (DECISIONS.md D8).

Requests only whitelisted fields (config.KEEP_FIELDS) so author/username data is never
transferred, then whitelists again on ingestion as a second guard.
"""
import urllib.parse
import urllib.request

from config import KEEP_FIELDS, WINDOW_END, WINDOW_START
from http_utils import request_json

API_URL = "https://arctic-shift.photon-reddit.com/api/posts/search"
N_SLICES = 24          # ~15-day slices across the window, for spread over the year
PER_SLICE = 40         # posts per request; kept small so the archive's budget lasts
MIN_INTERVAL = 8.0     # seconds between requests (archive allows only a few per minute)


def window_slices(n: int = N_SLICES) -> list:
    step = (WINDOW_END - WINDOW_START) / n
    return [(WINDOW_START + step * i, WINDOW_START + step * (i + 1)) for i in range(n)]


def fetch_slice(subreddit: str, start, end, limit: int = PER_SLICE) -> list:
    params = {
        "subreddit": subreddit,
        "after": int(start.timestamp()),
        "before": int(end.timestamp()),
        "limit": limit,
        "sort": "desc",
        "fields": ",".join(KEEP_FIELDS),
    }
    req = urllib.request.Request(f"{API_URL}?{urllib.parse.urlencode(params)}")
    payload = request_json(
        req,
        retry_if=lambda p: "timeout" in str(p.get("error") or "").lower(),
        min_interval=MIN_INTERVAL,
    )
    if payload.get("error"):
        raise RuntimeError(f"archive error for r/{subreddit}: {payload['error']}")
    return [strip_post(p) for p in payload.get("data") or []]


def strip_post(post: dict) -> dict:
    """Whitelist fields so author/username/flair data is never stored."""
    return {key: post.get(key) for key in KEEP_FIELDS}
