# Bible Chat — Reddit-grounded personas

100 specific, realistic **US English personas** for Bible Chat. Each one is grounded in one
real Reddit problem post from the study window (2025-12-03 → 2026-12-03, UTC). Each persona
is detailed enough to predict how that person reacts to individual Bible Chat screens: the
ad, the ~20-step onboarding (denomination, Bible version, struggle prompts, widgets), the AI
scripture chat, daily plans and prayers, and the free tier, 7-day trial and soft paywall
($4.99/week, $12.99/month, $59.99/year).

- **Browse:** open [`output/index.html`](output/index.html) in any browser. It is one
  self-contained file, so no server or internet is needed. It has search, filters and
  Reddit source links.
- **Read:** [`output/personas.md`](output/personas.md) is the full Markdown reference.
- **Data:** [`output/personas.json`](output/personas.json) holds the source of truth,
  `persona_001` … `persona_100`.
- **Rules:** [CLAUDE.md](CLAUDE.md) holds the binding rules. [DECISIONS.md](DECISIONS.md)
  explains the reasoning behind them.

## Executive summary

- **What it is:** 100 personas, each tied to a single live Reddit post. The source keeps
  only its URL, subreddit and UTC date. Each persona separates what the post says
  (cues `C1…`), what we infer, and how we expect the person to react to Bible Chat.
  Every funnel hypothesis cites its cues and a confidence: 956 hypotheses in all, 32% high,
  46% medium and 22% low confidence.
- **Who is in it:** 40 struggle-led, 36 faith-growth and 24 sceptical or doubting people
  (target 40/35/25; see [Dataset breakdown](#dataset-breakdown)). Half are committed
  believers. The rest range from new or returning believers to people who have left the
  faith. Marriage and relationships (44) and mental health (42) are the most common
  struggles, followed by family (32) and illness or caregiving (25).
- **What it suggests:** Bible Chat wins when it meets a specific, urgent moment with
  Scripture-grounded, non-judgemental help. It loses trust with generic promises, shame or
  culture-war framing, or a paywall in front of help in a crisis. Faith-growth users are the
  most likely to convert. Struggle-led users mostly stay free. Sceptics are mostly not a
  target, but they show where the product's tone can backfire.
- **Quality bar:** `scripts/validate_personas.py` passes with no issues. It checks the
  count, uniqueness, the study window, the schema, cue references and PII. Every source URL
  was confirmed live on 2026-12-04 (DECISIONS.md D11).

## Key funnel insights

Each insight is drawn from the per-persona hypotheses. Counts are personas, from the 100
unless a segment is named. Open `output/index.html` to see the cases behind each one.

**Ads**
1. **Specific moment beats generic comfort.** The strongest hooks name the exact situation:
   "Praying for a spouse who's drifted?", "When God didn't answer the way you prayed",
   "Waiting on test results?". Hooks for marriage, grief, a parent's illness and spiritual
   dryness come up again and again as high-confidence matches.
2. **Four kinds of creative backfire.** They are:
   - miracle or guaranteed-outcome promises (12 personas), which hurt most after unanswered
     prayer;
   - fear, hell or rapture hooks (8);
   - shame-based purity messaging (7);
   - culture-war or political framing (6).

**Onboarding and chat**

3. **The denomination step is the biggest friction point outside the core audience.** It
   shows up as friction for 19 of 24 sceptics and 15 of 40 struggle-led personas, against
   3 of 36 faith-growth. A "not sure / exploring" option would keep these users moving.
4. **Long onboarding hurts people in crisis.** Caregivers, recently bereaved users and
   anxious parents want a prayer or an answer first. Several struggle-led personas expect
   to drop out before step 20, so letting them pray or chat first would help.
5. **AI scripture chat is the main value.** It meets hard, specific questions with balanced
   Scripture: remarriage, forgiveness versus trust, unanswered prayer, assurance, dreams,
   sexuality debates. Answers that take sides, moralise, or say "just pray more" are the
   most common chat rejection.
6. **Safety routing is a must.** At least 11 personas involve abuse, coercion, threats,
   medication reactions or a recent breakdown. For these, the chat should name the risk
   and point to real help (988, the National Domestic Violence Hotline, RAINN, the person's
   prescriber or counsellor). That help is never paywalled.
7. **Privacy is a feature.** Several users hide their faith from friends, an abusive
   spouse, or church people who see a different side of their partner. Private journaling
   and discreet billing matter to them.

**Paywall and trial**

8. **Conversion is concentrated in faith growth.** The main expected paywall behaviour
   differs sharply by segment:

   | Segment | Starts 7-day trial | Stays on free tier | Won't try or pay |
   |---|---|---|---|
   | Faith growth (36) | 22 | 11 | 0 |
   | Struggle-led (40) | 12 | 12 | 9 |
   | Sceptical (24) | 4 | 1 | 15 |

   Each persona is counted by its first paywall hypothesis; a few fit none of the three
   columns.
9. **When people pay, annual beats weekly.** Annual ($59.99) comes up for 18 faith-growth
   personas, against far fewer mentions of weekly ($4.99). Budget-constrained users
   (students, single parents, people laid off) see $4.99/week as expensive and plan to
   cancel before the trial ends.
10. **A paywall in front of prayer during a crisis feels like being charged for help.** This
    is a recurring medium-to-high confidence reaction among grieving and struggle-led users.

## Dataset breakdown

All counts are personas out of 100. Run `python scripts/build_outputs.py` to reprint them.

**Segment** (`category_tags[0]`)

| Segment | Personas | Target |
|---|---|---|
| Struggle-led | 40 | 40 |
| Faith growth | 36 | 35 |
| Sceptical / doubting | 24 | 25 |

The source selection is exactly 40/35/25. The keyword tags marked persona_023's post as
sceptical because of his wife's withdrawal from faith. His own faith is firm, so on
reading, the persona was tagged faith growth (DECISIONS.md D10).

**Struggle themes** (grouped from tags; a persona can have several)

| Theme | n | Theme | n |
|---|---|---|---|
| Marriage & relationships | 44 | Church hurt | 14 |
| Mental health | 42 | Abuse & safety | 13 |
| Family & parenting | 32 | Grief & end of life | 10 |
| Illness & caregiving | 25 | Sex & purity | 9 |
| Doubt & big questions | 20 | Politics & culture | 9 |
| Loneliness & isolation | 16 | LGBTQ & identity | 8 |
| Money & work | 16 | Addiction & recovery | 7 |

**Faith stance** (from tags, falling back to the persona's own faith-stance line)

| Stance | n |
|---|---|
| Committed believer | 50 |
| Seeker or non-religious | 21 |
| Deconstructing or left the faith | 15 |
| Wavering or doubting | 14 |
| New or returning | 11 |
| Believer, practice unclear | 6 |
| Not stated | 2 |

Some personas name a tradition: Catholic 4, Progressive Christian 3, Charismatic or
Pentecostal 2, and Baptist, Latter-day Saint and Lutheran 1 each. Most posts don't name a
denomination.

**Stance at selection time** (from `data/filtered/selected_100.json`, tagged from the post
text)

| Faith stance | n | | App stance | n |
|---|---|---|---|---|
| committed | 51 | | open | 36 |
| deconstructing | 25 | | eager | 27 |
| faith_adjacent | 12 | | conditional | 20 |
| secular_unstated | 6 | | resistant | 17 |
| wavering | 6 | | | |

**Sources**
- **Subreddits:** Deconstruction 20, ChristianMarriage 19, TrueChristian 14, Christianity 10,
  PrayerRequests 8, OpenChristian 8, CaregiverSupport 4, Divorce 3, Marriage 3, Anxiety 3,
  lonely 2, stopdrinking 2, and stress, relationship_advice, TrueOffMyChest and GriefSupport
  1 each. No subreddit has more than 24.
- **Dates:** 2025-12-14 to 2026-12-03. Every month of the window has 4–12 posts.
- **US signal:** 43 strong and 57 weak. Weak means American idiom or context only, with no
  location stated. Locations are never recorded beyond "US" or a census region.

## What a persona looks like

The exact schema is in
[CLAUDE.md](CLAUDE.md#persona-structure--three-strictly-separated-layers).

| Layer | Contains | Source |
|---|---|---|
| `source_proof` | URL, subreddit, UTC date, language, region context | the post's metadata |
| `grounded_facts` | primary struggles, emotional state, situation summary, cues `C1…Cn` | the post only |
| `inferred_profile` + `assumptions` | life stage and identity, faith and AI stance (each marked `Inferred:` with cue ids, or `Assumed:`), plus every gap listed | reasoning |
| `bible_chat_funnel_hypotheses` | ad, onboarding and chat, paywall and trial; each cites cues and ends `Confidence: low\|medium\|high.` | reasoning tied to cues |

## Quick start

Requires Python 3 and the standard library only (no `requirements.txt` needed).

Browse the personas: open `output/index.html` by double-clicking it, or run:

```powershell
start output/index.html
```

On macOS use `open output/index.html`; on Linux use `xdg-open output/index.html`.

Validate the personas. This exits 0 on PASS and 1 with a list of issues on FAIL:

```powershell
python scripts/validate_personas.py
```

Rebuild the HTML and Markdown views after editing `output/personas.json`:

```powershell
python scripts/build_outputs.py
```

## Reproducible pipeline

Each step reads the previous step's output. Run the commands from the repo root.

| # | Step | Command | Output |
|---|---|---|---|
| 1 | Collect posts from the Arctic Shift archive, filter them, and pick ~150 balanced candidates. Author fields are dropped at ingestion. | `python scripts/collect_posts.py` | `data/raw/` (gitignored), `data/filtered/candidates.json`, `docs/collection_report.md` |
| 1b | Optionally, add more candidates from the cached raw slices without fetching again. | `python scripts/collect_posts.py --extend struggle=120,sceptical=200` | `data/filtered/candidates.json` |
| 2 | Check that fit candidates are still live on Reddit (needs `API=…` in `.env`). | `python scripts/check_live.py` | `data/filtered/source_status.json` |
| 3 | Select 100 posts by segment quota. Existing slots stay put and only dead or excluded slots are refilled. | `python scripts/select_posts.py` | `data/filtered/selected_100.json` |
| 4 | Write a persona per selected post. Each source is read in full and the persona written by hand to the schema. | (authoring) | `output/personas.json` |
| 5 | Validate the personas. | `python scripts/validate_personas.py` | PASS / FAIL report |
| 6 | Build the reviewer views. | `python scripts/build_outputs.py` | `output/index.html`, `output/personas.md` |

Notes:
- **Determinism:** selection is deterministic given `candidates.json`, the raw slices and
  `source_status.json`.
- **Raw data is never committed:** step 1 must run locally to recreate `data/raw/`
  before steps 1b and 3.
- **The live check is a snapshot:** re-run `python scripts/check_live.py --selected` (the
  100 persona sources) before handing the personas over. A plain run only checks candidates
  with no recorded status, so it makes no API calls once everything has been checked;
  `--all` re-checks every fit candidate. If a source has gone, re-run step 3 and rewrite only the
  affected persona.

## Repository map

```
CLAUDE.md              binding project rules (privacy, schema, code, git)
DECISIONS.md           reasoning behind each rule and modelling choice (D1…D11)
README.md              this file
docs/
  collection_report.md drop-off counts per filter from the collection run
scripts/
  config.py            paths, study window, subreddits, segment quotas (shared constants)
  io_utils.py          UTF-8 JSON/JSONL helpers (pathlib only)
  http_utils.py        polite HTTP: generic user agent, spacing, retry/backoff
  archive_source.py    Arctic Shift client; author fields never fetched
  post_filters.py      window, text, NSFW, length, English, first-person, minors, US signal;
                       segment and theme tagging
  collect_posts.py     fetch → filter → ~150 candidates (+ --extend from cache)
  check_live.py        live/deleted/removed check via the Redditapis API
  select_posts.py      balanced, stable selection of 100 sources
  validate_personas.py audit of output/personas.json against CLAUDE.md (exit 1 on issues)
  build_outputs.py     output/index.html + output/personas.md
data/
  raw/                 gitignored, never committed (raw post text)
  filtered/            PII-free: candidates.json, selected_100.json, source_status.json
output/
  personas.json        the 100 personas (source of truth)
  index.html           self-contained persona browser
  personas.md          Markdown reference
```

## Privacy and methodology

- **No PII.** Usernames, author and flair fields, real names, exact locations, exact ages
  and other identifying details are never stored or output.
  - Author fields are dropped at ingestion, and raw text lives only in gitignored
    `data/raw/`.
  - Committed data keeps only the URL, subreddit, UTC date and paraphrased cues.
  - The validator scans for handles, emails, phone numbers, addresses, state names, exact
    ages and long quotes.
- **Grounded, not invented.** Facts come only from the post. Everything else is labelled as
  an inference (with cue ids) or an assumption. Funnel hypotheses always cite cues and
  carry a confidence.
- **Safety.** Posts about acute self-harm, minors, or identifying disputes were excluded.
  Personas involving abuse or crisis point to real-world help that is never behind a
  paywall.
- **Scope limits.** One post is not a whole person. These personas are hypotheses for
  design and testing, not a substitute for user research. The US signal is inferred and
  flagged as strong or weak.
