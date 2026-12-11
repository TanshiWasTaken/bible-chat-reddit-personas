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
- Raw data in `data/raw/` (gitignored); sanitised data in `data/filtered/`; personas in
  `output/personas/` as one JSON file each, plus a combined export.
- HTTP via `scripts/http_utils.py`: generic custom User-Agent (no personal contact details),
  ≥1 s between requests, exponential backoff on 429/5xx honouring `Retry-After`.

## D8. Data source: Arctic Shift archive

- **Decision:** Posts come from the Arctic Shift Reddit archive
  (`arctic-shift.photon-reddit.com/api/posts/search`), approved by the project owner.
- **Why:** Reddit's public JSON endpoints return `403 Blocked` to unauthenticated clients
  (and old.reddit redirects to login). The archive serves the same posts with the same ids,
  supports exact UTC date ranges, and lets us request only non-identifying fields.
- **How:** The window is split into 24 equal slices; for each subreddit and slice the newest
  40 posts are fetched, at most one request per 8 s. The `fields` parameter requests only the whitelist in
  `config.KEEP_FIELDS`, so author/username data is never transferred; a second whitelist
  runs on ingestion. Raw slices are cached in `data/raw/arctic_shift/` (gitignored).
  The archive's `url` field (which carries the title slug) is used only locally to detect
  self posts. The archive reports throttling inside the JSON body ("Timeout. Maybe slow
  down", HTTP 422) with a reset time in `X-Ratelimit-Reset`; the client waits until that
  reset and retries, with a separate retry budget from real errors.
- **Cost:** Removed/deleted status reflects capture time, so later removals can slip
  through. Live status cannot be re-checked automatically (Reddit returns 403 without
  sign-in), so a persona's source link may later show as removed; the persona stays valid
  as a record of the post at capture time. Within a slice, busy subreddits only contribute
  posts from the end of the slice.

## D9. Candidate pool and committed fields

- **Decision:** ~150 candidates in `data/filtered/candidates.json` holding only: post id,
  canonical URL `https://www.reddit.com/r/<sub>/comments/<id>/`, subreddit, UTC datetime, and
  derived tags (`segment`, `themes`, `us_signal`, `faith_signal`, `word_count`).
- **Why:** Titles and text can identify people and are raw content; URL title slugs can contain
  names or places, so the slug is dropped (the short URL still resolves).
- **How:** Persona building reads full text locally from `data/raw/` by post id.
- **Filters (in order, each drop counted once):** de-duplication (same id, or a repost whose
  first 60 words match an earlier post) → window → text post → not removed/deleted →
  not NSFW → 80–2,500 words → English → first-person problem → author not a minor → US
  signal (any non-US cue drops; no US cue drops). Counts are in `docs/collection_report.md`.
- **Minors and non-US:** curly apostrophes are normalised before matching (so "I’m 14" is
  caught); "I'm currently 17F", "freshman in HS" and grade mentions count as minors; other
  countries, "class 12th", translated or second-language-English posts, Commonwealth-only
  spellings ("whilst", "learnt", "maths") and trips "to the USA" count as non-US.
- **Segment tagging:** `sceptical` = r/Deconstruction, or ≥2 doubt/deconstruction phrases
  *and* faith language (relationship "doubts" and "benefit of the doubt" don't count; doubt
  must be about God, faith, the Bible or religion); `faith_growth` = ≥2
  faith-growth phrases, or ≥1 in a faith subreddit; else `struggle`. Generic words like
  "discipline" or "consistent" only count when tied to prayer, Bible, faith or church.
  Subreddit names are normalised to the configured casing (the archive may return e.g.
  `Stress`).

## D10. Selecting the 100 persona sources

- **Decision:** `scripts/select_posts.py` picks 100 of the 150 candidates into
  `data/filtered/selected_100.json`, which also fixes the persona id order.
- **Excluded first:**
  - Posts describing the poster's own suicidal thoughts, attempts or self-harm, past or
    present. A funnel and paywall analysis is not an appropriate frame for someone with
    that history. Grief over another person's suicide is not excluded.
  - Posts that are not first-hand problems: announcements, debates, poems, testimonies
    addressed to others.
  - A short manual-review list in the script, each id with its reason (e.g. a poster
    living outside the US whose story is distinctive enough to identify).
- **Signal score:** length near ~600 words, first-person density, emotional language, concrete
  detail (time spans, family, work, church), explicit help-seeking, app-relevant cues
  (scripture, prayer, AI/phone/online mentions), and theme breadth; small bonus for a strong
  US signal.
- **Tags added (selection aids, not persona facts):**
  - `primary_theme`: the dominant struggle. Broad themes (family, money, marriage, dating)
    are down-weighted so the specific struggle surfaces.
  - `faith_stance`: `committed` / `wavering` / `deconstructing` / `faith_adjacent` /
    `secular_unstated`.
  - `app_stance`: predicted openness to an AI Bible companion. `eager` = committed and
    actively seeking scripture, prayer or guidance; `open` = seeking comfort; `conditional`
    = unsettled or secular, needs proof of value; `resistant` = deconstructing or
    church-hurt.
- **Balancing:** hard segment quotas 40/35/25; at most 20 per subreddit; soft penalties for
  repeating a primary theme, faith stance or app stance. Selection is deterministic.
- **Order:** each block of 20 mirrors the 8/7/5 segment mix, so every persona batch is mixed.
- **Personas may correct tags:** a persona's own analysis, written from a full reading of the
  post, wins over the keyword tags. Example: persona_023 was tagged `sceptical` because his
  wife is pulling away from faith; he is a committed believer, so the persona is tagged
  `faith_growth` (batch 02 is therefore 8/8/4).
- **Slots are stable once personas exist:** re-running `select_posts.py` keeps every
  existing persona_id → post mapping and refills only slots whose post was newly excluded,
  with the best remaining post of the same segment. `--fresh` does a full reselection and is
  only for before any persona is written.
- **Exclusions found while writing a batch** go into the manual list with a reason and are
  refilled the same way. Reasons so far: non-US cues the filters missed (a stated non-US legal
  age, southern-hemisphere seasons, having moved abroad), a possible minor, an active medical
  or substance crisis with ambiguous self-harm wording, and abuse in a church youth setting
  where the poster may have been a minor. Every replacement is read in full before use.
- **The self-harm regex is a first pass, not a guarantee:** batch 03 found two posts with the
  poster's own suicidal thoughts in wording the pattern misses ("no desire to live", "if I end
  things"). Phrases like "end things" are too common in relationship posts to add to the
  regex, so these are caught by reading each post and excluded by hand.

## D11. Checking that sources are still live

Arctic Shift keeps a copy of each post as it was archived, so a post the author later
deleted, or a moderator removed, still looks fine in our data while its URL shows nothing.
persona_054's source turned out to be deleted, which prompted a full check.

- **How we check:** Reddit blocks unauthenticated scripts and its own API is heavily
  limited, so `scripts/check_live.py` uses the Redditapis HTTP API
  (https://docs.redditapis.com/docs/). A bulk lookup (`by_id`, 100 posts per call) comes
  first; only posts it doesn't return get a single `post/:id/visibility` call. The key lives
  in the gitignored `.env` as `API=...` and is never committed.
- **What is read:** only the body's `[deleted]`/`[removed]` placeholder and the removal
  fields. Author fields come back in responses but are never read or stored. A post whose
  author account is gone but whose text is still visible counts as live.
- **Fitness first:** to keep API use down, only candidates that already pass every selection
  filter are checked, and a post with a recorded status is never checked twice.
  `--selected` re-checks just the 100 persona sources; `--all` re-checks every fit
  candidate.
- **What is stored:** `data/filtered/source_status.json` maps post id → `live`, `deleted`,
  `removed` or `unresolved`, plus the check time. `--mark-dead ID,...` records a post
  confirmed gone by hand. `unresolved` is reported, not excluded.
- **Result of the first full check:** 59 of the original 150 candidates were gone
  (15 deleted, 44 removed), including 35 of the 100 selected sources. Five were confirmed dead
  by hand before acting on the result.
- **Refilling:** the original pool couldn't cover 35 slots, so `collect_posts.py --extend`
  added 242 new candidates from the already-fetched raw slices (no new fetching): 120
  struggle, 121 sceptical, 1 faith_growth. Those passing the filters were then checked
  (237 checked, 168 live). Reading the live replacements led to 23 more manual exclusions
  (non-US, minors, self-harm wording, non-problem posts, identifying detail), recorded in
  `MANUAL_EXCLUDE_LIVE_REFILL`.
- **Faith-growth substitution:** the new slices held almost no posts the regex tags
  `faith_growth`. To keep the 40/35/25 split, an empty faith_growth slot may take a
  `struggle` post from a faith subreddit whose author is a committed believer with a faith
  signal. The selection keeps the original tag as `regex_segment`, each such post was read
  before use, and its persona says so in `assumptions`.
- **Effect:** `select_posts.py` excludes posts marked `deleted` or `removed`, and the stable
  refill replaces only those slots. Each replacement is read in full and its persona
  rewritten, the same as any other exclusion.
- **Re-check:** a second check of all 100 selected sources, after the refill, found one more
  post deleted in the meantime (persona_059's); that slot was refilled the same way.
- **Truncated responses:** under load the bulk lookup returns only part of a batch and lists
  the rest in `meta.unread_fullnames`. Those posts are asked for again (up to 5 extra
  passes) rather than sent one by one to the visibility endpoint; any still unread are
  `unresolved`, and an `unresolved` result never overwrites an earlier status.
- **Limits:** a check is a snapshot; posts can disappear later. Re-run it before handing the
  personas over.
