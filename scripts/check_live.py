"""Check whether candidate source posts are still live on Reddit.

Reddit blocks unauthenticated scripts and its own API is heavily limited, so this uses
the Redditapis HTTP API (https://docs.redditapis.com/docs/). The key comes from the
environment or from the gitignored `.env` file in the repo root, as `API=...`.

Two steps:
1. Bulk lookup (`/api/reddit/by_id`, up to 100 posts per call). A post whose body reads
   `[deleted]` or `[removed]` is marked dead. Under load the API truncates the response and
   lists the posts it skipped in `meta.unread_fullnames` ("they may well exist; ask again"):
   those are asked for again in further bulk calls, up to UNREAD_PASSES times, and any still
   unread are recorded as `unresolved`, never as dead.
2. Any post the bulk lookup reports as missing (not returned and not merely unread) gets one
   visibility call
   (`/api/reddit/post/:id/visibility`). Only Reddit's own removal marker (`removed: true`)
   marks it dead; "not visible in the author's listing" alone does not, because the URL
   still opens.

Statuses written to `data/filtered/source_status.json`: `live`, `deleted`, `removed`,
`unresolved` (could not be decided; reported, not excluded). Only the post id, body
placeholder and removal fields are read. Author fields in the responses are never read
or stored. `select_posts.py` excludes posts marked `deleted` or `removed`.

To keep API use down, only candidates that already pass every selection filter in
select_posts.py are checked, and posts with a recorded status are skipped unless a re-check
is asked for.

Usage (from the repo root or scripts/):
    python scripts/check_live.py                   # check fit candidates not checked yet
    python scripts/check_live.py --selected        # re-check the 100 selected persona sources
    python scripts/check_live.py --all             # re-check every fit candidate
    python scripts/check_live.py --mark-dead ID,ID # record posts confirmed gone by hand (no API)

After --selected finds a dead source, run select_posts.py to refill that slot and rewrite
the persona.
"""
import os
import sys
import urllib.request
from datetime import datetime, timezone

from config import CANDIDATES_PATH, ROOT, SELECTED_PATH, SOURCE_STATUS_PATH
from http_utils import request_json
from io_utils import read_json, write_json

BASE_URL = "https://api.redditapis.com/api/reddit"
BATCH = 100       # by_id accepts up to 100 fullnames per call
UNREAD_PASSES = 5 # extra by_id passes for posts a truncated response left unread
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
    status, missing, pending = {}, [], list(ids)
    for attempt in range(1 + UNREAD_PASSES):
        unread = []
        for start in range(0, len(pending), BATCH):
            chunk = pending[start:start + BATCH]
            payload = get("by_id/" + ",".join(f"t3_{i}" for i in chunk), key)
            for post in payload.get("posts", []):
                status[post.get("id")] = status_from_body(post)
            skipped = {f.removeprefix("t3_") for f in (payload.get("meta") or {}).get("unread_fullnames") or []}
            for i in chunk:
                if i not in status:
                    (unread if i in skipped else missing).append(i)
        if not unread:
            break
        if attempt < UNREAD_PASSES:
            print(f"  API truncated the response: {len(unread)} post(s) not read yet, asking again")
        pending = unread
    for i in unread:
        status[i] = "unresolved"  # the API never read it; says nothing about whether it's live
    if unread:
        print(f"  {len(unread)} post(s) still unread after {UNREAD_PASSES} extra passes; "
              "marked unresolved, run again later")
    for i in missing:
        try:
            status[i] = status_from_visibility(get(f"post/{i}/visibility", key))
        except RuntimeError as err:
            print(f"  {i}: visibility check failed ({str(err)[:80]})")
            status[i] = "unresolved"
    return status


def save(status: dict) -> None:
    previous = read_json(SOURCE_STATUS_PATH)["posts"] if SOURCE_STATUS_PATH.exists() else {}
    # An unresolved result never replaces an earlier answer (it would un-mark a dead post).
    merged = {**previous, **{i: s for i, s in status.items()
                             if s != "unresolved" or i not in previous}}
    write_json(SOURCE_STATUS_PATH, {
        "checked_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "posts": dict(sorted(merged.items())),
    })


def main() -> int:
    sys.stdout.reconfigure(line_buffering=True)  # show progress even when piped to a file
    if "--mark-dead" in sys.argv:
        ids = [i.strip() for i in sys.argv[sys.argv.index("--mark-dead") + 1].split(",") if i.strip()]
        save({i: "deleted" for i in ids})
        print(f"marked {len(ids)} post(s) deleted in {SOURCE_STATUS_PATH.name}")
        return 0

    done = read_json(SOURCE_STATUS_PATH)["posts"] if SOURCE_STATUS_PATH.exists() else {}
    persona_of = {}
    if "--selected" in sys.argv:
        selected = read_json(SELECTED_PATH)
        persona_of = {s["id"]: s["persona_id"] for s in selected}
        ids = list(persona_of)
        print(f"re-checking all {len(ids)} selected persona sources")
    else:
        import select_posts as sp  # local import: select_posts reads the status file too
        fit, _ = sp.enrich(read_json(CANDIDATES_PATH), sp.load_raw(), use_status=False)
        recheck = "--all" in sys.argv
        ids = [c["id"] for c in fit if recheck or c["id"] not in done]
        skipped = len(fit) - len(ids)
        print(f"{len(fit)} fit candidates: {skipped} already have a status (skipped), "
              f"checking {len(ids)}")
        if not ids:
            print("nothing to check, so no API calls were made. To re-check, use --selected "
                  "(the 100 persona sources) or --all (every fit candidate).")
            return 0

    status = check(ids, load_key())
    save(status)
    counts = {s: sum(1 for v in status.values() if v == s) for s in ("live", *DEAD, "unresolved")}
    print(f"checked {len(ids)}: {counts}")
    for i, s in sorted(status.items(), key=lambda kv: (persona_of.get(kv[0], ""), kv[0])):
        if s != "live":
            label = f"{persona_of[i]} " if i in persona_of else ""
            print(f"  {label}{i}: {s}")
    changed = [i for i, s in status.items() if i in done and done[i] != s]
    if changed:
        print("status changed since the last check: "
              + ", ".join(f"{i} {done[i]} -> {status[i]}" for i in sorted(changed)))
    if persona_of and any(s in DEAD for s in status.values()):
        print("dead persona sources found: run scripts/select_posts.py to refill those slots, "
              "then rewrite the affected personas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
