# Bible Chat — Reddit-grounded personas

100 specific, realistic **US English personas** for Bible Chat, each grounded in one real
Reddit problem post from the past year (2025-12-03 → 2026-12-03, UTC). Each persona is
detailed enough to predict how that person reacts to individual Bible Chat screens: the ad,
onboarding (denomination, Bible version, struggle prompts, widgets), AI scripture chat,
daily plans, prayers, and the free tier / 7-day trial / soft paywall.

- **Rules:** [CLAUDE.md](CLAUDE.md) — binding rules for code, data, personas, and commits.
- **Decisions:** [DECISIONS.md](DECISIONS.md) — modelling assumptions and the cue → funnel rulebook.

## What a persona looks like

All personas are stored in `output/personas.json`. The exact schema is in
[CLAUDE.md](CLAUDE.md#persona-structure--three-strictly-separated-layers). Every persona
separates three layers:

| Layer | Contains | Source |
|---|---|---|
| `grounded_facts` | primary struggles, emotional state, situation summary, cues `C1…Cn` | the post only |
| `inferred_profile` + `assumptions` | life stage and identity, faith and AI stance (each marked `Inferred:` with cue ids or `Assumed:`), plus a list of explicit assumptions | reasoning |
| `bible_chat_funnel_hypotheses` | ad reaction, onboarding and chat reaction, paywall and trial behaviour, each with cue ids and a confidence | reasoning tied to cues |

Source metadata is limited to **post URL, subreddit, UTC date**.

## Planned architecture

```
scripts/
  config.py          # paths, study window, subreddits, segment quotas
  io_utils.py        # utf-8 JSON/JSONL read/write helpers (pathlib only)
  http_utils.py      # User-Agent, polite spacing, exponential backoff on 429/5xx
  archive_source.py  # Arctic Shift archive client; author fields never fetched → data/raw/
  post_filters.py    # window, text, removed, NSFW, length, English, first-person problem,
                     # minors, US signal; segment + theme tagging
  collect_posts.py   # fetch → filter → select ~150 → data/filtered/candidates.json
                     # + docs/collection_report.md
                     # --extend SEG=N,... adds candidates from cached raw slices (no fetch)
  check_live.py      # are sources still on Reddit? Redditapis API, key `API` in .env
                     # → data/filtered/source_status.json (id → live/deleted/removed)
  build_personas.py  # persona scaffolding + schema; batch helpers
  validate.py        # schema, layer separation, cue refs, window, PII scan, mix report
  build_viewer.py    # static HTML viewer → output/viewer/index.html
data/
  raw/               # gitignored, never committed
  filtered/          # PII-free candidate index (id, url, subreddit, utc date, tags)
output/
  personas.json      # persona_001 … persona_100 in one JSON array
  viewer/            # static persona browser
docs/                # schema reference, validation report
```

## Step / commit progression

Each step ends in a commit only when it works and passes its checks.

| # | Step | Commit |
|---|---|---|
| 0 | Project rules, decisions, overview | `docs: add CLAUDE.md, DECISIONS.md, README.md` |
| 1 | Scaffold: config, io utils, requirements | `scaffold: config and utf-8 io helpers` |
| 2–3 | Collection + filtering → ~150 candidates, drop-off report | `data: collect and filter candidate posts (n=…)` |
| 4 | Balanced selection of 100 posts | `data: select 100 posts by segment quota` |
| 5 | Persona schema + validator | `validate: persona schema, cue refs, PII scan` |
| 6–10 | Personas in 5 batches of 20 | `personas: batch NN (persona_XXX–persona_YYY)` |
| 16 | Full validation + mix report | `validate: full run, mix report` |
| 17 | Viewer + final docs | `viewer: static persona browser; docs: final` |

## Privacy and methodology

- **No PII.** Usernames, author fields, real names, exact locations, and identifying details
  are never stored or output. Author fields are dropped at ingestion; raw text lives only in
  gitignored `data/raw/`. Committed data keeps only URL, subreddit, UTC date, and
  paraphrased cues. Persona names are invented.
- **Grounded, not invented.** Facts come only from the post. Everything else is labelled as
  an inference (with evidence) or an assumption (with a reason). Funnel hypotheses always
  cite cues and carry a confidence level.
- **Balanced sample.** ~40 struggle-led, ~35 faith-growth, ~25 sceptical/doubting personas,
  diversified by denomination, age range, church involvement, and price sensitivity.
- **Scope limits.** One post ≠ one whole person; personas are hypotheses for design and
  testing, not user research substitutes. US signal is inferred and flagged as strong/weak.
- **Reproducibility.** Python, `pathlib.Path`, explicit UTF-8; deterministic selection from
  filtered data; validator must pass before any persona batch is committed.
