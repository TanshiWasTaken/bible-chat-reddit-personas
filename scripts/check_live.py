"""Check whether candidate source posts are still live on Reddit.

Reddit blocks unauthenticated scripts, so this uses the official API with an app-only
token (client-credentials grant). Credentials come from the environment or from the
gitignored `.env` file in the repo root:

    REDDIT_CLIENT_ID=...
    REDDIT_CLIENT_SECRET=...

The result is written to `data/filtered/source_status.json` as one status per post id
(`live`, `deleted`, `removed` or `unavailable`). Only the id, removal markers and the
post body's deletion placeholder are inspected; author and other identity fields are
never read or stored. `select_posts.py` excludes every post whose status is not `live`.

Usage (from scripts/):
    python check_live.py                   # check every candidate via the API
    python check_live.py --mark-dead ID,ID # record posts confirmed gone by hand (no API)
"""
import base64
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

from config import CANDIDATES_PATH, ROOT, SOURCE_STATUS_PATH
from http_utils import request_json
from io_utils import read_json, write_json

TOKEN_URL = "https://www.reddit.com/api/v1/access_token"
INFO_URL = "https://oauth.reddit.com/api/info"
BATCH = 100  # /api/info accepts up to 100 fullnames per call


def load_credentials() -> tuple:
    env = dict(os.environ)
    dotenv = ROOT / ".env"
    if dotenv.exists():
        for line in dotenv.read_text(encoding="utf-8").splitlines():
            key, sep, value = line.partition("=")
            if sep and not line.lstrip().startswith("#"):
                env.setdefault(key.strip(), value.strip().strip('"').strip("'"))
    cid, secret = env.get("REDDIT_CLIENT_ID"), env.get("REDDIT_CLIENT_SECRET")
    if not cid or not secret:
        raise SystemExit("set REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET (environment or .env)")
    return cid, secret


def get_token(cid: str, secret: str) -> str:
    auth = base64.b64encode(f"{cid}:{secret}".encode("utf-8")).decode("ascii")
    req = urllib.request.Request(
        TOKEN_URL,
        data=urllib.parse.urlencode({"grant_type": "client_credentials"}).encode("utf-8"),
        headers={"Authorization": f"Basic {auth}"},
        method="POST",
    )
    payload = request_json(req)
    if "access_token" not in payload:
        raise SystemExit(f"token request failed: {payload.get('error', payload)}")
    return payload["access_token"]


def classify(post: dict) -> str:
    """Status from removal markers only; author fields are deliberately ignored."""
    category = post.get("removed_by_category")
    body = (post.get("selftext") or "").strip()
    if category == "deleted" or body == "[deleted]":
        return "deleted"
    if category or body == "[removed]":
        return "removed"
    return "live"


def check(ids: list, token: str) -> dict:
    status = {}
    for start in range(0, len(ids), BATCH):
        chunk = ids[start:start + BATCH]
        query = urllib.parse.urlencode({"id": ",".join(f"t3_{i}" for i in chunk), "raw_json": 1})
        req = urllib.request.Request(f"{INFO_URL}?{query}", headers={"Authorization": f"bearer {token}"})
        payload = request_json(req, min_interval=1.0)
        for child in payload.get("data", {}).get("children", []):
            post = child.get("data", {})
            status[post.get("id")] = classify(post)
        for i in chunk:
            status.setdefault(i, "unavailable")  # not returned at all (e.g. banned subreddit)
    return status


def save(status: dict) -> None:
    previous = read_json(SOURCE_STATUS_PATH)["posts"] if SOURCE_STATUS_PATH.exists() else {}
    merged = {**previous, **status}
    write_json(SOURCE_STATUS_PATH, {
        "checked_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "posts": dict(sorted(merged.items())),
    })


def main() -> int:
    if "--mark-dead" in sys.argv:
        ids = [i.strip() for i in sys.argv[sys.argv.index("--mark-dead") + 1].split(",") if i.strip()]
        save({i: "deleted" for i in ids})
        print(f"marked {len(ids)} post(s) deleted in {SOURCE_STATUS_PATH.name}")
        return 0

    ids = [c["id"] for c in read_json(CANDIDATES_PATH)]
    status = check(ids, get_token(*load_credentials()))
    save(status)
    gone = {i: s for i, s in status.items() if s != "live"}
    print(f"checked {len(ids)} candidates: {len(ids) - len(gone)} live, {len(gone)} not live")
    for i, s in sorted(gone.items()):
        print(f"  {i}: {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
