# CLAUDE.md — Project rules

These rules are binding for every script, data file, persona, and doc in this repo.
When a rule here conflicts with convenience, the rule wins. See `DECISIONS.md` for the
reasoning behind them and `README.md` for the architecture and step plan.

## Goal

Build **100 specific, realistic US English personas** for Bible Chat, each grounded in one
real Reddit problem post published inside the study window (see below).

"Specific" means: detailed enough to predict how that person would react to **individual
Bible Chat screens and funnel interactions** — not generic demographic sketches.

### Study window

- Source dates in the brief: `03/12/2025` – `03/12/2026`, read as **DD/MM/YYYY**
  (= the trailing 12 months as of 2026-12-03).
- Canonical form used everywhere in code and data (ISO 8601, UTC):
  - start: `2025-12-03T00:00:00Z` (inclusive)
  - end:   `2026-12-04T00:00:00Z` (exclusive)
- A post outside this window is never used. Window constants live in one place
  (`scripts/config.py`) and are imported, never re-typed.

## Privacy — no PII, ever

- **Never store or output** Reddit usernames, `author` / `author_fullname` / flair fields,
  real names, exact locations (city, town, school, employer, church name, street), ages
  more precise than a range, or any other identifying detail — in scripts, data, personas,
  docs, commit messages, or logs.
- From a source post, keep **only**: post URL, subreddit, and UTC date. Everything else
  is either a paraphrased cue or is discarded.
- Author/identity fields are dropped **at ingestion** (inside the collector, before anything
  is written to disk), not "later in cleaning".
- Cues are paraphrased. A verbatim quote is allowed only if it is ≤ 15 words and contains no
  names, places, handles, or other identifiers.
- Locations are generalised to "US" (optionally a census region, e.g. "US South", only if the
  post states it). Never a state + city combination.
- Persona display names are invented, generic, and must not match anything in the post.
- If in doubt whether something is identifying, drop it.

## Persona structure — three strictly separated layers

All personas live in one file, `output/personas.json` (a JSON array ordered
`persona_001` … `persona_100`). Each persona uses exactly this schema:

```
persona_id, title, category_tags          # category_tags[0] = segment
source_proof: { url, subreddit, posted_date_utc, language, region_context }
grounded_facts: { primary_struggles, emotional_state, situation_summary, key_cues_from_post }
inferred_profile: { life_stage_and_identity, faith_and_ai_stance }
bible_chat_funnel_hypotheses: {
  ad_reaction: { resonates_with, friction_or_rejection },
  onboarding_and_chat_reaction: { resonates_with, friction_or_rejection },
  paywall_and_trial_reaction: { likely_behavior }
}
assumptions: [ ... ]
```

Keep the layers apart. Never mix a fact into an inference or an inference into a fact.

1. **`grounded_facts`** — taken only from the post. Each item in `key_cues_from_post` starts
   with a stable cue id (`C1: …`, `C2: …`) and is a short paraphrase. Nothing here is guessed.
2. **`inferred_profile`** + **`assumptions`** — each statement is marked `Inferred:` (with
   the cue ids it rests on) or `Assumed:` (no direct evidence). `assumptions` lists every
   gap explicitly.
3. **`bible_chat_funnel_hypotheses`** — every item cites at least one existing cue id and
   ends with `Confidence: low|medium|high.` Across the three groups, cover the concrete
   touchpoints: ad hooks; the ~20-step onboarding (denomination, Bible version, struggle
   prompts, widgets); AI scripture chat; daily plans and prayers where relevant; free tier,
   7-day trial, and the soft paywall at $4.99/week, $12.99/month, $59.99/year.

A hypothesis with no cue reference is invalid. A cue that drives nothing is fine.
Ages appear only as ranges ("early 30s"), never as exact numbers.

## Code rules

- Python only. Every file read/write uses **`pathlib.Path`** and explicit
  **`encoding="utf-8"`** (e.g. `Path(p).read_text(encoding="utf-8")`,
  `open(p, "w", encoding="utf-8")`). No `os.path`, no implicit encodings.
- Scripts are modular and live under `scripts/` (one responsibility per module; shared
  paths/constants in `scripts/config.py`).
- Raw data goes to `data/raw/` only. `data/raw/` is gitignored and is **never committed**.
- Sanitised, PII-free intermediate data goes to `data/filtered/`.
- Personas go to `output/personas.json`; the viewer goes to `output/viewer/`.
- Prefer the standard library; add a dependency only with a reason, pinned in
  `requirements.txt`.

## Git workflow

- Commit after **every completed step or milestone**: data collection, filtering, post
  selection, each persona batch, validation, final docs/viewer. The git history should show
  the full build path.
- Always run `git status` (and review the diff) before committing.
- Never commit: half-broken work, failing validation, raw dumps, `data/raw/`, secrets/`.env`,
  or anything containing PII.
- Commit messages are clear and scoped, e.g. `data: add sanitised candidate posts (n=412)`,
  `personas: batch 03 (p021–p030)`, `validate: add schema + PII checks`.
- Never put PII in a commit message.
