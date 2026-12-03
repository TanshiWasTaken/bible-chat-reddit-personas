# DECISIONS.md — Core modelling assumptions

Each decision lists what was decided, why, and what it costs. Change a decision only by
editing this file in the same commit as the code that implements the change.

## D1. US and English focus

- **Decision:** Personas represent US-based, English-speaking users.
- **Why:** The target market for these personas is US English; funnel copy, Bible versions
  (KJV/NIV/ESV/NLT), denominational landscape, and pricing expectations are US-specific.
- **How:** Posts must be in English. US residency is rarely stated, so a post is accepted
  when it has positive US cues (e.g. USD amounts, US institutions/holidays, US spelling,
  US-centric subreddits) and no contrary cues. The US signal is recorded only as
  `us_signal: strong | weak`, **never** as the location itself.
- **Cost:** Some non-US English posts will slip through on weak signals; marked `weak` so
  they can be filtered or down-weighted.

## D2. Past-year window

- **Decision:** Only posts with `created_utc` in `[2025-12-03T00:00:00Z, 2026-12-04T00:00:00Z)`.
- **Why:** The brief gives `03/12/2025 – 03/12/2026`. Read as DD/MM/YYYY this is exactly the
  trailing 12 months as of 2026-12-03, which matches the intent of "current" problems.
  (Read as MM/DD it would be a window ending in the past with no stated rationale.)
- **How:** One constant in `scripts/config.py`; collection and validation both enforce it.
- **Cost:** Excludes seasonal patterns older than one year; acceptable for a current snapshot.

## D3. No PII

- **Decision:** Keep only post URL, subreddit, and UTC date from each source. No usernames,
  author fields, real names, exact locations, or identifying details anywhere.
- **Why:** Personas are a product-research artefact; they need the *problem*, not the
  *person*. Reddit users did not consent to being profiled individually.
- **How:**
  - Author/identity fields are dropped in the collector before writing to disk.
  - Full post text exists only in `data/raw/` (gitignored, never committed).
  - Committed data holds paraphrased cues; verbatim quotes ≤ 15 words with no identifiers.
  - Persona names are invented; ages are ranges; locations are "US" or a census region.
  - The validator runs a PII scan (handles like `u/…`, emails, phone numbers, street
    patterns, `author` keys) and fails the build on any hit.
- **Cost:** Lower fidelity on demographics → handled by the explicit-assumption layer (D5).

## D4. Balanced mix: struggle, faith, scepticism

- **Decision:** 100 personas across three primary segments, with soft quotas (±5):

  | Segment | Target | Typical sources | What it represents |
  |---|---|---|---|
  | **Struggle-led** | 40 | grief, anxiety, loneliness, addiction, marriage/dating, money, health | Comes to faith content *because of* a life problem |
  | **Faith-growth** | 35 | Bible reading consistency, prayer life, understanding Scripture, new believers | Already believes; wants structure and depth |
  | **Sceptical / doubting** | 25 | doubt, deconstruction, church hurt, questions about AI + faith | Open but wary; highest drop-off risk, most diagnostic for trust |

- **Secondary balance** (checked by the validator, not hard quotas): spread across
  denominations (incl. "non-denominational" and "unsure"), age ranges, inferred gender,
  church involvement (active / lapsed / none), and price sensitivity.
- **Why:** Bible Chat's funnel must work for people in crisis, for devoted users, and for
  sceptics; over-indexing on any one would bias the funnel predictions.
- **How:** Candidate posts are tagged with a segment during filtering; selection fills
  quotas, then diversifies within each segment (no more than ~15 personas per subreddit).

## D5. Facts vs. inferences vs. assumptions

- **Decision:** Every persona keeps three layers strictly separate (see `CLAUDE.md`):
  `grounded_facts` → `inferred_profile` + `assumptions` → `funnel_hypotheses`.
- **Why:** A reader must be able to tell what the post *says* from what we *think*. This is
  what makes the personas auditable and lets weak hypotheses be challenged.
- **How:** Inferred fields cite cue ids; assumed fields are labelled `assumed` with a reason.
  The validator rejects inferred fields with no cue reference.

## D6. Mapping post cues → funnel hypotheses

Each hypothesis cites the cue ids it rests on. The table below is the default rulebook;
a persona may deviate if it explains why.

| Post cue (examples) | Touchpoint | Default hypothesis |
|---|---|---|
| Acute, named pain ("can't stop crying since…", "panic at night") | `ad_hook` | Hooks on empathetic, problem-first creative ("Anxious at 2am?"); ignores feature/branding ads |
| Long-running habit frustration ("I start reading and quit by week 2") | `ad_hook`, `daily_plans` | Hooks on streak/plan angle; values short, guided daily plans |
| Explicit tradition (Catholic, Reformed, Baptist, Orthodox…) | `onboarding.denomination` | Picks it confidently; distrusts answers that feel off-tradition |
| "I don't know what I believe" / church hurt | `onboarding.denomination` | Skips or picks "just Christian / exploring"; a forced choice risks drop-off |
| Version mention or KJV/"thee" style quoting | `onboarding.bible_version` | Strong preference; wrong default reads as "not for me" |
| No version cue, new believer | `onboarding.bible_version` | Accepts a readable default (NIV/NLT); confused by a long list |
| Specific problem named in post | `onboarding.struggle_prompts` | Selects matching prompt immediately; feels "seen" if first content matches |
| Wants reminders / consistency; phone-centric habits | `onboarding.widgets` | Adds verse-of-the-day widget; otherwise ignores widget step |
| Asks questions of Scripture, wants answers ("what does the Bible say about…") | `ai_scripture_chat` | Heavy chat user; judges on verse accuracy and tradition fit |
| Distrust of AI, tech, or "watered-down" theology | `ai_scripture_chat` | Tests it with hard questions; one wrong/glib answer → churn |
| Prays but "doesn't know what to say" | `prayers` | High value on guided/written prayers |
| Money stress, job loss, student | `monetization.*` | Stays on free tier; trial only with clear cancel reassurance; paywall before value → exit |
| Already pays for faith/wellness apps, or describes urgent need | `monetization.trial_7day` | Likely to start trial; conversion depends on first-3-day value |
| Sceptic / deconstructing | `monetization.soft_paywall` | Paywall reads as "monetising faith" → high bounce unless value shown first |

Confidence rules:
- **high** — direct cue states the behaviour or preference.
- **medium** — cue strongly implies it (one inferential step).
- **low** — driven mainly by an assumption; must name that assumption.

## D7. Data handling and tooling

- Python, `pathlib.Path`, explicit `encoding="utf-8"` everywhere; modular scripts under
  `scripts/`.
- Raw data in `data/raw/` (gitignored); sanitised data in `data/processed/`; personas in
  `output/personas/` as one JSON file each, plus a combined export.
- Reddit access via public endpoints with polite rate limiting and a generic user agent
  (no personal contact details in requests).
