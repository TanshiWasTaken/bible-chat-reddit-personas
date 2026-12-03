"""Select 100 distinct, high-signal posts from the 150 candidates.

Usage:
    python scripts/select_posts.py            # keeps existing slots, refills excluded ones
    python scripts/select_posts.py --fresh    # full reselection (only before any persona exists)

Reads data/filtered/candidates.json plus the local raw text (data/raw/, never committed),
scores each post for persona signal, tags faith and app stances, and greedily picks 100
balanced across segment quotas (DECISIONS.md D4), primary struggle themes, faith
stances, and app stances. Writes data/filtered/selected_100.json (PII-free: ids, URLs,
dates and derived tags only), ordered so every block of 20 is itself mixed.
"""
import math
import re
import sys
from collections import Counter
from pathlib import Path

from config import CANDIDATES_PATH, FAITH_SUBS, FILTERED_DIR, RAW_DIR, SOURCE_STATUS_PATH
from io_utils import read_json, read_jsonl, write_json
import post_filters as pf

SELECTED_PATH = FILTERED_DIR / "selected_100.json"
N_SELECT = 100
SEGMENT_TARGETS = {"struggle": 40, "faith_growth": 35, "sceptical": 25}
MAX_PER_SUBREDDIT = 20     # hard cap; theme/stance balance is a soft penalty below
BROAD_THEMES = {"family_conflict", "money_work", "marriage", "dating_relationship"}

# Posts describing the poster's own suicidal thoughts, attempts or self-harm (past or
# present) are left out of the persona set: a funnel/paywall analysis is not an
# appropriate frame for someone with that history. Grief over another person's suicide
# is not excluded.
ACUTE_RISK_RE = re.compile(
    r"\b(suicidal|kill myself|end my life|unalive|self[- ]harm\w*|cutting myself|"
    r"(want|wanted|wanting) to die|don't want to (live|be alive)|\bsi\b|\bsh\b|"
    r"attempted suicide|suicide attempt|tried to (kill|end) (myself|my life)|"
    r"pulled the trigger|overdosed on purpose)",
    re.IGNORECASE,
)
# Not first-hand problem posts (announcements, sermons, debates, poems).
NOT_FIRST_HAND_RE = re.compile(
    r"\b(meetup|admins gave me permission|in good faith\. i'?m from|"
    r"a poem|a challenge for the|i want to share this testimony)\b",
    re.IGNORECASE,
)
# Manual review of the ranked list: posts the patterns miss. Reasons are kept with the ids.
MANUAL_EXCLUDE = {
    "1xzl8jt": "devotional written in God's voice, not a first-hand problem",
    "1yba6dy": "open letter of advice to others, not the poster's own problem",
    "1ybwbp9": "poster lives outside the US; story is distinctive enough to identify",
}
# Added after reading the source posts for persona_021–040 (see DECISIONS.md D10).
MANUAL_EXCLUDE_BATCH_02 = {
    "1un6xni": "non-US cue ('in my country' legal age 18); also names a real person",
    "1rjwg5s": "non-US cue (summer in March, southern hemisphere)",
    "1rkfg0d": "active medical/substance crisis with ambiguous self-harm wording",
    "1spj5ry": "sexual abuse in a church youth setting, possible minor at the time; multi-part story linked to the poster's profile",
    "1xmjdhs": "possible minor (online school, lives with parents); too little detail to rule out",
    "1veqy8b": "poster has since moved outside the US",
}
MANUAL_EXCLUDE.update(MANUAL_EXCLUDE_BATCH_02)
# Added after reading the source posts for persona_041–060.
MANUAL_EXCLUDE_BATCH_03 = {
    "1q1tu5a": "poster's own suicidal thoughts in wording the regex misses ('no desire to live')",
    "1w32zg9": "poster's own suicidal thoughts in wording the regex misses ('if I end things')",
}
MANUAL_EXCLUDE.update(MANUAL_EXCLUDE_BATCH_03)
# Added after reading the source posts for persona_061–080.
MANUAL_EXCLUDE_BATCH_04 = {
    "1w5rd61": "names the poster and alters; trauma and identity details distinctive enough to identify",
    "1spej7l": "possible minor (middle-school timeline, no adult age given)",
    "1spjwg5": "possible minor (class quiz, school nurse, calls mom from school)",
    "1thoto4": "fundraising appeal naming two states and a specific custody/criminal case",
    "1wgqlfq": "possible minor (homeschooled, lives with parents); father pastors a small church, identifying",
}
MANUAL_EXCLUDE.update(MANUAL_EXCLUDE_BATCH_04)
# Added after reading the source posts for persona_081–100.
MANUAL_EXCLUDE_BATCH_05 = {
    "1w61vrb": "describes planning violence against a specific person while in high school; not a fit for a funnel persona",
    "1veu87c": "may be non-US (speaks of 'North America' and 'the states' from outside)",
    "1thb0rq": "likely the same poster as persona_065's source (same day, same verse, same wording)",
    "1qsrnak": "promotes the poster's own app with a link (identifying); not a problem post",
    "1s9tbry": "a short devotional, not a problem post",
}
MANUAL_EXCLUDE.update(MANUAL_EXCLUDE_BATCH_05)
# Added after reading the replacements for sources found dead by check_live.py.
MANUAL_EXCLUDE_LIVE_REFILL = {
    "1qsjwxi": "non-US (Philippine senior-high 'strand' system); possible student still in school",
    "1un2es5": "non-US (Latin American capital city and church context)",
    "1x9hjh9": "minor (states age around 15)",
    "1sxm5j3": "poster's own passive death wish ('wish I had never been born') alongside a relapse",
    "1v0uame": "poster's own suicidal ideation ('wish I didn't have to live')",
    "1rkelhs": "non-US (grew up in and lives in Mexico); cartel and drug-selling history",
    "1yc1dkr": "a discussion question, not a problem post",
    "1yc0co9": "non-US (lives in the Middle East)",
    "1r6p5f3": "a short opinion post, not a first-person problem",
    "1vs8g8o": "grief post with ambiguous self-harm wording; signs off with initials",
    "1spjboe": "names a specific church and conference; a testimony more than a problem post",
    "1sp7a0c": "minor (high-school senior)",
    "1u714c8": "a song-recommendation question, not a problem post; distinctive tattoo detail",
    "1xmg60d": "a thank-you note about a past event, not a current problem",
    "1q0kvu9": "an inspirational reflection, not a problem post",
    "1wjdntr": "distinctive end-of-life family dispute details; poster's country unclear",
    "1umx42h": "a testimony of a resolved struggle, not a current problem",
    "1r6lz8j": "a written prayer, not a problem post",
    "1xzg23x": "likely non-US (describes war and days without food)",
    "1tw21h6": "identifying family details (exact date of a parent's death, specific family history)",
    "1tvw84v": "a one-line test prayer, too thin for a persona",
    "1vda52m": "detailed childhood sexual trauma; not a fit for a funnel persona",
    "1vrt5ex": "ambiguous crisis wording ('I can't do this anymore')",
}
MANUAL_EXCLUDE.update(MANUAL_EXCLUDE_LIVE_REFILL)

HELP_RE = re.compile(r"\?|\b(advice|what (do|should) i do|help me|any tips|how do i|please pray)\b", re.I)
EMOTION_RE = re.compile(
    r"\b(feel\w*|scared|afraid|terrified|ashamed|guilty|angry|hurt|lonely|exhausted|numb|"
    r"heartbroken|lost|hopeless|overwhelmed|anxious|sad|cry\w*|resent\w*|grateful|hope\w*)\b",
    re.I,
)
DETAIL_RE = re.compile(r"\b(\d+|years?|months?|weeks?|husband|wife|kids?|job|work|church|mom|dad)\b", re.I)
AI_TECH_RE = re.compile(r"\b(chatgpt|chat gpt|\bai\b|app|apps|phone|tiktok|instagram|youtube|online)\b", re.I)
PRAYER_RE = re.compile(r"\b(pray\w*|prayers?)\b", re.I)
SCRIPTURE_RE = re.compile(
    r"\b(bible|scripture|verse|psalm\w*|proverbs|matthew|mark|luke|john \d|romans|corinthians|"
    r"ephesians|kjv|niv|esv|nlt|csb)\b",
    re.I,
)
CHURCH_HURT_RE = re.compile(
    r"\b(church hurt|religious trauma|spiritual abuse|legalis\w*|fundamentalis\w*|fundie|"
    r"purity culture|hypocri\w*|cult)\b",
    re.I,
)

THEME_PRIORITY = [
    "grief", "addiction", "caregiving", "divorce_separation", "health", "anxiety",
    "depression", "loneliness", "marriage", "dating_relationship", "money_work",
    "doubt_deconstruction", "spiritual_growth", "family_conflict",
]


def load_raw() -> dict:
    raw = {}
    for path in sorted((RAW_DIR / "arctic_shift").rglob("*.jsonl")):
        for post in read_jsonl(path):
            raw[post["id"]] = post
    return raw


def primary_theme(text: str) -> str:
    # Broad themes (family, money, marriage, dating) appear in most posts, so they are
    # down-weighted to let the specific struggle surface as the primary theme.
    counts = {name: len(rx.findall(text)) * (0.6 if name in BROAD_THEMES else 1.0)
              for name, rx in pf.THEME_RES.items()}
    best = max(counts.values())
    if best == 0:
        return "general_distress"
    # Ties resolved by THEME_PRIORITY (specific struggles before broad ones).
    return next(name for name in THEME_PRIORITY if counts.get(name) == best)


def faith_stance(cand: dict, text: str) -> str:
    """committed | wavering | deconstructing | faith_adjacent | secular_unstated."""
    faith_terms = len(pf.FAITH_RE.findall(text))
    if cand["segment"] == "sceptical":
        return "deconstructing"
    if cand["subreddit"] in FAITH_SUBS or faith_terms >= 6:
        doubt = len(pf.SCEPTIC_RE.findall(text)) + len(CHURCH_HURT_RE.findall(text))
        return "wavering" if doubt >= 1 else "committed"
    return "faith_adjacent" if faith_terms >= 2 else "secular_unstated"


def app_stance(cand: dict, stance: str, text: str) -> str:
    """Predicted openness to an AI Bible companion app, from post cues only.

    eager       committed believer actively seeking scripture/prayer/guidance
    open        believer or faith-adjacent person seeking comfort or advice
    conditional faith is unsettled, or secular with no faith cue (needs proof of value)
    resistant   deconstructing with church-hurt cues (likely to reject faith marketing)
    """
    seeks = len(HELP_RE.findall(text)) + len(PRAYER_RE.findall(text)) + len(SCRIPTURE_RE.findall(text))
    if stance == "deconstructing":
        return "resistant" if CHURCH_HURT_RE.search(text) or "deconstruct" in text.lower() else "conditional"
    if stance == "committed":
        return "eager" if seeks >= 4 else "open"
    if stance == "faith_adjacent":
        return "open"
    return "conditional"


def signal_score(cand: dict, text: str) -> float:
    n_words = cand["word_count"]
    length = 1.0 - abs(math.log(max(n_words, 1) / 600)) / 2.5      # peaks near ~600 words
    toks = pf.words(text)
    fp = sum(1 for t in toks if t in pf.FIRST_PERSON) / max(len(toks), 1)
    emotion = min(len(EMOTION_RE.findall(text)) / 12, 1.0)
    detail = min(len(DETAIL_RE.findall(text)) / 25, 1.0)
    help_seeking = min(len(HELP_RE.findall(text)) / 3, 1.0)
    app_cues = min((len(AI_TECH_RE.findall(text)) + len(SCRIPTURE_RE.findall(text))) / 4, 1.0)
    themes = min(len(cand["themes"]) / 4, 1.0)
    us = 0.3 if cand["us_signal"] == "strong" else 0.0
    return round(
        1.5 * length + 4 * min(fp / 0.08, 1.0) + 1.5 * emotion + 1.0 * detail
        + 1.0 * help_seeking + 0.8 * app_cues + 0.8 * themes + us,
        3,
    )


def enrich(cands: list, raw: dict, use_status: bool = True) -> tuple:
    """Score every fit candidate. The live/dead status is applied last, so check_live.py
    can call this with use_status=False to query only posts that are otherwise fit."""
    pool, excluded = [], Counter()
    status = read_json(SOURCE_STATUS_PATH)["posts"] if use_status and SOURCE_STATUS_PATH.exists() else {}
    for cand in cands:
        post = raw.get(cand["id"])
        if post is None:
            excluded["raw_text_missing"] += 1
            continue
        text = pf.full_text(post)
        if cand["id"] in MANUAL_EXCLUDE:
            excluded["manual_review"] += 1
            continue
        if ACUTE_RISK_RE.search(text):
            excluded["acute_risk_content"] += 1
            continue
        if NOT_FIRST_HAND_RE.search(text):
            excluded["not_first_hand_problem"] += 1
            continue
        if status.get(cand["id"]) in ("deleted", "removed"):
            excluded["source_not_live"] += 1
            continue
        stance = faith_stance(cand, text)
        pool.append({
            **cand,
            "primary_theme": primary_theme(text),
            "faith_stance": stance,
            "app_stance": app_stance(cand, stance, text),
            "signal_score": signal_score(cand, text),
        })
    return pool, excluded


def greedy_select(pool: list) -> list:
    chosen = []
    counts = {k: Counter() for k in ("segment", "primary_theme", "subreddit", "faith_stance", "app_stance")}
    remaining = sorted(pool, key=lambda c: (-c["signal_score"], c["id"]))
    while len(chosen) < N_SELECT and remaining:
        best, best_val = None, -1e9
        for c in remaining:
            seg_left = SEGMENT_TARGETS[c["segment"]] - counts["segment"][c["segment"]]
            if seg_left <= 0 and any(
                SEGMENT_TARGETS[s] - counts["segment"][s] > 0 and any(r["segment"] == s for r in remaining)
                for s in SEGMENT_TARGETS
            ):
                continue  # this segment is full while another still has room and candidates
            if counts["subreddit"][c["subreddit"]] >= MAX_PER_SUBREDDIT:
                continue
            # Diversity: prefer under-represented themes and stances.
            val = (c["signal_score"]
                   - 0.6 * counts["primary_theme"][c["primary_theme"]]
                   - 0.15 * counts["faith_stance"][c["faith_stance"]]
                   - 0.15 * counts["app_stance"][c["app_stance"]])
            if val > best_val:
                best, best_val = c, val
        if best is None:
            break
        chosen.append(best)
        remaining.remove(best)
        for key in counts:
            counts[key][best[key]] += 1
    return chosen


def interleave(chosen: list) -> list:
    """Order so each block of 20 mirrors the 40/35/25 mix (8/7/5)."""
    by_seg = {s: sorted([c for c in chosen if c["segment"] == s], key=lambda c: -c["signal_score"])
              for s in SEGMENT_TARGETS}
    pattern = ["struggle", "faith_growth", "sceptical", "struggle", "faith_growth",
               "struggle", "faith_growth", "sceptical", "struggle", "faith_growth",
               "struggle", "faith_growth", "sceptical", "struggle", "faith_growth",
               "struggle", "faith_growth", "sceptical", "struggle", "sceptical"]
    ordered = []
    while any(by_seg.values()):
        for seg in pattern:
            if by_seg[seg]:
                ordered.append(by_seg[seg].pop(0))
            else:
                for other in SEGMENT_TARGETS:
                    if by_seg[other]:
                        ordered.append(by_seg[other].pop(0))
                        break
    return ordered


def refill(previous: list, pool: list) -> list:
    """Keep every existing slot whose post is still eligible; fill only the vacated slots.

    Personas are written against persona_ids, so once a slot is published it must not
    move. Each vacated slot gets the best remaining post of the same segment, scored
    with the same diversity penalties as greedy_select against the kept posts.
    """
    by_id = {c["id"]: c for c in pool}
    kept = [by_id.get(p["id"]) for p in previous]
    counts = {k: Counter(c[k] for c in kept if c) for k in
              ("primary_theme", "subreddit", "faith_stance", "app_stance")}
    used = {c["id"] for c in kept if c}
    out = []
    for slot, c in zip(previous, kept):
        if c is not None and "regex_segment" in slot:
            # A substituted slot keeps the segment it was filled for (see below).
            c = {**c, "segment": slot["segment"], "regex_segment": slot["regex_segment"]}
        if c is None:
            options = [r for r in pool if r["id"] not in used and r["segment"] == slot["segment"]
                       and counts["subreddit"][r["subreddit"]] < MAX_PER_SUBREDDIT]
            if not options and slot["segment"] == "faith_growth":
                # The regex finds few faith_growth posts. Closest substitute: a committed
                # believer posting a problem in a faith subreddit. The slot keeps its segment;
                # regex_segment records the substitution, and the post is read before use.
                options = [{**r, "segment": "faith_growth", "regex_segment": r["segment"]}
                           for r in pool if r["id"] not in used and r["segment"] == "struggle"
                           and r["faith_stance"] == "committed" and r["subreddit"] in FAITH_SUBS
                           and r["faith_signal"]
                           and counts["subreddit"][r["subreddit"]] < MAX_PER_SUBREDDIT]
            if not options:
                raise SystemExit(f"no replacement left for {slot['persona_id']} ({slot['segment']})")
            c = max(options, key=lambda r: (
                r["signal_score"]
                - 0.6 * counts["primary_theme"][r["primary_theme"]]
                - 0.15 * counts["faith_stance"][r["faith_stance"]]
                - 0.15 * counts["app_stance"][r["app_stance"]], r["id"]))
            used.add(c["id"])
            for key in counts:
                counts[key][c[key]] += 1
            print(f"  {slot['persona_id']}: replaced {slot['id']} -> {c['id']}")
        out.append({"persona_id": slot["persona_id"], **c})
    return out


def main() -> int:
    cands = read_json(CANDIDATES_PATH)
    pool, excluded = enrich(cands, load_raw())
    if SELECTED_PATH.exists() and "--fresh" not in sys.argv:
        out = refill(read_json(SELECTED_PATH), pool)          # stable: published slots never move
    else:
        chosen = interleave(greedy_select(pool))
        out = [{"persona_id": f"persona_{i:03d}", **c} for i, c in enumerate(chosen, start=1)]
    write_json(SELECTED_PATH, out)

    print(f"candidates: {len(cands)}; excluded: {dict(excluded)}; pool: {len(pool)}; selected: {len(out)}")
    for key in ("segment", "primary_theme", "faith_stance", "app_stance", "subreddit", "us_signal"):
        print(f"{key}: {dict(Counter(c[key] for c in out).most_common())}")
    print(f"wrote {SELECTED_PATH.relative_to(SELECTED_PATH.parents[2])}")
    return 0 if len(out) == N_SELECT else 1


if __name__ == "__main__":
    sys.exit(main())
