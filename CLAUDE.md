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

Every persona file must keep these layers apart. Never mix a fact into an inference or an
inference into a fact.

1. **`grounded_facts`** — taken only from the post: struggles, emotional tone, situation,
   and specific cues. Each cue has a stable id (`c1`, `c2`, …) and a short paraphrase.
   Nothing here may be guessed.
2. **`inferred_profile`** + **`assumptions`** — every field states whether it is
   `inferred` (with the cue ids it is inferred from and the reasoning) or `assumed`
   (no direct evidence; stated explicitly as an assumption, with why it is reasonable).
3. **`funnel_hypotheses`** — predicted reactions mapped to concrete Bible Chat interactions.
   Every hypothesis cites the cue ids that drive it and carries a confidence (`low` /
   `medium` / `high`). Required touchpoints:
   - `ad_hook` — hook vs. ignore (and which angle would hook)
   - `onboarding.denomination`
   - `onboarding.bible_version`
   - `onboarding.struggle_prompts`
   - `onboarding.widgets`
   - `ai_scripture_chat`
   - `daily_plans`
   - `prayers`
   - `monetization.free_tier`
   - `monetization.trial_7day`
   - `monetization.soft_paywall`

A hypothesis with no cue reference is invalid. A cue that drives nothing is fine.

## Code rules

- Python only. Every file read/write uses **`pathlib.Path`** and explicit
  **`encoding="utf-8"`** (e.g. `Path(p).read_text(encoding="utf-8")`,
  `open(p, "w", encoding="utf-8")`). No `os.path`, no implicit encodings.
- Scripts are modular and live under `scripts/` (one responsibility per module; shared
  paths/constants in `scripts/config.py`).
- Raw data goes to `data/raw/` only. `data/raw/` is gitignored and is **never committed**.
- Sanitised, PII-free intermediate data goes to `data/processed/`.
- Personas go to `output/personas/`; the viewer goes to `output/viewer/`.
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
