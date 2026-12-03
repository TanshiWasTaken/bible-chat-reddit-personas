"""Audit output/personas.json against the rules in CLAUDE.md. Exits 1 on any violation.

Checks:
- count and identity: exactly 100 personas, ids persona_001 … persona_100 in order (unique),
  100 unique source URLs;
- source proof: canonical Reddit post URL whose subreddit matches `subreddit`, language
  en-US, and `posted_date_utc` inside the study window from config.py (start inclusive,
  end exclusive); if data/filtered/selected_100.json exists, URL and date match it;
- schema: every required field present, in order, of the right type and non-empty;
  `category_tags[0]` is a segment;
- layers: cue ids `C1: …` unique per persona; every `inferred_profile` statement marked
  `Inferred:` or `Assumed:`; every funnel hypothesis cites at least one existing cue id and
  ends with `Confidence: low|medium|high.`;
- privacy: no author/identity keys, handles, emails, phone numbers, street addresses, US state
  names, exact ages or age/sex tags, and no long verbatim quotes (> 15 words).

Usage (from the repo root or scripts/):
    python scripts/validate_personas.py
"""
import re
import sys
from collections import Counter
from datetime import datetime, timezone

from config import PERSONAS_PATH, SEGMENT_SHARES, SELECTED_PATH, WINDOW_END, WINDOW_START
from io_utils import read_json

N_PERSONAS = 100

# Field name → expected type, in schema order (CLAUDE.md "Persona structure").
TOP = {"persona_id": str, "title": str, "category_tags": list, "source_proof": dict,
       "grounded_facts": dict, "inferred_profile": dict,
       "bible_chat_funnel_hypotheses": dict, "assumptions": list}
SOURCE_PROOF = {"url": str, "subreddit": str, "posted_date_utc": str, "language": str,
                "region_context": str}
GROUNDED = {"primary_struggles": list, "emotional_state": str, "situation_summary": str,
            "key_cues_from_post": list}
INFERRED = {"life_stage_and_identity": str, "faith_and_ai_stance": str}
FUNNEL = {"ad_reaction": ("resonates_with", "friction_or_rejection"),
          "onboarding_and_chat_reaction": ("resonates_with", "friction_or_rejection"),
          "paywall_and_trial_reaction": ("likely_behavior",)}

URL_RE = re.compile(r"^https://www\.reddit\.com/r/([A-Za-z0-9_]+)/comments/([a-z0-9]+)/$")
CUE_RE = re.compile(r"^(C\d+): \S")
CUE_REF_RE = re.compile(r"\bC\d+\b")
CONFIDENCE_RE = re.compile(r"Confidence: (low|medium|high)\.$")

IDENTITY_KEYS = re.compile(r"author|username|user_name|flair|real_name|full_name|email|handle",
                           re.I)
STATES = ("Alabama Alaska Arizona Arkansas California Colorado Connecticut Delaware Florida "
          "Georgia Hawaii Idaho Illinois Indiana Iowa Kansas Kentucky Louisiana Maine Maryland "
          "Massachusetts Michigan Minnesota Mississippi Missouri Montana Nebraska Nevada Ohio "
          "Oklahoma Oregon Pennsylvania Tennessee Texas Utah Vermont Virginia Washington "
          "Wisconsin Wyoming").split() + ["New Hampshire", "New Jersey", "New Mexico",
                                          "New York", "North Carolina", "North Dakota",
                                          "Rhode Island", "South Carolina", "South Dakota",
                                          "West Virginia"]
PII_PATTERNS = [
    (re.compile(r"(?<![\w/])u/[A-Za-z0-9_-]{3,}"), "Reddit username"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "email address"),
    (re.compile(r"\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b"), "phone number"),
    (re.compile(r"\b\d{1,5} [A-Z][a-z]+ (Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|"
                r"Drive|Dr)\b"), "street address"),
    (re.compile(r"\b\d{1,3}[- ]years?[- ]old\b", re.I), "exact age"),
    (re.compile(r"\b(aged?|is|am|was|turns?|turned|at age) \d{1,2}\b(?! ?(%|percent|minutes|"
                r"hours|days|weeks|months|years|times|am|pm))", re.I), "exact age"),
    (re.compile(r"\bat \d{2}\b(?! ?(%|percent|minutes|hours|days|weeks|months|years|"
                r"times|am|pm|a\.m\.|p\.m\.|:))", re.I), "exact age"),
    (re.compile(r"\b\d{2} ?[MF]\b|\([MF] ?\d{2}\)|\b[MF]\d{2}\b"), "age/sex tag"),
    (re.compile(r"\b(" + "|".join(STATES) + r")\b"), "US state name"),
]
# Quoted spans: double quotes, or single quotes that are not apostrophes.
QUOTE_RE = re.compile(r"[\"“]([^\"”]+)[\"”]|(?<![A-Za-z])[‘']([^'’]+?)[’'](?![A-Za-z])")


def present(value) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, list):
        return bool(value) and all(present(v) for v in value)
    if isinstance(value, dict):
        return bool(value) and all(present(v) for v in value.values())
    return value is not None


def check_fields(obj: dict, spec: dict, where: str, errors: list) -> None:
    if list(obj) != list(spec):
        errors.append(f"{where}: fields {list(obj)} != {list(spec)}")
    for key, kind in spec.items():
        if key not in obj:
            continue
        if not isinstance(obj[key], kind):
            errors.append(f"{where}.{key}: expected {kind.__name__}")
        elif not present(obj[key]):
            errors.append(f"{where}.{key}: empty")


def walk_strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for v in value:
            yield from walk_strings(v)
    elif isinstance(value, dict):
        for v in value.values():
            yield from walk_strings(v)


def walk_keys(value):
    if isinstance(value, dict):
        for k, v in value.items():
            yield k
            yield from walk_keys(v)
    elif isinstance(value, list):
        for v in value:
            yield from walk_keys(v)


def check_persona(p: dict, selected: dict, errors: list) -> None:
    pid = p.get("persona_id", "?")
    check_fields(p, TOP, pid, errors)
    if not isinstance(p.get("source_proof"), dict) or not isinstance(p.get("grounded_facts"), dict):
        return

    tags = p.get("category_tags") or []
    if not tags or tags[0] not in SEGMENT_SHARES:
        errors.append(f"{pid}: category_tags[0] must be one of {sorted(SEGMENT_SHARES)}")
    if len(set(tags)) != len(tags):
        errors.append(f"{pid}: duplicate category tags")

    sp = p["source_proof"]
    check_fields(sp, SOURCE_PROOF, f"{pid}.source_proof", errors)
    m = URL_RE.match(sp.get("url", ""))
    if not m:
        errors.append(f"{pid}: url is not a canonical Reddit post URL: {sp.get('url')!r}")
    elif sp.get("subreddit") != f"r/{m.group(1)}":
        errors.append(f"{pid}: subreddit {sp.get('subreddit')!r} does not match url")
    if sp.get("language") != "en-US":
        errors.append(f"{pid}: language must be en-US")
    try:
        day = datetime.strptime(sp.get("posted_date_utc", ""), "%Y-%m-%d").replace(tzinfo=timezone.utc)
        if not WINDOW_START <= day < WINDOW_END:
            errors.append(f"{pid}: posted_date_utc {sp['posted_date_utc']} outside the study window")
    except ValueError:
        errors.append(f"{pid}: posted_date_utc must be YYYY-MM-DD")
    sel = selected.get(pid)
    if sel:
        if sel["url"] != sp.get("url"):
            errors.append(f"{pid}: url differs from {SELECTED_PATH.name}")
        if sel["created_utc"][:10] != sp.get("posted_date_utc"):
            errors.append(f"{pid}: posted_date_utc differs from {SELECTED_PATH.name}")
        created = datetime.strptime(sel["created_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        if not WINDOW_START <= created < WINDOW_END:
            errors.append(f"{pid}: source timestamp {sel['created_utc']} outside the study window")

    gf = p["grounded_facts"]
    check_fields(gf, GROUNDED, f"{pid}.grounded_facts", errors)
    cues = []
    for cue in gf.get("key_cues_from_post") or []:
        cm = CUE_RE.match(cue) if isinstance(cue, str) else None
        if not cm:
            errors.append(f"{pid}: cue must start 'C<n>: ': {str(cue)[:40]!r}")
        else:
            cues.append(cm.group(1))
    if len(set(cues)) != len(cues):
        errors.append(f"{pid}: duplicate cue ids")

    ip = p.get("inferred_profile")
    if isinstance(ip, dict):
        check_fields(ip, INFERRED, f"{pid}.inferred_profile", errors)
        for key, text in ip.items():
            if isinstance(text, str) and not re.search(r"\b(Inferred|Assumed):", text):
                errors.append(f"{pid}.inferred_profile.{key}: not marked Inferred:/Assumed:")

    funnel = p.get("bible_chat_funnel_hypotheses")
    if isinstance(funnel, dict):
        if list(funnel) != list(FUNNEL):
            errors.append(f"{pid}: funnel groups {list(funnel)} != {list(FUNNEL)}")
        for group, keys in FUNNEL.items():
            block = funnel.get(group)
            if not isinstance(block, dict) or list(block) != list(keys):
                errors.append(f"{pid}.{group}: fields must be {list(keys)}")
                continue
            for key in keys:
                items = block[key]
                if not isinstance(items, list) or not present(items):
                    errors.append(f"{pid}.{group}.{key}: empty")
                    continue
                for h in items:
                    refs = set(CUE_REF_RE.findall(h))
                    if not refs:
                        errors.append(f"{pid}.{group}.{key}: no cue reference: {h[:60]!r}")
                    elif refs - set(cues):
                        errors.append(f"{pid}.{group}.{key}: unknown cue(s) {sorted(refs - set(cues))}")
                    if not CONFIDENCE_RE.search(h):
                        errors.append(f"{pid}.{group}.{key}: missing 'Confidence: …': {h[:60]!r}")

    # Privacy.
    for key in walk_keys(p):
        if IDENTITY_KEYS.search(key):
            errors.append(f"{pid}: identity field {key!r}")
    for text in walk_strings({k: v for k, v in p.items() if k != "source_proof"}):
        for rx, label in PII_PATTERNS:
            for hit in rx.finditer(text):
                errors.append(f"{pid}: possible PII ({label}): {hit.group(0)!r}")
        for groups in QUOTE_RE.findall(text):
            quote = groups[0] or groups[1]
            if len(quote.split()) > 15:
                errors.append(f"{pid}: quote longer than 15 words: {quote[:50]!r}")
    for rx, label in PII_PATTERNS:
        if rx.search(sp.get("region_context", "")):
            errors.append(f"{pid}: possible PII in region_context ({label})")


def main() -> int:
    personas = read_json(PERSONAS_PATH)
    selected = ({s["persona_id"]: s for s in read_json(SELECTED_PATH)}
                if SELECTED_PATH.exists() else {})
    errors = []

    if not isinstance(personas, list):
        print(f"FAIL: {PERSONAS_PATH.name} must be a JSON array")
        return 1
    if len(personas) != N_PERSONAS:
        errors.append(f"expected {N_PERSONAS} personas, found {len(personas)}")
    ids = [p.get("persona_id") for p in personas]
    for pid, n in Counter(ids).items():
        if n > 1:
            errors.append(f"duplicate persona_id {pid} ({n}x)")
    if ids != [f"persona_{i:03d}" for i in range(1, len(personas) + 1)]:
        errors.append("persona_ids must run persona_001 … persona_NNN in order")
    urls = [(p.get("source_proof") or {}).get("url") for p in personas]
    for url, n in Counter(urls).items():
        if n > 1:
            errors.append(f"duplicate source url {url} ({n}x)")
    if len(set(urls)) != N_PERSONAS:
        errors.append(f"expected {N_PERSONAS} unique source urls, found {len(set(urls))}")

    for p in personas:
        check_persona(p, selected, errors)

    segments = Counter((p.get("category_tags") or ["?"])[0] for p in personas)
    dates = sorted((p.get("source_proof") or {}).get("posted_date_utc", "") for p in personas)
    print(f"personas: {len(personas)} | unique ids: {len(set(ids))} | unique urls: {len(set(urls))}")
    print(f"window: {WINDOW_START:%Y-%m-%d} (incl.) to {WINDOW_END:%Y-%m-%d} (excl.) | "
          f"dates: {dates[0]} to {dates[-1]}")
    print("segments: " + ", ".join(f"{k} {v}" for k, v in sorted(segments.items())))
    if errors:
        print(f"FAIL: {len(errors)} issue(s)")
        print("\n".join(f"  - {e}" for e in errors))
        return 1
    print("PASS: no issues")
    return 0


if __name__ == "__main__":
    sys.exit(main())
