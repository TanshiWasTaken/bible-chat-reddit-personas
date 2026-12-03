"""Check whether candidate source posts are still live on Reddit.

Reddit blocks unauthenticated scripts and its own API is heavily limited, so this uses
the Redditapis HTTP API (https://docs.redditapis.com/docs/). The key comes from the
environment or from the gitignored `.env` file in the repo root, as `API=...`.

Two steps:
1. Bulk lookup (`/api/reddit/by_id`, up to 100 posts per call). A post whose body reads
   `[deleted]` or `[removed]` is marked dead.
2. Any post the bulk lookup did not return gets one visibility call
   (`/api/reddit/post/:id/visibility`). Only Reddit's own removal marker (`removed: true`)
   marks it dead; "not visible in the author's listing" alone does not, because the URL
   still opens.

Statuses written to `data/filtered/source_status.json`: `live`, `deleted`, `removed`,
`unresolved` (could not be decided; reported, not excluded). Only the post id, body
placeholder and removal fields are read. Author fields in the responses are never read
or stored. `select_posts.py` excludes posts marked `deleted` or `removed`.

To keep API use down, only candidates that already pass every selection filter in
select_posts.py are checked, and posts with a recorded status are skipped.

Usage (from scripts/):
    python check_live.py                   # check fit candidates not checked yet
    python check_live.py --all             # re-check every fit candidate
    python check_live.py --mark-dead ID,ID # record posts confirmed gone by hand (no API)
"""
import os
import sys
import urllib.request
from datetime import datetime, timezone

from config import CANDIDATES_PATH, ROOT, SOURCE_STATUS_PATH
from http_utils import request_json
from io_utils import read_json, write_json

BASE_URL = "https://api.redditapis.com/api/reddit"
BATCH = 100       # by_id accepts up to 100 fullnames per call
DEAD = ("deleted", "removed")


def load_key() -> str:
    key = os.environ.get("API")
    dotenv = ROOT / ".env"
    if not key and dotenv.exists():
        for line in dotenv.read_text(encoding="utf-8").splitlines():
            name, sep, value = line.partition("=")
            if sep and name.strip() == "API" and not line.lstrip().startswith("#"):
                key = value.strip().strip('"').strip("'")
    if not key:
        raise SystemExit("set API=<redditapis key> in the environment or .env")
    return key


def get(path: str, key: str) -> dict:
    req = urllib.request.Request(f"{BASE_URL}/{path}", headers={"Authorization": f"Bearer {key}"})
    return request_json(req, min_interval=1.0)


def status_from_body(post: dict) -> str:
    body = (post.get("text") or "").strip()
    if body == "[deleted]":
        return "deleted"
    if body == "[removed]":
        return "removed"
    return "live"


def status_from_visibility(result: dict) -> str:
    if result.get("removed") is True:
        return "deleted" if result.get("removal_marker") == "deleted" else "removed"
    if result.get("verdict") in ("live", "not_visible"):
        return "live"  # the post resolves by id, so its URL still opens
    return "unresolved"


def check(ids: list, key: str) -> dict:
    status, missing = {}, []
    for start in range(0, len(ids), BATCH):
        chunk = ids[start:start + BATCH]
        payload = get("by_id/" + ",".join(f"t3_{i}" for i in chunk), key)
        for post in payload.get("posts", []):
            status[post.get("id")] = status_from_body(post)
        missing += [i for i in chunk if i not in status]
    for i in missing:
        try:
            status[i] = status_from_visibility(get(f"post/{i}/visibility", key))
        except RuntimeError as err:
            print(f"  {i}: visibility check failed ({str(err)[:80]})")
            status[i] = "unresolved"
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

    import select_posts as sp  # local import: select_posts reads the status file too
    fit, _ = sp.enrich(read_json(CANDIDATES_PATH), sp.load_raw(), use_status=False)
    done = read_json(SOURCE_STATUS_PATH)["posts"] if SOURCE_STATUS_PATH.exists() else {}
    ids = [c["id"] for c in fit if "--all" in sys.argv or c["id"] not in done]
    print(f"{len(fit)} fit candidates; checking {len(ids)}")
    if not ids:
        return 0
    status = check(ids, load_key())
    save(status)
    counts = {s: sum(1 for v in status.values() if v == s) for s in ("live", *DEAD, "unresolved")}
    print(f"checked {len(ids)}: {counts}")
    for i, s in sorted(status.items()):
        if s != "live":
            print(f"  {i}: {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
