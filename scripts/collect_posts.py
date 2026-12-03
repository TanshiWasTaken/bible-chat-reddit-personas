"""Collect Reddit problem posts, filter, select ~150 candidates, write report.

Usage:
    python scripts/collect_posts.py            # fetch (cached per slice) + filter + select
    python scripts/collect_posts.py --refresh  # ignore cached raw slices and refetch
    python scripts/collect_posts.py --extend struggle=120,sceptical=200,faith_growth=200
        # keep candidates.json as is and append up to N new posts per segment from the
        # cached raw slices (no fetching); the collection report is left unchanged

Outputs:
    data/raw/arctic_shift/<sub>/*.jsonl  raw slices (author fields never fetched; gitignored)
    data/filtered/candidates.json        PII-free candidate index (committed)
    docs/collection_report.md            filter drop-off counts (committed)
"""
import argparse
import hashlib
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone

import archive_source
from config import (
    CANDIDATES_PATH, COLLECTION_REPORT_PATH, FAITH_SUBS, MAX_PER_SUBREDDIT,
    RAW_DIR, SEGMENT_SHARES, STRUGGLE_SUBS, SUBREDDITS, TARGET_CANDIDATES,
    WINDOW_END, WINDOW_START,
)
from io_utils import read_json, read_jsonl, write_json, write_jsonl, write_text
import post_filters as pf

RAW_ARCHIVE_DIR = RAW_DIR / "arctic_shift"


# --- Fetch ---------------------------------------------------------------------
def fetch_all(refresh: bool) -> dict:
    """Return {subreddit: [posts]} using cached raw slices where present."""
    by_sub = {}
    slices = archive_source.window_slices()
    for sub in SUBREDDITS:
        posts = []
        for start, end in slices:
            path = RAW_ARCHIVE_DIR / sub / f"{start:%Y%m%d}_{end:%Y%m%d}_n{archive_source.PER_SLICE}.jsonl"
            if path.exists() and not refresh:
                rows = read_jsonl(path)
            else:
                rows = archive_source.fetch_slice(sub, start, end)
                write_jsonl(path, rows)
            posts.extend(rows)
        print(f"  r/{sub}: {len(posts)} posts", flush=True)
        by_sub[sub] = posts
    return by_sub


# --- Filter --------------------------------------------------------------------
def run_filters(by_sub: dict):
    fetched = Counter()
    dupes = Counter()
    drops = defaultdict(Counter)      # stage -> subreddit -> n
    passed = []
    seen, seen_text = set(), set()
    for sub, posts in by_sub.items():
        for post in posts:
            # The archive's casing can differ (e.g. "Stress"); use the configured name.
            post = {**post, "subreddit": sub}
            fetched[sub] += 1
            pid = post.get("id")
            # Reposts: same opening 60 words under a new id count as duplicates.
            body_words = pf.words(post.get("selftext"))
            text_key = " ".join(body_words[:60]) if len(body_words) >= 30 else ""
            if not pid or pid in seen or (text_key and text_key in seen_text):
                dupes[sub] += 1
                continue
            seen.add(pid)
            if text_key:
                seen_text.add(text_key)
            for stage, keep in pf.FILTER_STAGES:
                if not keep(post):
                    drops[stage][sub] += 1
                    break
            else:
                passed.append(post)
    return fetched, dupes, drops, passed


# --- Select --------------------------------------------------------------------
def stable_rank(pid: str) -> str:
    """Deterministic pseudo-random order so selection is not biased to recency."""
    return hashlib.sha256(pid.encode("utf-8")).hexdigest()


def to_candidate(post: dict) -> dict:
    created = datetime.fromtimestamp(float(post["created_utc"]), tz=timezone.utc)
    return {
        "id": post["id"],
        # Canonical URL without the title slug (slugs can carry names/places).
        "url": f"https://www.reddit.com/r/{post['subreddit']}/comments/{post['id']}/",
        "subreddit": post["subreddit"],
        "created_utc": created.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "segment": pf.segment(post),
        "themes": pf.themes(post),
        "us_signal": pf.us_signal(post),
        "faith_signal": pf.faith_signal(post),
        "word_count": len(pf.words(post.get("selftext"))),
    }


def select(passed: list) -> list:
    pool = [to_candidate(p) for p in passed]
    targets = {seg: round(TARGET_CANDIDATES * share) for seg, share in SEGMENT_SHARES.items()}

    def priority(c):
        return (c["us_signal"] != "strong", not c["faith_signal"], stable_rank(c["id"]))

    queues = defaultdict(lambda: defaultdict(list))  # segment -> sub -> sorted list
    for c in sorted(pool, key=priority):
        queues[c["segment"]][c["subreddit"]].append(c)

    chosen, per_sub = [], Counter()

    def take_round_robin(seg: str, quota: int) -> None:
        subs = sorted(queues[seg])
        taken = 0
        while taken < quota:
            progressed = False
            for sub in subs:
                if taken >= quota:
                    break
                q = queues[seg][sub]
                if q and per_sub[sub] < MAX_PER_SUBREDDIT:
                    chosen.append(q.pop(0))
                    per_sub[sub] += 1
                    taken += 1
                    progressed = True
            if not progressed:
                break

    for seg, quota in targets.items():
        take_round_robin(seg, quota)
    # Backfill any shortfall from whatever remains, still capped per subreddit.
    shortfall = TARGET_CANDIDATES - len(chosen)
    for seg in sorted(targets, key=lambda s: -SEGMENT_SHARES[s]):
        if shortfall <= 0:
            break
        before = len(chosen)
        take_round_robin(seg, shortfall)
        shortfall -= len(chosen) - before
    return sorted(chosen, key=lambda c: (c["segment"], c["subreddit"], c["created_utc"]))


def extend(passed: list, existing: list, quotas: dict) -> list:
    """Append new candidates per segment, keeping every existing candidate and its order.

    Used when published sources die and the pool runs dry. Order within a segment: faith
    language first (closest to the app's audience), then strong US signal, then hash order.
    """
    have = {c["id"] for c in existing}
    fresh = [to_candidate(p) for p in passed if p["id"] not in have]
    fresh.sort(key=lambda c: (not c["faith_signal"], c["us_signal"] != "strong", stable_rank(c["id"])))
    added, taken = [], Counter()
    for c in fresh:
        if taken[c["segment"]] < quotas.get(c["segment"], 0):
            added.append(c)
            taken[c["segment"]] += 1
    print(f"extend: added {dict(taken)}")
    return existing + sorted(added, key=lambda c: (c["segment"], c["subreddit"], c["created_utc"]))


# --- Report --------------------------------------------------------------------
def md_table(headers: list, rows: list) -> str:
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def build_report(fetched, dupes, drops, passed, chosen) -> str:
    stages = [name for name, _ in pf.FILTER_STAGES]
    total = sum(fetched.values())
    remaining = total - sum(dupes.values())
    funnel = [("fetched (all listings)", total, ""), ("after de-duplication", remaining, sum(dupes.values()))]
    for stage in stages:
        dropped = sum(drops[stage].values())
        remaining -= dropped
        funnel.append((f"after `{stage}`", remaining, dropped))
    funnel.append(("selected candidates", len(chosen), remaining - len(chosen)))

    sub_rows = []
    for sub in SUBREDDITS:
        group = "struggle" if sub in STRUGGLE_SUBS else "faith"
        passed_n = sum(1 for p in passed if p["subreddit"] == sub)
        sel_n = sum(1 for c in chosen if c["subreddit"] == sub)
        sub_rows.append([f"r/{sub}", group, fetched[sub], dupes[sub]]
                        + [drops[s][sub] for s in stages] + [passed_n, sel_n])

    seg = Counter(c["segment"] for c in chosen)
    us = Counter(c["us_signal"] for c in chosen)
    months = Counter(c["created_utc"][:7] for c in chosen)
    themes = Counter(t for c in chosen for t in c["themes"])
    faith_n = sum(c["faith_signal"] for c in chosen)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    return f"""# Collection report

Generated by `scripts/collect_posts.py` on {now}.
Window: `{WINDOW_START:%Y-%m-%dT%H:%M:%SZ}` (inclusive) → `{WINDOW_END:%Y-%m-%dT%H:%M:%SZ}` (exclusive).
Sources: {len(STRUGGLE_SUBS)} struggle subreddits + {len(FAITH_SUBS)} faith subreddits via the Arctic Shift Reddit
archive (official Reddit endpoints return 403 to unauthenticated clients; see DECISIONS.md D8).
Window split into {archive_source.N_SLICES} equal slices, newest {archive_source.PER_SLICE} posts per slice per subreddit.
Only whitelisted fields are requested, so author/username data is never fetched or stored.

## Filter funnel

Each post is counted at the **first** stage it fails.

{md_table(["stage", "posts remaining", "dropped here"], funnel)}

## Drop-off by subreddit

{md_table(["subreddit", "group", "fetched", "dupes"] + stages + ["passed", "selected"], sub_rows)}

## Selected candidates (n={len(chosen)})

{md_table(["segment", "n", "target"], [[s, seg[s], round(TARGET_CANDIDATES * SEGMENT_SHARES[s])] for s in SEGMENT_SHARES])}

{md_table(["us_signal", "n"], sorted(us.items()))}

Faith language present (≥2 faith terms): {faith_n} / {len(chosen)}

{md_table(["month (UTC)", "n"], sorted(months.items()))}

{md_table(["theme", "n"], themes.most_common())}

## Method notes and limitations

- **Removed/deleted** reflects the archive's capture (usually shortly after posting); a post
  removed later may still pass. Persona building re-checks the URL before use.
- **English** = <5% non-ASCII letters and ≥25% common English stopwords.
- **First-person problem** = ≥5 first-person pronouns (≥3% of words) and ≥2 problem terms.
- **US** is inferred from cues (USD amounts, states, US institutions/holidays, US spelling,
  "mom"). Any non-US cue (other currencies, UK/AU/CA/IN spelling or places, metric units)
  drops the post; posts with no US cue are also dropped. `weak` = one cue type, `strong` = ≥2.
  The location itself is never stored.
- **Duplicates** include reposts: a post whose first 60 words match an earlier post.
- **Minors** (self-stated age under 18, "in high school", a grade, e.g. "I'm currently 17F")
  are excluded. Curly apostrophes are normalised first.
- **Segments:** `sceptical` = r/Deconstruction, or ≥2 doubt/deconstruction phrases plus faith language;
  `faith_growth` = ≥2 faith-growth phrases, or ≥1 in a faith subreddit; else `struggle`.
  A segment that runs short (here `sceptical`, limited by the per-subreddit cap) is backfilled
  from the others.
- **Coverage:** equal time slices spread posts across the whole year; within a slice, busy
  subreddits contribute posts from the end of the slice only (so the first slice starts
  mid-December 2025 and the last slice is mostly 2026-12-01 to 12-03).
- **Selection** fills segment quotas (40/35/25), round-robin across subreddits (cap
  {MAX_PER_SUBREDDIT} per subreddit), preferring strong US signal and faith language, then a
  deterministic hash order.
- `candidates.json` holds only id, canonical URL (title slug removed), subreddit, UTC date,
  and derived tags. No titles, text, or author data are committed.
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--refresh", action="store_true", help="refetch raw listings")
    parser.add_argument("--extend", metavar="SEG=N,...", help="append new candidates per segment")
    args = parser.parse_args()

    by_sub = fetch_all(args.refresh and not args.extend)
    fetched, dupes, drops, passed = run_filters(by_sub)
    if args.extend:
        quotas = {k: int(v) for k, v in (kv.split("=") for kv in args.extend.split(","))}
        out = extend(passed, read_json(CANDIDATES_PATH), quotas)
        write_json(CANDIDATES_PATH, out)
        print(f"candidates: {len(out)}; wrote {CANDIDATES_PATH.relative_to(CANDIDATES_PATH.parents[2])}")
        return 0
    chosen = select(passed)
    write_json(CANDIDATES_PATH, chosen)
    write_text(COLLECTION_REPORT_PATH, build_report(fetched, dupes, drops, passed, chosen))
    print(f"passed filters: {len(passed)}; selected: {len(chosen)}")
    print(f"wrote {CANDIDATES_PATH.relative_to(CANDIDATES_PATH.parents[2])}")
    print(f"wrote {COLLECTION_REPORT_PATH.relative_to(COLLECTION_REPORT_PATH.parents[1])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
