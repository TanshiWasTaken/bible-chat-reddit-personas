# Bible Chat personas: reference

100 US English personas, each grounded in one Reddit post from the study window (2025-12-03 to 2026-12-03 UTC). Generated from `output/personas.json` by `scripts/build_outputs.py`; do not edit by hand.

Each persona keeps three layers apart: **grounded facts** (from the post only, cues `C1…`), the **inferred profile and assumptions**, and **funnel hypotheses** (each cites cues and a confidence).

Segments: Struggle-led 40, Faith growth 36, Sceptical / doubting 24.

## Index

| ID | Title | Segment | Subreddit | Posted (UTC) |
|---|---|---|---|---|
| [persona_001](#persona-001) | The pre-med caregiver who can't put a single plate down | Struggle-led | r/stress | 2026-07-17 |
| [persona_002](#persona-002) | The long-married husband asked to be a groomsman at a remarriage his reading of Scripture won't allow | Faith growth | r/ChristianMarriage | 2026-03-03 |
| [persona_003](#persona-003) | The deconstructing mom who fell deeper into the Bible, not out of it | Sceptical / doubting | r/Deconstruction | 2026-03-15 |
| [persona_004](#persona-004) | The newer believer whose boyfriend won't stop touching her after she chose celibacy | Struggle-led | r/relationship_advice | 2026-01-17 |
| [persona_005](#persona-005) | The church trumpeter testing whether his boundary is holy or proud | Faith growth | r/TrueChristian | 2026-12-03 |
| [persona_006](#persona-006) | The quiet young wife who feels called to apologise to the friends she lost | Struggle-led | r/TrueChristian | 2026-10-18 |
| [persona_007](#persona-007) | The young man two years into dating who asks if God will still bless a marriage after repeated sexual sin | Faith growth | r/ChristianMarriage | 2026-05-03 |
| [persona_008](#persona-008) | The agnostic wife trying to understand the faith that changed her husband | Sceptical / doubting | r/ChristianMarriage | 2026-11-01 |
| [persona_009](#persona-009) | The grieving former caregiver doing the math on a year given away | Struggle-led | r/CaregiverSupport | 2026-09-02 |
| [persona_010](#persona-010) | The lukewarm believer who thinks God has withdrawn | Faith growth | r/TrueChristian | 2026-05-19 |
| [persona_011](#persona-011) | The self-supporting daughter itching to tell off a manipulative father during her parents' custody fight | Struggle-led | r/Divorce | 2026-05-04 |
| [persona_012](#persona-012) | The youth-group co-leader looking for a biblical way to fight fair | Faith growth | r/ChristianMarriage | 2026-10-02 |
| [persona_013](#persona-013) | The worship kid who burned out and isn't sure God survived it | Sceptical / doubting | r/Deconstruction | 2026-11-09 |
| [persona_014](#persona-014) | The wife saying 'I'm bi' out loud and finding her husband hears 'I'm leaving' | Struggle-led | r/Marriage | 2026-11-18 |
| [persona_015](#persona-015) | The stay-at-home wife on a grad-student income whose husband has drifted from God | Faith growth | r/ChristianMarriage | 2026-04-02 |
| [persona_016](#persona-016) | The health-anxious young adult who now fears a cup of boba | Struggle-led | r/Anxiety | 2026-04-03 |
| [persona_017](#persona-017) | The husband who thought God was healing his marriage, until he caught his wife's second lie | Faith growth | r/ChristianMarriage | 2026-05-18 |
| [persona_018](#persona-018) | The Sunday-school teacher afraid his doubts will damn his unborn daughter | Sceptical / doubting | r/Deconstruction | 2026-11-15 |
| [persona_019](#persona-019) | The chronically ill woman alone for the holidays, afraid no one would find her | Struggle-led | r/lonely | 2026-01-02 |
| [persona_020](#persona-020) | The culturally Muslim agnostic deciding how to tell her family | Sceptical / doubting | r/Deconstruction | 2026-09-29 |
| [persona_021](#persona-021) | The believer who hides being a Christian because of Christians online cheering for cruelty | Struggle-led | r/Christianity | 2026-07-19 |
| [persona_022](#persona-022) | The father whose wife left for another man and now wants to come home: file, or wait on the Lord? | Faith growth | r/ChristianMarriage | 2026-09-03 |
| [persona_023](#persona-023) | The husband fighting for a one-flesh marriage his wife has walked away from | Faith growth | r/ChristianMarriage | 2026-11-18 |
| [persona_024](#persona-024) | The lifelong Latter-day Saint who still believes but was quietly left outside the fold | Struggle-led | r/TrueOffMyChest | 2026-02-01 |
| [persona_025](#persona-025) | The grieving adult child who prayed for healing, then for a quick end, and feels God is picking on them | Faith growth | r/TrueChristian | 2026-07-04 |
| [persona_026](#persona-026) | The decades-long caregiver preparing a devout mother for hospice without saying 'hospice' | Struggle-led | r/CaregiverSupport | 2025-12-17 |
| [persona_027](#persona-027) | The pastor's daughter, newly single, trying not to count everyone else's engagements | Faith growth | r/ChristianMarriage | 2026-11-02 |
| [persona_028](#persona-028) | The former Pentecostal, decades out, who still hears 'depart from me, I never knew you' | Sceptical / doubting | r/Deconstruction | 2026-08-14 |
| [persona_029](#persona-029) | The newly appointed church leader wondering if nights out with unbelieving friends hurt their witness | Struggle-led | r/TrueChristian | 2026-11-18 |
| [persona_030](#persona-030) | The young mom with religious OCD who skipped a lakeside baptism and can't forgive herself | Faith growth | r/TrueChristian | 2026-07-19 |
| [persona_031](#persona-031) | The new graduate who must choose between their parents' church rules and having any life at all | Struggle-led | r/lonely | 2026-05-04 |
| [persona_032](#persona-032) | The baptised young believer who has never once felt God's presence in a room full of people who do | Faith growth | r/TrueChristian | 2026-10-19 |
| [persona_033](#persona-033) | The non-believing spouse who has to pretend to be Christian for the in-laws | Sceptical / doubting | r/Deconstruction | 2025-12-29 |
| [persona_034](#persona-034) | The stay-at-home mom who keeps the peace by keeping quiet | Struggle-led | r/Marriage | 2026-04-03 |
| [persona_035](#persona-035) | The EMT student lighting candles at Mass for the life they planned with the one who left | Faith growth | r/PrayerRequests | 2026-02-01 |
| [persona_036](#persona-036) | The grieving child who begged for a sign from Dad and heard only silence | Struggle-led | r/GriefSupport | 2026-03-04 |
| [persona_037](#persona-037) | The teen-turned-adult praying for a mother's sobriety and tempted to fast against doctor's orders | Faith growth | r/PrayerRequests | 2026-03-19 |
| [persona_038](#persona-038) | The former scripture-singer who weighed the faith and found it lacking | Sceptical / doubting | r/Deconstruction | 2026-08-17 |
| [persona_039](#persona-039) | The student sniffing every outlet at 3 a.m. while planning a semester abroad | Struggle-led | r/Anxiety | 2026-05-04 |
| [persona_040](#persona-040) | The lapsed Catholic-school 'good student' rebuilding identity after a late diagnosis | Sceptical / doubting | r/Deconstruction | 2026-10-12 |
| [persona_041](#persona-041) | The professional mother leaving a fundamentalist-raised husband who undermines her in front of her son | Struggle-led | r/Divorce | 2026-10-19 |
| [persona_042](#persona-042) | The single mom three weeks into new antidepressants, gripped by a sense of doom | Faith growth | r/PrayerRequests | 2026-09-02 |
| [persona_043](#persona-043) | The progressive Christian woman ready to give up on Christian men | Sceptical / doubting | r/Christianity | 2026-06-03 |
| [persona_044](#persona-044) | The grieving daughter whose husband resents the time she spends with her widowed dad | Struggle-led | r/ChristianMarriage | 2025-12-14 |
| [persona_045](#persona-045) | The young wife who forgave spiritually but whose jaw hasn't | Faith growth | r/ChristianMarriage | 2026-09-17 |
| [persona_046](#persona-046) | The intern who handed a stranger $20, watched it go to weed, and prayed anyway | Struggle-led | r/TrueChristian | 2026-08-03 |
| [persona_047](#persona-047) | The celibate, recovering believer rejected by Christian women for the man he used to be | Faith growth | r/TrueChristian | 2025-12-18 |
| [persona_048](#persona-048) | The deconstructing husband who still prays with his wife because it helps them both | Sceptical / doubting | r/Deconstruction | 2026-05-19 |
| [persona_049](#persona-049) | The autistic Christian woman finally admitting she falls for women | Struggle-led | r/Christianity | 2026-03-04 |
| [persona_050](#persona-050) | The single believer afraid one lonely Christmas night made them a stumbling block | Faith growth | r/TrueChristian | 2026-04-19 |
| [persona_051](#persona-051) | The thirty-year-old who stopped chasing women and started praying, then met someone | Struggle-led | r/PrayerRequests | 2026-09-03 |
| [persona_052](#persona-052) | The newlywed daughter who knows her pastor-dream father had an affair, and has to pretend she doesn't | Faith growth | r/ChristianMarriage | 2026-06-16 |
| [persona_053](#persona-053) | The freshly deconstructed young adult who feels free but misses having a community | Sceptical / doubting | r/Deconstruction | 2026-07-18 |
| [persona_054](#persona-054) | The adult child praying over a father's spreading cancer while a sibling keeps asking him for money | Struggle-led | r/PrayerRequests | 2026-07-19 |
| [persona_055](#persona-055) | The husband the night before divorce court, hoping a marriage they've slowly rebuilt can still be saved | Faith growth | r/ChristianMarriage | 2026-12-01 |
| [persona_056](#persona-056) | The church office worker losing her job, her paycheck and her footing | Struggle-led | r/OpenChristian | 2026-10-19 |
| [persona_057](#persona-057) | The on-and-off Christian who dreamed of a peaceful stranger and wonders if it was a sign | Faith growth | r/Christianity | 2026-04-19 |
| [persona_058](#persona-058) | The church workers' son who can't believe anymore and is scared of the nothing after | Sceptical / doubting | r/Deconstruction | 2026-01-12 |
| [persona_059](#persona-059) | The parent whose two kids were hospitalised months apart, holding the whole family together in prayer | Struggle-led | r/PrayerRequests | 2026-07-18 |
| [persona_060](#persona-060) | The baptised pluralist asking what to call a faith that outgrew orthodoxy | Sceptical / doubting | r/OpenChristian | 2026-11-18 |
| [persona_061](#persona-061) | The wife whose husband now says he was never Christian and wants a life without check-ins | Struggle-led | r/Marriage | 2026-02-17 |
| [persona_062](#persona-062) | The former child worship leader who wants to start over with God from zero | Faith growth | r/OpenChristian | 2026-05-19 |
| [persona_063](#persona-063) | The divinity-school dropout near forty who lost the 'calling' and the community | Sceptical / doubting | r/Deconstruction | 2026-03-16 |
| [persona_064](#persona-064) | The saver divorcing a spender and trying to protect their credit | Struggle-led | r/Divorce | 2026-12-03 |
| [persona_065](#persona-065) | The bi believer, once shamed by her church, praying for healing and a community that will love her | Faith growth | r/Christianity | 2026-01-02 |
| [persona_066](#persona-066) | The queer, autistic believer of colour asking where God is in the news | Struggle-led | r/OpenChristian | 2026-01-16 |
| [persona_067](#persona-067) | The wife who now believes more than her husband, praying to save a marriage strained by porn and anger | Faith growth | r/ChristianMarriage | 2026-11-17 |
| [persona_068](#persona-068) | The believer who stopped calling themself a Christian to be honest about lukewarmness | Sceptical / doubting | r/Deconstruction | 2026-11-02 |
| [persona_069](#persona-069) | The wife seven months sober whose husband secretly drank his liver into failure | Struggle-led | r/stopdrinking | 2026-10-03 |
| [persona_070](#persona-070) | The new grad heading to pharmacy school, holding on to 'my grace is sufficient' | Faith growth | r/TrueChristian | 2026-06-19 |
| [persona_071](#persona-071) | The future service member trying to stay celibate with a girlfriend who calls him an addict | Struggle-led | r/ChristianMarriage | 2026-05-18 |
| [persona_072](#persona-072) | The young fiancée whose fiancé's friend body-shamed her, now reaching out through his sisters | Faith growth | r/ChristianMarriage | 2026-10-03 |
| [persona_073](#persona-073) | The firstborn rule-follower now agnostic, putting off telling a devout mother | Sceptical / doubting | r/Deconstruction | 2026-09-18 |
| [persona_074](#persona-074) | The disabled young conservative crying and praying before the midterms | Struggle-led | r/Christianity | 2026-11-03 |
| [persona_075](#persona-075) | The 'personal relationship' Catholic who refuses to give up fantasy novels to be holy | Faith growth | r/OpenChristian | 2026-12-02 |
| [persona_076](#persona-076) | The student on medical leave, depressed and broke, praying over a mother's biopsy | Struggle-led | r/PrayerRequests | 2026-07-04 |
| [persona_077](#persona-077) | The wife who loves her husband's devotion but is drowning in nightly liturgy | Faith growth | r/ChristianMarriage | 2026-08-17 |
| [persona_078](#persona-078) | The gay church employee told by a co-worker they're going to hell, and still serving communion beside him | Sceptical / doubting | r/OpenChristian | 2026-05-03 |
| [persona_079](#persona-079) | The ex-manager on day six sober, waiting for a tow truck outside the office they used to run | Struggle-led | r/stopdrinking | 2026-02-17 |
| [persona_080](#persona-080) | The mother who prayed through her baby's heart surgery, then gave the credit to the surgeon | Sceptical / doubting | r/Deconstruction | 2026-07-01 |
| [persona_081](#persona-081) | The believer rattled by one conversation, wondering if they pray to the right God | Struggle-led | r/TrueChristian | 2026-07-04 |
| [persona_082](#persona-082) | The structure-lover raised by two ex-believers, asking how anyone gets past 'it's a fairytale' | Faith growth | r/Christianity | 2026-04-19 |
| [persona_083](#persona-083) | The autistic young adult deconstructing after Christian schools, still reading the Bible, looking for friends | Sceptical / doubting | r/Deconstruction | 2025-12-18 |
| [persona_084](#persona-084) | The first-year believer who took a no-damage fender-bender as God telling him to rest | Struggle-led | r/Christianity | 2026-07-19 |
| [persona_085](#persona-085) | The mom paying half the bills on a smaller salary while her husband yells and spanks their toddler | Faith growth | r/ChristianMarriage | 2026-02-15 |
| [persona_086](#persona-086) | The young Catholic whose mother's hospitalisation feels like a nudge back to God | Struggle-led | r/PrayerRequests | 2026-06-19 |
| [persona_087](#persona-087) | The young wife whose husband 'jokes' about killing her and is someone else at church | Faith growth | r/ChristianMarriage | 2026-10-03 |
| [persona_088](#persona-088) | The ex-fundamentalist who hunted four bookstores for an NRSV and thinks the church hijacked Jesus | Sceptical / doubting | r/Deconstruction | 2026-10-13 |
| [persona_089](#persona-089) | The worn-out man in his late 20s weighing anxiety medication after years of therapy | Struggle-led | r/Anxiety | 2026-07-19 |
| [persona_090](#persona-090) | The lapsed Catholic who found Jesus again the same year everything fell apart | Faith growth | r/Christianity | 2025-12-18 |
| [persona_091](#persona-091) | The band-shirt churchgoer laughing at the ripped-jeans fights they had with their mom | Struggle-led | r/OpenChristian | 2026-03-03 |
| [persona_092](#persona-092) | The believer who can't stop asking forgiveness for sins they can't name | Faith growth | r/Christianity | 2026-02-17 |
| [persona_093](#persona-093) | The mother of two, once Christian then Muslim, who can't accept suffering as a test but can't shake hell | Sceptical / doubting | r/Deconstruction | 2026-09-13 |
| [persona_094](#persona-094) | The adult child who avoids their mother's room because she no longer recognises the conversation | Struggle-led | r/CaregiverSupport | 2026-03-18 |
| [persona_095](#persona-095) | The long-sober believer with long-COVID brain fog, angry at God but saying 'He is all I have left' | Faith growth | r/TrueChristian | 2026-02-17 |
| [persona_096](#persona-096) | The daughter whose name is called every fifteen minutes, caught between 'honour thy mother' and wanting out | Struggle-led | r/CaregiverSupport | 2026-11-18 |
| [persona_097](#persona-097) | The young conservative Christian man planning to leave the West Coast to find a wife and a home | Faith growth | r/TrueChristian | 2026-04-19 |
| [persona_098](#persona-098) | The estranged older sibling watching a much younger brother get pulled into a grandmother's Bible study | Sceptical / doubting | r/Deconstruction | 2026-05-18 |
| [persona_099](#persona-099) | The young gay Christian man tired of trying to pray himself straight | Struggle-led | r/OpenChristian | 2026-03-02 |
| [persona_100](#persona-100) | The ex-believer stunned that their worried mom would still choose the vote that scares her family | Sceptical / doubting | r/Deconstruction | 2026-01-30 |

---

<a id="persona-001"></a>

## persona_001: The pre-med caregiver who can't put a single plate down

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Illness & caregiving  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `burnout`, `chronic_illness`, `eating_disorder_recovery`, `caregiving_work`, `faith_unstated`

**Source:** [r/stress post](https://www.reddit.com/r/stress/comments/1uysewn/), posted 2026-07-17 (en-US). US: strong signal (community college prerequisites, US-style ER and infusion care). State not recorded.

### Grounded facts

**Situation.** A pre-health student working as a home caregiver while in treatment for an eating disorder and a rare chronic illness. Every part of her life is borrowing energy from another, and meals and study are what get dropped. She wants practical tips, not sympathy.

**Emotional state.** Running on fumes and quietly resentful, yet she apologises for complaining in the same breath: grateful, 'lucky', and afraid she is playing the victim. Says she misses feeling joy.

**Primary struggles**

- A schedule with no slack: a summer anatomy and physiology course, about 30 hours a week of paid caregiving, weekly eating-disorder therapy and dietitian visits, and infusions every two weeks for a rare disease
- Chronic fatigue and nerve pain that the infusions temporarily make worse
- Weekly dinners at her agoraphobic mother's home that end in yelling or crying
- Carrying all the cleaning for a roommate who skips chores

**Cues from the post**

- C1: Lays out her life under headings (school, work, family, roommate, boyfriend, treatment, disease) and asks for tips to manage all of it.
- C2: Says her mental health is extremely bad, she feels stuck, and she misses joy.
- C3: Stays late with a lonely client because she feels bad, and can't help agreeing to everything.
- C4: Goes six hours at work without eating and skips meals, knowing it feeds her fatigue and anxiety.
- C5: Visits her mother weekly despite feeling guilty and overstimulated there.
- C6: Keeps undercutting her own complaint: grateful, lucky, worried she is 'playing victim'.
- C7: No mention of God, church, prayer or any faith practice.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her early-to-mid 20s (community-college prerequisites, moved out of her mother's home, has a boyfriend; C1, C5). A woman is also suggested by her client calling her 'like a daughter' (C3). A people-pleaser who copes by organising, so even her distress comes as a structured list (C1, C3). Assumed: phone-first, and lives by calendar reminders because her week only works if she schedules every hour.
- **Faith and AI stance.** Inferred: faith is not a lens she uses (C7). Nothing suggests hostility, only absence. Assumed: she treats apps and AI as productivity tools, and would judge a faith app on whether it lightens her load or adds one more obligation.

### Bible Chat funnel hypotheses

**Ad: resonates**

- An overwhelm-first hook ('Running on empty? Two minutes of quiet before bed') could stop her scroll, because she is actively hunting for ways to cope (C1, C2). Confidence: medium.
- Creative that shows the app as tiny, like a one-verse lock-screen moment or a 60-second night prayer, fits the only time she has: the minutes before she crashes (C1, C4). Confidence: medium.

**Ad: friction**

- Worship imagery or 'grow closer to God' copy maps to nothing in her life; most likely an automatic scroll-past (C7). Confidence: high.
- Any ad that implies a new daily habit, streak or reading plan reads as another plate to spin (C1, C6). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts are where she engages: stress, anxiety, health and family mirror her own headings, and she will tick several fast (C1, C5). Confidence: high.
- In AI scripture chat she will probably paste her whole list and ask what to drop. A reply that names eating and rest as non-negotiable, with one grounding verse, would feel like being seen rather than preached at (C1, C4, C6). Confidence: medium.
- A small verse widget is the one widget she might keep, because it costs no time (C1). Confidence: low.

**Onboarding & chat: friction**

- The denomination and Bible-version steps arrive with no reference point. She will reach for 'not sure' or a default, and if neither exists, that is her exit (C7). Confidence: medium.
- A ~20-step onboarding is itself a time tax; drop-off risk climbs after the struggle screens, once the personal payoff stops (C1). Confidence: medium.
- If the chat answers with doctrine instead of something she can do tonight, she closes it. She asked for tips (C1). Confidence: medium.

**Paywall & trial**

- Dismisses the soft paywall on first view; stays on free if the first session handed her one usable thing (C1, C2). Confidence: medium.
- Wary of the 7-day trial: a forgotten renewal on a caregiver's pay is exactly the kind of extra stress she can't absorb, and $4.99/week looks steep for an app she might open twice (C1, C3). Confidence: medium.
- Converts only if the app becomes her nightly wind-down, and then to $59.99/year after a reminder, not to weekly (C4). Confidence: low.

### Assumptions

- That some openness to spiritual comfort exists; the post gives no evidence either way (C7).
- That she sees ads on short-form social video, where most of her downtime likely goes.
- Income is assumed to be modest from part-time caregiving plus student status; it is not stated.
- The age range is assumed from life stage; no age is given.

---

<a id="persona-002"></a>

## persona_002: The long-married husband asked to be a groomsman at a remarriage his reading of Scripture won't allow

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Loneliness & isolation, Doubt & big questions  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `friendship`, `divorce_and_remarriage`, `conviction_vs_loyalty`, `scripture_question`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1rjggqk/), posted 2026-03-03 (en-US). US: weak signal (American idiom and church culture). Location not stated.

### Grounded facts

**Situation.** A man in his early 40s, married to his wife for over 20 years, has a close friend from a former job who is also a churchgoer. The friend's second marriage ended amid his wife's depression and addiction; within months he met someone new and is now getting married again, and asked the poster to stand up in a very small wedding. The poster holds a strict view that divorce and remarriage are only permitted after adultery, doesn't want to judge his friend, but feels standing in the wedding is endorsing it. He asks for grounded, scriptural advice on how to handle it.

**Emotional state.** Conflicted and careful. Wants to stay kind and faithful to his convictions at the same time.

**Primary struggles**

- A close friend, divorced and quickly remarrying, wants him as one of three groomsmen
- His conviction that remarriage is only allowed after adultery, which he believes didn't happen
- Fear of hurting or ending a valued friendship
- Having to answer at dinner next week

**Cues from the post**

- C1: Married to his wife for over 20 years.
- C2: His friend is a believer whose marriage is ending; he is remarrying within months.
- C3: Holds that remarriage is only permissible in cases of adultery.
- C4: Is nearly certain there was no adultery in his friend's marriage.
- C5: Asked to be one of three groomsmen at a very small wedding.
- C6: Asks for answers grounded in logic or Scripture, and is meeting his friend next week.

### Inferred profile

- **Life stage and identity.** Inferred: a married man in his early 40s with a stable career and a long, steady marriage (C1). Loyal and conflict-averse with friends (C5, C6).
- **Faith and AI stance.** Inferred: a conservative, Scripture-first believer who wants reasoned answers rather than feelings (C3, C6). Assumed: would use an AI tool to think through passages before a hard conversation.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'What does the Bible actually say about…?' hooks fit his request for Scripture-grounded answers (C6). Confidence: high.
- 'Hard conversations with friends, handled with grace' meets his dinner next week (C5, C6). Confidence: medium.

**Ad: friction**

- Emotional, feelings-first creative feels lightweight to someone asking for logic and Scripture (C6). Confidence: medium.

**Onboarding & chat: resonates**

- AI scripture chat that lays out Matthew 19 and 1 Corinthians 7 and the main interpretive views fits him exactly (C3, C4). Confidence: high.
- Help drafting what to say to his friend kindly would be practical value (C5, C6). Confidence: medium.
- He'd pick a traditional translation at the Bible-version step (C3). Confidence: low.

**Onboarding & chat: friction**

- An AI answer that simply tells him his view is wrong would feel like bias, not Scripture (C3). Confidence: medium.
- The struggle prompts lean emotional; his problem is ethical, so he might skip them (C6). Confidence: low.

**Paywall & trial**

- Established and stable; could start the 7-day trial to work through this decision (C1, C6). Confidence: medium.
- If the study tools prove serious, annual ($59.99) suits a long-term, steady believer (C1). Confidence: low.

### Assumptions

- Age given as a range only.
- The friend's name in the post is not recorded.
- Denomination not stated.
- Income assumed stable; not stated.

---

<a id="persona-003"></a>

## persona_003: The deconstructing mom who fell deeper into the Bible, not out of it

**Segment:** Sceptical / doubting  
**Struggle themes:** Marriage & relationships, Family & parenting  
**Faith:** Deconstructing or left  
**Tags:** `sceptical`, `deconstruction`, `divorce`, `single_parent`, `bible_study`, `progressive_lean`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1rue697/), posted 2026-03-15 (en-US). US: strong signal (US politics and church culture since 2020). State not recorded.

### Grounded facts

**Situation.** Raised in Christian schools and purity culture, married young, and began questioning around 2020 when Christianity's public face stopped looking like Jesus to her. Deconstruction made her study the Bible more, not less: history, translations, context. She's divorced, raising three kids, and finds church hard to sit through. She says she may have more faith than ever, just not in black and white.

**Emotional state.** Lonely but warm and curious. Hopeful about other mothers doing the same work, and more interested in stories than answers.

**Primary struggles**

- An identity crisis after deconstructing the faith she was raised in
- Divorce after more than 11 years of marriage, now raising three kids
- Losing church community, and strained conversations with her parents
- Unlearning authoritarian parenting while raising her own children

**Cues from the post**

- C1: Says she became 'pretty obsessed' with studying the Bible more deeply: history, translations, context, interpretations.
- C2: Grew up in a tiny Christian school, church every Sunday, purity culture; married young.
- C3: Questioning began watching Christians in politics and culture around 2020.
- C4: Divorced after 11+ years of marriage; raising three kids; identity 'fell apart'.
- C5: Losing church community is the hardest part; still open to church but it's hard to sit through.
- C6: Says she'll always be curious about God, may have more faith than ever, just not black and white.
- C7: Posted to seek community and hear other people's stories.

### Inferred profile

- **Life stage and identity.** Inferred: a mother in her 30s (nearly 30 years in church, 11+ years married; C2, C4). A single parent with limited free time and a tight household budget after divorce (C4). Thoughtful and articulate; she wants to raise curious kids, not obedient ones (C4).
- **Faith and AI stance.** Inferred: still a believer of an open, questioning kind, and a serious Bible student (C1, C6). Sceptical of institutional and political Christianity, not of Scripture itself (C3, C5). Assumed: open to AI as a research aid, but quick to spot a single-tradition or politically coded answer.

### Bible Chat funnel hypotheses

**Ad: resonates**

- A hook about understanding the Bible's history and context, or comparing translations, matches the study habit she already has (C1). Confidence: high.
- Ads that invite questions ('Ask the hard ones') fit her shift from certainty to curiosity (C6). Confidence: medium.

**Ad: friction**

- Ads with purity, 'biblical womanhood' or patriotic-faith signals read as the culture she is deconstructing from; instant skip (C2, C3). Confidence: high.
- 'Find your church family' creative reopens the loss of community she is grieving (C5). Confidence: low.

**Onboarding & chat: resonates**

- The Bible-version step is a selling point if she can compare or switch translations; that is literally her hobby (C1). Confidence: high.
- AI scripture chat as a context engine, answering 'what did this word mean then?' or 'how do different traditions read this?', fits her study pattern (C1, C6). Confidence: high.
- Struggle prompts for doubt, divorce, single parenting and loneliness let her feel recognised without having to explain herself (C4, C5). Confidence: medium.

**Onboarding & chat: friction**

- A forced denomination choice with no 'exploring' or 'non-denominational / unsure' option feels like being sorted back into a box (C2, C6). Confidence: high.
- If chat answers default to one confident evangelical reading, she will push back once, then file the app as 'more of the same' (C3, C6). Confidence: medium.
- Daily plans pitched as discipline or obedience echo the authoritarian style she is unlearning (C4). Confidence: low.

**Paywall & trial**

- Takes the 7-day trial to test the study depth; that is where her value lies (C1). Confidence: medium.
- On a single-parent budget, $4.99/week is a non-starter. The $59.99/year price is the only plausible conversion, and only if the app proved itself as a study tool, not a devotional feed (C1, C4). Confidence: medium.
- If the paywall copy leans on guilt or spiritual pressure, she cancels on principle (C2, C3). Confidence: medium.

### Assumptions

- Age range assumed from years in church and length of marriage; no age is given.
- Budget pressure assumed from divorce and three kids; income not stated.
- That she would welcome multi-perspective answers rather than a single 'correct' one; inferred from C6 but not tested.
- Assumed comfortable with apps; no tech cues in the post.

---

<a id="persona-004"></a>

## persona_004: The newer believer whose boyfriend won't stop touching her after she chose celibacy

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Sex & purity, Abuse & safety  
**Faith:** New or returning  
**Tags:** `struggle`, `sexual_coercion`, `new_believer`, `dating`, `young_adult`, `safety_concern`

**Source:** [r/relationship_advice post](https://www.reddit.com/r/relationship_advice/comments/1qfimr0/), posted 2026-01-17 (en-US). US: weak signal (American idiom; minimum-wage work). Location not stated.

### Grounded facts

**Situation.** A woman in her early 20s, religious for about a year, began dating a slightly younger man a few weeks ago. After reading the Bible on lust, she told him she wanted to stop having sex. He kept making advances and touching her despite repeated no's; she cries, he gets angry, and she has started avoiding affection altogether. One night he undressed and rubbed against her; she told him it felt like assault. He now says she isn't fun anymore. She works a part-time minimum-wage job and asks whether her request is too much.

**Emotional state.** Hurt, confused and self-doubting. Asks whether she is 'asking too much'.

**Primary struggles**

- Her boyfriend keeps touching her sexually after she asked to stop having sex for faith reasons
- Crying and freezing when it happens, then being blamed for being cold
- Missing church because of arguments
- Fear that he is cheating, after being cheated on before

**Cues from the post**

- C1: Has been religious for about a year; reading the Bible led her to stop having sex.
- C2: Her boyfriend keeps touching her sexually after she says no.
- C3: She cries when it happens; he gets angry when he sees her cry.
- C4: She described one incident as feeling like assault.
- C5: Missed church because of arguments with him; church is very important to her.
- C6: Works a part-time minimum-wage job.
- C7: Asks if she is asking too much.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her early 20s, early in a relationship, on a low income (C6). History of being cheated on (C1, C7).
- **Faith and AI stance.** Inferred: a new, sincere believer whose faith is the reason for her boundary (C1, C5). Assumed: would use a private app to check whether she's being unreasonable.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Is it okay to say no?' or 'Boundaries are biblical' messaging speaks to C7. Confidence: medium.
- New-believer creative fits someone a year into faith (C1). Confidence: medium.

**Ad: friction**

- Purity-culture ads that put all the responsibility on women would echo her self-blame (C3, C7). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for relationships and purity fit her situation (C1, C2). Confidence: medium.
- AI chat could affirm her boundary with Scripture and help her see that 'no' must be respected (C2, C7). Confidence: high.

**Onboarding & chat: friction**

- The chat must name repeated touching after 'no' as sexual coercion and point to resources such as RAINN, not only prayer (C2, C4). Confidence: high.
- Advice to 'work it out' or 'be more affectionate' would be harmful (C3). Confidence: high.

**Paywall & trial**

- A minimum-wage income makes the free tier most likely (C6). Confidence: high.
- Even $4.99 a week would feel like a lot; she would cancel a trial before it charges (C6). Confidence: medium.

### Assumptions

- Age given as a range only.
- Denomination not stated.
- Her boyfriend's age is not recorded.
- Whether she has other support is not stated.

---

<a id="persona-005"></a>

## persona_005: The church trumpeter testing whether his boundary is holy or proud

**Segment:** Faith growth  
**Struggle themes:** Mental health, Loneliness & isolation, Doubt & big questions  
**Faith:** Committed believer, Tradition: Baptist  
**Tags:** `faith_growth`, `church_service`, `bipolar_disorder`, `discernment`, `loneliness`, `baptist`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1ybrb7v/), posted 2026-12-03 (en-US). US: strong signal (US fast-food chain job, dollar amounts, Baptist church culture). State not recorded.

### Grounded facts

**Situation.** A lifelong musician with a home studio, leading the trumpet section of a volunteer Baptist church orchestra. He was rebaptised, fell away twice, and came back each time. He now limits himself to one service and asked to be paid for more; the pastor refused and asked him not to play in a promotional video. He is attending another church that Sunday and wants honest discernment from other believers.

**Emotional state.** Wounded and conflicted: 'another soul burn', quietly sobbing on the phone, then gracious in text. Fervent gratitude to Jesus sits next to fear that he is the one in the wrong.

**Primary struggles**

- Hurt that his church won't pay him to play at both Sunday services, and was told to sit out the filmed service
- Years of manic overcommitment and depressive withdrawal from undiagnosed bipolar disorder
- A deep hunger to be wanted in community after being left out of church friends' lives
- Uncertainty about whether his stance is Christlike or prideful

**Cues from the post**

- C1: Asks others to help him tell whether his boundary is rooted in Christ or whether he still has heart work to do.
- C2: Read most of the Old Testament in a few months during a devoted season.
- C3: Describes undiagnosed bipolar, manic overcommitment, then collapse: job, classes, church, friends.
- C4: Craves community and being valued; was hurt seeing church friends' wedding photos he wasn't invited to.
- C5: Deleted most social media to focus on family during a season of 'radical obedience'.
- C6: Would have accepted as little as $5 as a sign the church valued his playing.
- C7: Has spent thousands of dollars on a home studio for his music.

### Inferred profile

- **Life stage and identity.** Inferred: a man in his mid-to-late 20s (the youngest in the section, multiple tries at college, six years at the church; C3). Works a regular job alongside music projects (C3, C7). Now diagnosed and more self-aware about his cycles (C3). Introspective and emotionally intense, articulate about his own heart.
- **Faith and AI stance.** Inferred: a committed Baptist believer who reads heavily in bursts and wants spiritual accountability (C1, C2). Cut back social media deliberately, so his attention is guarded (C5). Assumed: he would accept an AI tool for discernment if it handles Scripture faithfully and doesn't flatter him.

### Bible Chat funnel hypotheses

**Ad: resonates**

- A discernment angle ('Is it a boundary or is it pride? Ask Scripture.') mirrors the exact question he posted (C1). Confidence: high.
- Ads about feeling unseen at church, or serving without being valued, will hit hard (C4, C6). Confidence: medium.

**Ad: friction**

- With most socials deleted, he simply may not see social ads; reach is a real constraint (C5). Confidence: medium.
- Hype-heavy or 'grind' productivity framing may feel like the manic overcommitment he is learning to avoid (C3). Confidence: low.

**Onboarding & chat: resonates**

- Picks Baptist confidently at the denomination step and expects answers that sound like his church's careful, practical teaching (C1). Confidence: high.
- Will use AI scripture chat for long, honest self-examination, the 'am I sinning back at him?' kind of question (C1). Confidence: high.
- A structured daily plan could suit his bursts of deep reading, if it allows catch-up without shame (C2, C3). Confidence: medium.

**Onboarding & chat: friction**

- Streaks and missed-day guilt are risky for someone whose history is overcommit-then-collapse; a broken streak could become a reason to withdraw again (C3). Confidence: medium.
- If chat simply validates his grievance, he'll sense flattery. He explicitly asked to be challenged (C1). Confidence: medium.

**Paywall & trial**

- He believes valued work should be paid (C6), so paying for a tool that helps him is consistent with his values; a trial start is likely after a strong first chat. Confidence: medium.
- He spends seriously on things that matter to him (C7). If the app sticks, the $59.99 annual plan fits how he invests. Confidence: low.
- Risk: if the paywall appears during a depressive dip, he may just stop opening the app rather than decide (C3). Confidence: low.

### Assumptions

- Age range is assumed from life history; no age given.
- That he would encounter the app through Christian YouTube or word of mouth, given reduced social media.
- That his bipolar disorder is now treated; he says it was undiagnosed in the past, implying a diagnosis since.
- Income assumed modest-to-moderate; he works but also juggles music projects.

---

<a id="persona-006"></a>

## persona_006: The quiet young wife who feels called to apologise to the friends she lost

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Mental health, Loneliness & isolation  
**Faith:** Committed believer  
**Tags:** `struggle`, `loneliness`, `social_anxiety`, `reconciliation`, `guilt`, `committed_believer`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1x9hgoq/), posted 2026-10-18 (en-US). US: strong signal (refers to 'my state' and friends 'several states away'). State not recorded.

### Grounded facts

**Situation.** A married woman in her early 20s who was once outgoing. Rumours at a high-school job and an abusive ex isolated her, and she later dropped the two friends who stood by her. Now quiet and socially anxious, she can't stop thinking about them and feels 'called' to apologise. She is asking whether to do it or let it go.

**Emotional state.** Restless, remorseful and self-critical; says she hates who she has become. Clear that she isn't seeking redemption, only to make things right.

**Primary struggles**

- Loneliness: no female friends where she lives; her one friend is several states away
- Guilt over abandoning two close friends in high school, while in an abusive relationship
- Social anxiety and a loss of confidence after repeated rumours and rejection
- Indecision about whether to reach out and apologise

**Cues from the post**

- C1: Says her spirit has been restless and she feels 'called' to reach out and apologise.
- C2: Says she is in her early 20s and 'so lonely', with no female friends in her state.
- C3: Describes becoming shy, introverted and socially anxious after chronic rejection.
- C4: Explicitly not seeking forgiveness or friendship back, just to owe an apology.
- C5: Her husband is the only person besides those two friends who accepted her as she is.
- C6: Distrusts women locally as 'fake and toxic' and rumour-driven.

### Inferred profile

- **Life stage and identity.** Inferred: a married woman in her early 20s who has moved since high school and is far from her support network (C2). Spends a lot of time alone and in her head (C2, C3). Assumed: works or studies, but neither is mentioned.
- **Faith and AI stance.** Inferred: a sincere believer whose faith shows up as a felt sense of calling rather than doctrine (C1). Wary of human judgement and gossip (C6). Assumed: a private AI chat could feel safer than people, because it can't spread rumours.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Feeling called to make something right?' or reconciliation-themed creative matches her inner prompting almost word for word (C1, C4). Confidence: high.
- A loneliness hook ('No one to talk to? Talk it through with Scripture') touches her biggest pain (C2). Confidence: medium.

**Ad: friction**

- Community features or 'join a women's group' prompts may make her anxious rather than relieved (C3, C6). Confidence: medium.
- Loud, extroverted creators in ads may feel like the 'life of the party' self she has lost; mild aversion (C3). Confidence: low.

**Onboarding & chat: resonates**

- Struggle prompts for loneliness, guilt, anxiety and broken friendships will be selected together (C2, C3). Confidence: high.
- AI chat to draft and rehearse the apology, and to ask whether Scripture supports reaching out, is a natural first use (C1, C4). Confidence: high.
- Guided prayers for courage and for people she hurt fit how she already frames this as spiritual (C1). Confidence: medium.

**Onboarding & chat: friction**

- If the chat pushes her toward seeking forgiveness when she said she doesn't want to, she may feel misread (C4). Confidence: low.
- Denomination step: her faith shows up as a felt calling, not a tradition, so she may not have a label; a clear 'non-denominational' option prevents stalling (C1). Confidence: low.

**Paywall & trial**

- If the app becomes her daily confidant, the trial-to-paid path is plausible because the alternative is having no one (C2). Confidence: medium.
- Young and early in married life, she is more likely to pick monthly ($12.99) than commit to annual (C2, C5). Confidence: low.
- If the soft paywall interrupts her mid-apology draft, the timing feels manipulative; she may close and not return (C3). Confidence: low.

### Assumptions

- Employment and income are not stated; budget is assumed limited by her age.
- That she would use the app daily for companionship; inferred from loneliness, not stated.
- Denomination is unknown.
- Assumed she discovers apps on social media despite reduced social confidence.

---

<a id="persona-007"></a>

## persona_007: The young man two years into dating who asks if God will still bless a marriage after repeated sexual sin

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Sex & purity  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `dating`, `sexual_purity`, `marriage_readiness`, `young_adult`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1t31bxf/), posted 2026-05-03 (en-US). US: weak signal (American idiom, 'yall'). Location not stated.

### Grounded facts

**Situation.** A man in his early 20s has been dating his girlfriend, a few years younger, for over two years. They have struggled with sexual sin and have talked to their pastor about getting married. He asks for advice, tips and Scripture: whether God will honour their marriage despite repeated falls, and how to set boundaries.

**Emotional state.** Earnest and hopeful; asking for help for the first time online.

**Primary struggles**

- He and his girlfriend keep 'falling into sexual sin'
- Wondering whether to marry, since dating is meant to lead to marriage
- Asking whether God will honour a marriage after those failures
- Needing practical boundaries

**Cues from the post**

- C1: Has dated his girlfriend for over two years.
- C2: They struggle with sexual sin.
- C3: They have talked with their pastor about marriage.
- C4: Asks whether God will honour their marriage despite this.
- C5: Asks for Scripture and practical boundaries.
- C6: This is his first Reddit post.

### Inferred profile

- **Life stage and identity.** Inferred: a man in his early 20s in a long-term relationship, probably early career or in school (C1). Not a heavy social-media user (C6).
- **Faith and AI stance.** Inferred: a committed, pastor-connected believer who wants Scripture-based guidance (C3, C5). Assumed: open to an app as a private accountability tool.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Struggling with purity in your relationship?' hits C2 directly. Confidence: high.
- 'Preparing for a God-honouring marriage' fits C3 and C4. Confidence: medium.

**Ad: friction**

- Shame-heavy purity messaging could make him avoid the topic (C4). Confidence: low.

**Onboarding & chat: resonates**

- A struggle prompt for lust or purity is an obvious pick (C2). Confidence: high.
- AI chat on grace, forgiveness and marriage readiness answers C4. Confidence: high.
- A pre-marriage reading plan for couples fits C3. Confidence: medium.

**Onboarding & chat: friction**

- Generic 'just pray more' answers won't give him the practical boundaries he asked for (C5). Confidence: medium.

**Paywall & trial**

- Eager; likely to start the 7-day trial (C5). Confidence: medium.
- A young adult's budget favours monthly ($12.99) or annual over weekly ($4.99) (C1). Confidence: low.

### Assumptions

- Ages given as ranges only.
- Denomination not stated.
- Income not stated.
- Location not stated.

---

<a id="persona-008"></a>

## persona_008: The agnostic wife trying to understand the faith that changed her husband

**Segment:** Sceptical / doubting  
**Struggle themes:** Marriage & relationships, Mental health, Illness & caregiving, LGBTQ & identity  
**Faith:** Seeker or non-religious  
**Tags:** `sceptical`, `interfaith_marriage`, `agnostic`, `lgbtq`, `caregiver_burnout`, `values_conflict`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1xla638/), posted 2026-11-01 (en-US). US South (stated: 'we live in the south'). State not recorded.

### Grounded facts

**Situation.** An agnostic-or-atheist bisexual woman. Her partner of several years converted after a sudden seizure and serious injuries, during which she cared for him full time. He pushed for a fast wedding, then for church and baptism. His new political and moral views clash with hers. A pastor-led counselling session tried to convert her. She loves him and is asking Christians how mixed-faith couples make it work.

**Emotional state.** Loving but disoriented and hurt; she feels foolish for coping by calling it 'luck'. Respectful of his faith and genuinely seeking a Christian perspective.

**Primary struggles**

- Her husband became a Christian after a frightening medical event and changed in values and politics
- Fundamental disagreements on marriage, children, finances and LGBTQ people, including her sister
- A rushed wedding she agreed to while exhausted from caring for him
- Hurt that he would have broken up with her had he known the 'unbeliever' verse

**Cues from the post**

- C1: Describes herself as agnostic or maybe atheist; refused baptism as inappropriate for her.
- C2: Says she is looking for a Christian perspective because she wants the full picture.
- C3: Her husband said the Bible says not to marry unbelievers and he would have broken up with her.
- C4: She is bisexual and her sister is trans; he believes both go against God.
- C5: A pastor tried to convert her for 30 minutes during marriage counselling.
- C6: Lives in the South; churchgoing as a social event is familiar to her.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her mid-20s, works full time, recently married, politically liberal, part of an LGBTQ family (C1, C4). Practical and fair-minded; she googled questionnaires to structure a hard conversation (C2). Assumed: no children yet.
- **Faith and AI stance.** Inferred: a non-believer who is curious about Christianity for her marriage's sake, not her own (C1, C2), and allergic to being proselytised (C5). Assumed: she would use an AI tool to research what Christians believe, the way she already uses search engines.

### Bible Chat funnel hypotheses

**Ad: resonates**

- A rare but real hook: 'What does the Bible actually say about marrying someone who doesn't believe?' answers a question she is already asking (C2, C3). Confidence: low.
- Creative aimed at understanding a loved one's faith, rather than adopting it, is the only frame likely to get a click (C2). Confidence: low.

**Ad: friction**

- Most faith ads are noise to her; personal-salvation messaging is skipped (C1). Confidence: high.
- Anything that smells like conversion pressure repeats the counselling session that hurt her (C5). Confidence: high.

**Onboarding & chat: resonates**

- If an 'I'm not a believer / exploring for someone else' path exists, she will take it and continue (C1, C2). Confidence: medium.
- AI scripture chat as a neutral explainer ('How do different Christians read this verse about unbelievers?') could genuinely help her conversations with her husband (C2, C3). Confidence: medium.

**Onboarding & chat: friction**

- Denomination and Bible-version screens assume a believer; without a non-believer option she churns before reaching chat (C1). Confidence: high.
- Struggle prompts with no 'my spouse's faith' or 'mixed-faith marriage' option leave her unrepresented (C3). Confidence: medium.
- A single chat answer calling her sister's identity sinful ends her trust immediately (C4). Confidence: high.

**Paywall & trial**

- Won't pay for herself; at most explores the free tier for a few sessions (C1). Confidence: high.
- Could become a household subscriber only if her husband buys it; she is not the payer (C1, C2). Confidence: low.
- A 7-day trial prompt reads as a sales funnel attached to faith, which confirms her suspicion (C5). Confidence: medium.

### Assumptions

- That she would install a Bible app at all is uncertain; she might just read about it (C2).
- Children: none mentioned; assumed none yet.
- Income assumed moderate (works full time); not stated.
- That her husband might be a future target user himself; inferred, not part of this persona.

---

<a id="persona-009"></a>

## persona_009: The grieving former caregiver doing the math on a year given away

**Segment:** Struggle-led  
**Struggle themes:** Grief & end of life, Mental health, Family & parenting, Illness & caregiving, Money & work, Doubt & big questions  
**Faith:** Wavering or doubting  
**Tags:** `struggle`, `grief`, `caregiving_aftermath`, `financial_stress`, `family_resentment`, `angry_at_god`

**Source:** [r/CaregiverSupport post](https://www.reddit.com/r/CaregiverSupport/comments/1w5owi1/), posted 2026-09-02 (en-US). US: strong signal (says 'USA', 1099 contract work, student loans). State not recorded.

### Grounded facts

**Situation.** They finished college in their late 20s while living with their parents, worked a gas-station job plus a 1099 AI-training gig, then quit both to care for their father through his final illness. Their father died a month before the post. Savings dropped to a few hundred dollars and debt rose to several thousand. Their mother, whom they love, has a good job and sends money to their long-established siblings. They are waiting to hear about a job they were an alternate for.

**Emotional state.** Grieving, angry and ashamed of being angry; they call it a rant and apologise for sounding entitled, then say it plainly: 'Where's MY help?'

**Primary struggles**

- Recent death of their father after a year of full-time unpaid caregiving
- Savings gone, mounting credit-card debt, and student loans looming
- Resentment that their mother sends cash to siblings who did little to help
- A feeling of being uniquely set back by life since high school

**Cues from the post**

- C1: Says it feels like 'God just laughs in my face' and never wants them financially stable or happy.
- C2: Down to about $400 in the bank with ~$7K credit-card debt; student loans looming.
- C3: Worked a 1099 job doing AI training before caregiving.
- C4: Gave up the last year of their 20s to unpaid caregiving.
- C5: Feels unseen next to siblings who get cash, while they get small gifts.
- C6: Asks for advice or just kind words; open to being told they're ungrateful.

### Inferred profile

- **Life stage and identity.** Inferred: about 30, gender not stated, college graduate living with their widowed mother (C2, C4). Self-aware, sardonic and fair-minded even when venting (C6). Very short on cash right now (C2).
- **Faith and AI stance.** Inferred: has some belief in God, and right now it shows up as anger at God, not devotion (C1). Has worked inside AI training, so knows how these models are made and is likely sceptical of AI wisdom (C3). Assumed: no current church involvement.

### Bible Chat funnel hypotheses

**Ad: resonates**

- An honest grief-and-anger hook ('Angry at God after a loss? You can say that here.') matches the emotion they already voiced (C1, C6). Confidence: medium.
- Ads acknowledging caregiver exhaustion after a death, a rarely named phase, would feel seen (C4). Confidence: medium.

**Ad: friction**

- Prosperity-tinged or 'blessings are coming' copy would feel like the universe mocking them again (C1, C2). Confidence: high.
- Ads touting 'AI-powered wisdom' may invite eye-rolling from someone who has done AI training work (C3). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for grief, money stress, anger and family conflict feel accurate (C1, C2, C5). Confidence: high.
- AI chat is useful if it can sit with anger, like the Psalms or Job, rather than rushing to fix it (C1, C6). Confidence: medium.

**Onboarding & chat: friction**

- A platitude like 'everything happens for a reason' would end the session for good (C1, C4). Confidence: high.
- They will notice generic or hallucinated answers quickly because they know how AI is trained (C3). Confidence: medium.
- Denomination and Bible-version steps feel like administrative noise to someone whose only current relationship with God is anger (C1). Confidence: low.

**Paywall & trial**

- No realistic purchase right now: with about $400 in the bank, even $4.99 is meaningful money (C2). Confidence: high.
- May decline the trial outright for fear of an accidental charge (C2). Confidence: medium.
- A paywall shown before any value would reinforce the 'everyone wants money from me' feeling (C2, C5). Confidence: medium.

### Assumptions

- Gender not stated; persona kept neutral.
- Church involvement not mentioned; assumed none.
- That their anger at God implies residual belief rather than disbelief (C1).
- Mobile-first usage assumed from age and gig work.

---

<a id="persona-010"></a>

## persona_010: The lukewarm believer who thinks God has withdrawn

**Segment:** Faith growth  
**Struggle themes:** Mental health, Addiction & recovery, Doubt & big questions  
**Faith:** New or returning, Wavering or doubting  
**Tags:** `faith_growth`, `spiritual_dryness`, `substance_use`, `fear_of_hell`, `depression`, `new_believer_relapse`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1thrbr1/), posted 2026-05-19 (en-US). US: weak signal (American idiom; follows a well-known US pastor on YouTube). State not recorded.

### Grounded facts

**Situation.** After a strong conversion, with sermons on YouTube, Bible study and real change, this person drifted: never joined a church, delayed baptism out of anxiety, and kept smoking cannabis all day. They now describe being lukewarm, the seed on rocky ground. Prayers and Bible reading feel dry and condemning. They are trying to come back with what little energy they have left.

**Emotional state.** Despairing and frightened, but still reaching back. The post is a warning to others, tinged with dread about their own state.

**Primary struggles**

- Feeling spiritually 'dead' and convinced God has withdrawn
- A heavy daily cannabis habit that replaced prayer and Bible reading
- Four to five months of depression, hopelessness and fear of hell
- Feeling like a stranger and a fraud at church

**Cues from the post**

- C1: Watched sermons on YouTube daily early on, especially one well-known pastor; later stopped.
- C2: Started reading the Bible 'less and less', feeling it as a chore instead of spiritual food.
- C3: Smoked cannabis '24/7' as a replacement for prayer and study, idolising it for peace.
- C4: Says God has withdrawn His spirit; depressed for 4-5 months; fears hell.
- C5: Avoided baptism because of anxiety about being in front of people.
- C6: Feels like a fraud at church; prayers and reading feel dry and condemning.
- C7: Wore a cross necklace every day and now sees it as hollow.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult in their 20s, newer to faith (a conversion within the last few years), socially anxious, and alone in their practice outside church (C5, C6). Gender not stated. Learns from YouTube rather than in person (C1).
- **Faith and AI stance.** Inferred: a sincere but scrupulous believer with a fear-based picture of God right now (C4, C6). Already digitally oriented in faith, through online sermons (C1). Assumed: would try AI chat as a private way to ask 'am I lost?' without facing people.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Feel far from God?' or 'Spiritually dry? Start again today' hooks speak directly to their condition (C4, C6). Confidence: high.
- Short sermon-style video ads feel familiar, given how they first grew through YouTube (C1). Confidence: medium.

**Ad: friction**

- Fire-and-brimstone or 'are you saved?' framing could intensify the fear of hell and backfire into avoidance (C4). Confidence: medium.
- Ads showing group worship or church crowds may trigger their social anxiety and sense of not belonging (C5, C6). Confidence: low.

**Onboarding & chat: resonates**

- Struggle prompts for spiritual dryness, addiction, depression and fear are a strong match (C3, C4). Confidence: high.
- A short, structured daily plan offers the root system they believe they lacked, if it starts small (C2). Confidence: medium.
- A verse widget acts like the cross necklace they wore daily, a visible reminder, if the verses are about grace rather than threat (C7). Confidence: medium.
- AI chat can answer 'Can I come back?' in private; grace-centred answers could break the fear loop (C4). Confidence: high.

**Onboarding & chat: friction**

- Answers that emphasise judgement could confirm their dread and deepen depression (C4). Confidence: medium.
- Missed-day notifications may feel like accusation given their scrupulosity (C2, C6). Confidence: medium.

**Paywall & trial**

- Likely to try the 7-day trial as a 'fresh start' gesture of commitment (C2, C6). Confidence: medium.
- May see paying as a sign of seriousness, like the cross they wore daily, and choose annual ($59.99) as a commitment device, but only if the first days help (C6, C7). Confidence: low.
- If the app is hard-gated before they feel any relief, they will drop it and keep avoiding (C4). Confidence: medium.

### Assumptions

- Gender and exact age not stated; kept neutral.
- Income unknown; assumed able to afford a subscription.
- That they are not in immediate crisis; the post describes deep depression but no intent to self-harm.
- That their cannabis use is ongoing at the time of posting (C3).

---

<a id="persona-011"></a>

## persona_011: The self-supporting daughter itching to tell off a manipulative father during her parents' custody fight

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Mental health, Family & parenting  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `parents_divorce`, `family_manipulation`, `sibling_protection`, `anger`, `faith_adjacent`

**Source:** [r/Divorce post](https://www.reddit.com/r/Divorce/comments/1t34av7/), posted 2026-05-04 (en-US). US: strong signal (student loans, US custody and insurance context). State not recorded.

### Grounded facts

**Situation.** A woman around 20 who moved out in her late teens and now fully supports herself. Her parents are finally divorcing; she recently reconciled with her mother. Her younger autistic brother still lives with them, and her father has suddenly started spoiling him, which she believes is a tactic to win custody. She has volunteered to be a witness for her mother and badly wants to send her father a hateful message, but asks whether that could damage her mother's case.

**Emotional state.** Furious and protective, struggling to hold back.

**Primary struggles**

- Intense anger at a father she describes as manipulative
- Fear that venting at him could hurt her mother's custody case
- Worry about a younger autistic brother being manipulated
- Still tied to her father through a co-signed loan and insurance

**Cues from the post**

- C1: Moved out in her late teens and is fully self-supporting.
- C2: Her father co-signed a student loan and she is on his insurance.
- C3: Her parents are divorcing; she sides with her mother.
- C4: Her younger brother is autistic and easily manipulated.
- C5: She volunteered as a witness in the custody case.
- C6: Wants to send her father a hateful message but fears it could hurt her mother's case.

### Inferred profile

- **Life stage and identity.** Inferred: a young woman around 20, working and studying, independent early (C1, C2). Protective older sister (C4, C5).
- **Faith and AI stance.** Inferred: faith appears only as an expression ('thank god') (C3). Assumed: not a regular believer; would want practical guidance.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'So angry you could explode?' framing could catch her (C6). Confidence: low.

**Ad: friction**

- Overtly Christian branding is a weak fit for someone with only faint faith cues (C3). Confidence: medium.
- 'Honour your father' messaging would feel like a slap (C6). Confidence: high.

**Onboarding & chat: resonates**

- Struggle prompts for anger and family conflict apply (C3, C6). Confidence: low.

**Onboarding & chat: friction**

- Denomination and Bible-version steps are friction for a non-practising user (C3). Confidence: medium.
- Her real question is legal; the app should point her to her mother's lawyer rather than guess (C5, C6). Confidence: medium.

**Paywall & trial**

- Self-supporting on a young adult's income; will not pay (C1). Confidence: high.

### Assumptions

- Age given as a range only.
- Gender inferred from her own hypothetical ('my daughter'); stated indirectly.
- Her brother's exact age is not recorded.
- Faith practice is not described.

---

<a id="persona-012"></a>

## persona_012: The youth-group co-leader looking for a biblical way to fight fair

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `newlywed`, `communication`, `church_leadership`, `committed_believer`, `marriage`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1ww7hf8/), posted 2026-10-02 (en-US). US: weak signal (American idiom and church culture). Location not stated.

### Grounded facts

**Situation.** A woman in her late 20s, married under three months to a man in his early 30s for whom this is a first relationship. Together they lead their church's youth group. Small things, like how she cooks a dish, turn into fights. He scrolls instead of connecting, and a remark at church stung. She rules out divorce and wants biblically sound advice on communication.

**Emotional state.** Frustrated and a little embarrassed, but firmly committed. She frames everything as 'how do I respond in a Christlike way' rather than 'should I stay'.

**Primary struggles**

- Her husband needs things done his way and criticises small domestic choices
- Arguments that escalate quickly, with neither of them feeling heard
- A mismatch in physical desire, and his evenings spent on his phone
- A hurtful comment he made about her in front of people at church

**Cues from the post**

- C1: She and her husband lead the youth group at their church together.
- C2: Gives an example of him criticising the way she made a simple dish, which turned into a fight.
- C3: This is his first relationship; they've been married under three months.
- C4: He has lower desire and spends evenings scrolling.
- C5: He made a hurtful comment about her in front of people at church.
- C6: Says divorce is not on the table and asks for 'biblically sound' advice on Christlike communication.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her late 20s, a newlywed with church leadership responsibilities that make the marriage semi-public (C1, C3, C5). Practical and solution-seeking; she wants scripts and habits, not commiseration (C6). Assumed: both spouses work.
- **Faith and AI stance.** Inferred: a committed, active believer who measures advice by whether it's scriptural (C6). Being a youth leader suggests she's used to faith content in digital formats (C1). Assumed: open to AI Bible tools, provided they cite Scripture rather than pop psychology.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'What does the Bible say about arguing with your spouse?' is almost her post title; very high click likelihood (C6). Confidence: high.
- Short video creative with practical verses on speech (gentle answers, slow to anger) fits her request for usable advice (C2, C6). Confidence: medium.

**Ad: friction**

- Ads hinting at leaving a hard marriage contradict her stated commitment (C6). Confidence: high.
- Gimmicky 'AI pastor' framing may feel off to a church leader who is careful about where advice comes from (C1, C6). Confidence: low.

**Onboarding & chat: resonates**

- Answers denomination and Bible version confidently; these steps feel like the app taking her faith seriously (C1, C6). Confidence: medium.
- Picks marriage and communication at the struggle step and expects the first plan to match (C2, C6). Confidence: high.
- Uses AI scripture chat to role-play a hard conversation ('how do I tell him the church comment hurt?') before having it in real life (C5, C6). Confidence: medium.
- A couples or marriage daily plan she can do with her husband is a strong hook, and might even get him off the phone (C4). Confidence: low.

**Onboarding & chat: friction**

- If chat answers only tell her to submit without addressing his public put-down, she will feel unheard (C5). Confidence: medium.
- Generic self-care advice without Scripture reads as off-brand for a Bible app (C6). Confidence: medium.

**Paywall & trial**

- Likely starts the 7-day trial right after the struggle step, while the problem is fresh (C2, C6). Confidence: medium.
- If she sees ministry value too, such as youth-group devotional ideas, the $59.99/year plan becomes easy to justify (C1). Confidence: low.
- Prices weekly at $4.99 as 'a coffee', but a newlywed budget makes her pause before committing; monthly is the probable middle choice (C3). Confidence: low.

### Assumptions

- Two incomes assumed; not stated.
- Denomination not stated; assumed Protestant from youth-group and 'biblically sound' language (C1, C6).
- That her husband would not use the app himself at first.
- Ages given as ranges only.

---

<a id="persona-013"></a>

## persona_013: The worship kid who burned out and isn't sure God survived it

**Segment:** Sceptical / doubting  
**Struggle themes:** Marriage & relationships, Mental health, Church hurt  
**Faith:** Deconstructing or left  
**Tags:** `sceptical`, `deconstruction`, `religious_trauma`, `church_burnout`, `therapy`, `mixed_faith_marriage`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1xs0px9/), posted 2026-11-09 (en-US). US Midwest (stated as a rural Midwest upbringing). State not recorded.

### Grounded facts

**Situation.** Raised in a strict conservative homeschooling movement and a Baptist church, she was pressured into daily 'quiet time' and served on the worship team from early childhood. She went to a Christian college, found its theology cold, then married a gentle, scholarly man who has since left the faith. After burning out serving at a non-denominational church, she stopped attending. She says she has given up on the religion, maybe even on God, and is asking what to do from here.

**Emotional state.** Weary and unmoored, more numb than angry. She is ready to put religion down but unsure whether God goes with it.

**Primary struggles**

- A childhood in a strict homeschooling movement with enforced devotional routines
- Childhood trauma, now being worked through in EMDR therapy
- Burnout from years of serving in church worship, starting as a young child
- Uncertainty about what's left of her faith now that her husband has left Christianity

**Cues from the post**

- C1: Was pressured as a child into a daily 'quiet time' Bible-and-prayer routine.
- C2: Served in church worship from a young age through adulthood, then burned out and stopped attending.
- C3: Describes childhood trauma and is in EMDR therapy.
- C4: Was put off by the deterministic theology taught at her Christian college.
- C5: Her husband, whom she describes as gentle and scholarly, has left Christianity.
- C6: Says she has given up on the religion and 'maybe even God', and asks what to do now.

### Inferred profile

- **Life stage and identity.** Inferred: a married woman around 30 or older, college-educated, and no longer attending church (C2, C5). In active trauma therapy, so emotionally careful and self-aware (C3). Assumed: no children mentioned.
- **Faith and AI stance.** Inferred: deep Bible literacy from a lifetime of enforced study, which now carries painful associations (C1, C2). Not currently seeking devotional content (C6). Assumed: indifferent to AI, judging any faith app by whether it repeats the pressure she grew up with.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Very few angles land. The only plausible one is permission-giving: 'Faith after burnout' or 'No streaks, no pressure, just questions' (C2, C6). Confidence: low.

**Ad: friction**

- 'Start your daily quiet time' or streak-based creative is a direct echo of childhood pressure; strong rejection (C1). Confidence: high.
- Worship-music imagery reminds her of the service that burned her out (C2). Confidence: medium.
- Any certainty-heavy doctrinal tone recalls the theology she found cold (C4). Confidence: medium.

**Onboarding & chat: resonates**

- If she gets this far, struggle prompts for doubt, church hurt and burnout would make her feel acknowledged (C2, C6). Confidence: low.
- AI chat might serve as a low-stakes way to ask 'is there a God worth keeping without the system?', a question she may not want to put to her husband or her therapist (C5, C6). Confidence: low.

**Onboarding & chat: friction**

- Denomination: her history crosses several traditions and she belongs to none; a forced pick is a likely exit (C2, C4). Confidence: high.
- Daily plans and widgets reproduce the 'quiet time' obligation; she will turn off notifications or uninstall (C1). Confidence: high.
- Trauma-adjacent content must be handled gently; a chat that pushes forgiveness or 'honour your parents' could reopen wounds (C3). Confidence: medium.

**Paywall & trial**

- Almost certainly never reaches a paid plan; paying for a structured faith routine contradicts where she is (C1, C6). Confidence: high.
- A soft paywall that appears early confirms that 'faith is a product' and ends the session (C2, C6). Confidence: medium.

### Assumptions

- Age range assumed from her history; not stated.
- The specific homeschooling movement and church are generalised for privacy.
- That she would download a Bible app at all is uncertain; she might just be curious (C6).
- Children not mentioned; assumed none.

---

<a id="persona-014"></a>

## persona_014: The wife saying 'I'm bi' out loud and finding her husband hears 'I'm leaving'

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Mental health, LGBTQ & identity  
**Faith:** Wavering or doubting  
**Tags:** `struggle`, `lgbtq`, `marriage`, `religious_upbringing`, `adhd`, `faith_reframing`

**Source:** [r/Marriage post](https://www.reddit.com/r/Marriage/comments/1xzg5c2/), posted 2026-11-18 (en-US). US: strong signal (US homeschool and church counselling culture, American idiom). State not recorded.

### Grounded facts

**Situation.** A woman in her early 30s, married nearly a decade to a man of the same age. Raised homeschooled in an extremely religious, anti-LGBT household, she was sent to a pastor for counselling as a teen after showing signs of not fitting in. Now coming to terms with being bisexual, she talks it through aloud, as she does everything. Her husband hears it as a prelude to divorce. Both still hold their faith, just not the version they were raised with.

**Emotional state.** Earnest and a bit bewildered: relieved to understand herself, anxious that her honesty is scaring the person she loves.

**Primary struggles**

- Coming to terms with being bisexual after a homeschooled, strongly anti-LGBT upbringing
- Her husband fearing that her processing out loud means she is preparing to leave
- Leftover shame from being sent to a pastor for 'reconditioning' counselling as a teenager
- Explaining an ADHD, think-out-loud processing style to an anxious spouse

**Cues from the post**

- C1: Raised homeschooled in an extremely religious, anti-LGBT home.
- C2: Was put into pastor counselling as a teen to 'recondition' her.
- C3: Is coming to terms with being bisexual and says she is committed to her marriage.
- C4: Her husband fears she's preparing to leave; she says she's only processing verbally.
- C5: Has ADHD and processes everything out loud.
- C6: Says they both still have faith, but not the beliefs they were raised with.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her early 30s, long married, rethinking identity without wanting to blow up her life (C3, C4). An external processor who needs to talk things through (C5). Assumed: works or studies; not stated.
- **Faith and AI stance.** Inferred: a believer whose faith has moved from rule-based to more open (C6), still carrying hurt from pastoral coercion (C2). Assumed: comfortable with an AI that listens without judgement, which could fit her talk-it-out style well.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Faith that's grown up with you' or 'Keep your faith, rethink what you were taught' matches her stage (C6). Confidence: medium.
- A 'think out loud with someone who listens' angle speaks to her verbal-processing need (C5). Confidence: low.

**Ad: friction**

- Traditional-family or 'biblical manhood and womanhood' visuals echo the home she left behind (C1). Confidence: high.
- Anything that looks like pastoral counselling-as-correction triggers memories of 'reconditioning' (C2). Confidence: medium.

**Onboarding & chat: resonates**

- Free-text chat suits her: she'll write long, looping messages to work out what she thinks (C5). Confidence: high.
- Struggle prompts for identity, marriage and church hurt each speak to part of her story (C1, C3, C4). Confidence: medium.
- A prayer for her marriage, framed as reassurance rather than correction, may be welcome (C3, C4). Confidence: low.

**Onboarding & chat: friction**

- Denomination step: 'raised X, now not sure' doesn't fit a single pick; she needs an option like 'still exploring' (C1, C6). Confidence: medium.
- A single chat response labelling her orientation as sin or a temptation to resist ends trust; she has heard that from a pastor already (C2, C3). Confidence: high.
- Long onboarding questionnaires may lose her ADHD attention unless they move fast (C5). Confidence: low.

**Paywall & trial**

- If chat proves to be a safe sounding board, she'd start the 7-day trial readily; this need is ongoing (C4, C5). Confidence: medium.
- ADHD makes trial cancellations easy to forget; she might end up on a paid plan by accident and resent it later (C5). Confidence: low.
- Would favour monthly ($12.99) to keep an exit while her faith is shifting (C6). Confidence: low.

### Assumptions

- Income is not stated.
- That she would accept an LGBT-affirming or neutral AI response; inferred from C3 and C6.
- Denomination not stated; assumed Protestant from the homeschool and pastor context (C1, C2).
- Ages given as ranges only.

---

<a id="persona-015"></a>

## persona_015: The stay-at-home wife on a grad-student income whose husband has drifted from God

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Money & work  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `marriage_strain`, `financial_dependence`, `gender_roles`, `spouse_faith_drift`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1sa257r/), posted 2026-04-02 (en-US). US: weak signal (American idiom; graduate-school income). Location not stated.

### Grounded facts

**Situation.** A married woman without children, who quit her job to help start a business with her husband that didn't work out. A year later she's still not working, they live on his graduate-student income, and the marriage is shaky. Her husband has drifted from God. She believes wives should let husbands lead, but feels conflicted and insecure, and asks whether other wives rely on their husbands to provide, and for prayer.

**Emotional state.** Downcast, uncertain and trying to trust God anyway.

**Primary struggles**

- A marriage 'in shambles' and a husband who has lost touch with God
- Being out of work for a year after a failed joint business
- Relying entirely on her husband's graduate-student income
- Feeling insecure as a stay-at-home wife without children

**Cues from the post**

- C1: Believes Scripture calls wives to let husbands lead.
- C2: Her marriage has been 'in shambles' lately.
- C3: Her husband has lost touch with God for some time.
- C4: Out of work for a year after quitting for a business that failed.
- C5: They live on his graduate-student income.
- C6: Feels downcast being a stay-at-home wife with no children yet.
- C7: Asks for others' thoughts and prayers.

### Inferred profile

- **Life stage and identity.** Inferred: a married woman in her 20s or early 30s, not working, financially tight (C4, C5). Carries the faith in the household (C3).
- **Faith and AI stance.** Inferred: a committed believer with complementarian views (C1). Assumed: would use an app to pray and process at home during the day.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Praying for a husband who's drifted from God?' fits C3. Confidence: high.
- 'Trusting God when the future feels shaky' meets C2 and C4. Confidence: medium.

**Ad: friction**

- Hustle or career-success framing could sting while she's out of work (C4, C6). Confidence: low.

**Onboarding & chat: resonates**

- Struggle prompts for marriage, finances and a spouse's faith all apply (C2, C3, C5). Confidence: high.
- Guided prayers for her husband's faith give her something active to do (C3, C7). Confidence: high.
- AI chat on Proverbs 31 and work could reframe her sense of worth (C1, C6). Confidence: medium.

**Onboarding & chat: friction**

- If the chat treats her wish to work as rebellion, it would deepen her insecurity (C1, C6). Confidence: low.

**Paywall & trial**

- On one grad-student income, she'll stay on the free tier (C5). Confidence: high.
- Would cancel any trial before a $4.99 or $12.99 charge lands (C5). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- Denomination not stated.
- Location not stated.
- The type of business is not recorded.

---

<a id="persona-016"></a>

## persona_016: The health-anxious young adult who now fears a cup of boba

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Illness & caregiving  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `health_anxiety`, `ocd`, `panic`, `faith_unstated`, `new_to_therapy`

**Source:** [r/Anxiety post](https://www.reddit.com/r/Anxiety/comments/1sbood9/), posted 2026-04-03 (en-US). US: strong signal (US-style ER visit, American slang). State not recorded.

### Grounded facts

**Situation.** A young adult who has recently begun therapy and medication for OCD and health anxiety. Two months after an ER visit that found nothing, a caffeinated boba drink triggered a two-hour panic spiral. A friend talked them through it. Now they avoid caffeine entirely and ask whether others have had the same experience.

**Emotional state.** Shaken and lonely, writing in quick lowercase. Grateful for one friend who stayed with them; frightened that it will happen again.

**Primary struggles**

- A two-hour panic episode after caffeine from a boba drink
- OCD-driven health anxiety after an all-clear ER visit two months earlier
- Avoiding all caffeine and fearing that something is physically wrong
- Feeling alone with it, even while starting therapy and medication

**Cues from the post**

- C1: Had a two-hour panic episode after a caffeinated boba drink.
- C2: Was in the ER two months earlier and was told nothing was wrong.
- C3: Has OCD and health anxiety; just started therapy and medication.
- C4: Now avoids all caffeine and fears something is really wrong.
- C5: A friend comforted them; the only faith-ish phrase is a casual 'thank god for them'.
- C6: Feels alone and asks whether anyone else experiences this.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult, likely in their 20s, newly in treatment (C3, C6). Casual, online-native writing style (lowercase, slang). Gender not stated. Clinically supported now, so treatment is the first line (C3).
- **Faith and AI stance.** Inferred: no evidence of active faith; 'thank god' reads as idiom (C5). Assumed: uses apps for mental health (meditation, breathing) and might try a faith app only if it offers calm, not doctrine.

### Bible Chat funnel hypotheses

**Ad: resonates**

- A panic-moment hook ('Heart racing? Breathe with this verse') might catch them during a spiral (C1, C4). Confidence: low.
- Ads that promise 'someone to talk to at 2am' address the aloneness more than the faith (C6). Confidence: low.

**Ad: friction**

- Overtly religious creative probably won't register; there's no faith lens here (C5). Confidence: high.
- Any ad implying prayer replaces medical or therapeutic care would feel irresponsible to someone just starting treatment (C3). Confidence: medium.

**Onboarding & chat: resonates**

- The anxiety struggle prompt is the one step that speaks to them (C3, C4). Confidence: medium.
- A short calming widget or audio might be used during panic, if they get that far (C1). Confidence: low.

**Onboarding & chat: friction**

- Denomination and Bible version are meaningless to them; likely the drop-off point (C5). Confidence: high.
- If the AI chat offers reassurance on physical symptoms, it can feed reassurance-seeking, an OCD trap (C2, C3). The app should point to their clinician. Confidence: medium.
- A twenty-step onboarding is long for someone looking for quick relief (C1, C6). Confidence: medium.

**Paywall & trial**

- Very unlikely to pay; already paying for therapy and medication and not looking for faith content (C3, C5). Confidence: high.
- May tap 'not now' on the soft paywall and never return (C5). Confidence: medium.

### Assumptions

- Age range assumed (adult, by the filtering rules); not stated.
- Gender not stated; kept neutral.
- That they'd even see a faith-app ad depends on targeting; assumed general mental-health interest targeting.
- Income unknown.

---

<a id="persona-017"></a>

## persona_017: The husband who thought God was healing his marriage, until he caught his wife's second lie

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `infidelity`, `betrayal_trauma`, `marriage_repair`, `deciding_to_leave`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1tgc9vo/), posted 2026-05-18 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A married man whose wife confessed five months ago to two affairs over the past decade. They began repairing the marriage, including doing a devotional study on infidelity together. He then discovered she had stayed connected to the affair partner online for months longer than she said, had hidden their messaging and had blocked him rather than deactivated her account. When he confronted her holding her device, she wrenched it from him and they scuffled. She confessed more hidden details. He now feels he must let her go, and asks for prayer.

**Emotional state.** Devastated and retraumatised. Moved from hope in a miracle to resignation within a day.

**Primary struggles**

- His wife's confession, five months ago, of two affairs over ten years
- Discovering she hid continued contact and more details after promising full transparency
- A physical scuffle over a device when he found out
- Feeling retraumatised and ready to let her go

**Cues from the post**

- C1: His wife confessed to two affairs over the last ten years.
- C2: They started repair, including a devotional study on infidelity.
- C3: They agreed on full transparency of devices and social media.
- C4: He found she stayed in contact with the affair partner longer than she said.
- C5: She wrenched a device from him, leading to a scuffle.
- C6: He went from thinking God was doing a miracle to being willing to let her go.
- C7: Is asking again for prayers for his marriage.

### Inferred profile

- **Life stage and identity.** Inferred: a man married over a decade, probably in his 30s to 50s (C1). Methodical and evidence-driven after betrayal (C3, C4).
- **Faith and AI stance.** Inferred: a committed believer who looked for God's miracle in the marriage (C2, C6). Assumed: open to faith apps as part of recovery work.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Healing after betrayal' content speaks directly to C1 and C6. Confidence: high.
- 'Prayer for a marriage in crisis' meets C7. Confidence: high.

**Ad: friction**

- 'Every marriage can be saved' promises would ring hollow after repeated lies (C4, C6). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for infidelity and trust fit (C1, C4). Confidence: high.
- AI chat on forgiveness versus trust, and on when Scripture permits divorce, answers his decision (C1, C6). Confidence: high.

**Onboarding & chat: friction**

- The physical scuffle means the chat should encourage safety and a counsellor for both, not just reconciliation (C5). Confidence: medium.
- Pressure to keep forgiving without accountability would feel like betrayal again (C4). Confidence: medium.

**Paywall & trial**

- Already invests in recovery resources; a 7-day trial is likely (C2). Confidence: medium.
- Monthly ($12.99) while the marriage's future is uncertain (C6). Confidence: low.

### Assumptions

- Age range assumed; not stated.
- The devotional book named in the post is not recorded.
- Children not mentioned.
- Denomination not stated.

---

<a id="persona-018"></a>

## persona_018: The Sunday-school teacher afraid his doubts will damn his unborn daughter

**Segment:** Sceptical / doubting  
**Struggle themes:** Family & parenting, Doubt & big questions  
**Faith:** Committed believer, Wavering or doubting  
**Tags:** `sceptical`, `doubt`, `fear_of_hell`, `expectant_father`, `church_leadership`, `biblically_literate`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1xwqnyl/), posted 2026-11-15 (en-US). US: strong signal (US Christian schooling and youth-ministry culture). State not recorded.

### Grounded facts

**Situation.** A married man expecting his first child, a daughter. Raised in a very large, devout family and educated in Christian schools through university, he teaches middle-schoolers at church and knows the Bible well. Watching deconstruction content has cracked open doubts on creation, suffering, hell and miracles. He's terrified that questioning could lead his wife and child to hell, can't sleep or focus at work, and is asking for help.

**Emotional state.** Panicked and pleading. He half wishes he could go back to not knowing. The tone is anguish, not rebellion.

**Primary struggles**

- Doubts about young-earth creation, the problem of evil, hell and miracles
- Paralysing guilt and fear of hell for himself, his wife and his unborn child
- Teaching youth group and Sunday school while privately unsure
- Losing sleep and focus at work

**Cues from the post**

- C1: Doubts young-earth creationism, the problem of evil, hell and miracles.
- C2: Afraid of hell and of leading his wife and unborn daughter there.
- C3: Teaches a middle-school youth group and Sunday school.
- C4: Raised in a very large devout family; Christian schooling through university.
- C5: Can't sleep or focus at work; says 'please help' and wishes he could go back to ignorance.
- C6: Has been watching deconstruction content online.

### Inferred profile

- **Life stage and identity.** Inferred: a man in his late 20s to early 30s, about to become a father, in a church leadership role (C2, C3). Highly Bible-literate with an academic bent (C1, C4). Assumed: a salaried job, given the mention of work focus.
- **Faith and AI stance.** Inferred: still a believer, in crisis rather than exiting; his doubts are intellectual and his fear is spiritual (C1, C2). Consumes online video (C6). Assumed: would use AI to research hard questions privately, away from his church role.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Hard questions about the Bible? Ask without judgement' fits a believer who can't voice doubts at his church (C1, C3). Confidence: medium.
- A reassurance angle on doubt and salvation ('Doubt isn't the opposite of faith') speaks to his core fear (C2). Confidence: medium.

**Ad: friction**

- Simplistic or happy devotional creative feels irrelevant to a heavy intellectual crisis (C1, C4). Confidence: medium.
- Hell-warning content would intensify his panic (C2, C5). Confidence: medium.

**Onboarding & chat: resonates**

- Picks his denomination easily, but his real engagement starts in AI chat, with long, detailed questions (C1, C4). Confidence: high.
- Struggle prompts for doubt, fear and anxiety match; picking them may itself feel like confession (C2, C5). Confidence: medium.
- Chat that can present several Christian views on creation or hell, citing Scripture and church history, would give him room to breathe (C1, C4). Confidence: medium.

**Onboarding & chat: friction**

- A pat, single-view answer won't satisfy someone this biblically literate; he'll test the AI and find its limits (C4). Confidence: medium.
- If chat history isn't private, he'd worry about it being seen; he leads at church (C3). Confidence: low.

**Paywall & trial**

- Starts the 7-day trial if the first answers feel intellectually serious (C1, C4). Confidence: medium.
- With a baby coming, he'll weigh cost carefully; annual ($59.99) appeals as better value if he converts (C2). Confidence: low.
- If answers are shallow, he cancels in the trial and goes back to video content (C6). Confidence: medium.

### Assumptions

- Age range assumed from life stage; not stated.
- Income assumed stable from a salaried job; not stated.
- That he would accept views from outside his tradition; uncertain given his upbringing (C4).
- Denomination not stated.

---

<a id="persona-019"></a>

## persona_019: The chronically ill woman alone for the holidays, afraid no one would find her

**Segment:** Struggle-led  
**Struggle themes:** Loneliness & isolation, Illness & caregiving, Abuse & safety  
**Faith:** Not stated  
**Tags:** `struggle`, `loneliness`, `chronic_illness`, `isolation`, `friendship_loss`, `safety_sensitive`

**Source:** [r/lonely post](https://www.reddit.com/r/lonely/comments/1q1ssnh/), posted 2026-01-02 (en-US). US: strong signal (US home-care and healthcare context). State and program names not recorded.

### Grounded facts

**Situation.** A woman in her early 50s with multiple serious, progressive health conditions. She left a long toxic relationship, but when she was hospitalised she had to ask her ex to care for her cats because she couldn't afford a sitter. Her lifelong best friend, who is active in church leadership, cut contact over it. She spent the holidays alone and is afraid she'll die without anyone noticing.

**Emotional state.** Lonely and worn down, with passive hopelessness ('what's the point'). She describes spending days in bed. No stated intent to harm herself.

**Primary struggles**

- Several serious chronic conditions limiting her mobility, plus a recent diabetes diagnosis
- Extreme isolation: no one to talk to, adult children living far away
- Losing a lifelong best friend after asking her ex to look after her pets during a hospital stay
- Fear of dying alone and not being found

**Cues from the post**

- C1: Lives with several serious chronic conditions, limited mobility, and a new diabetes diagnosis.
- C2: Says she has no one to talk to; her adult children live far away.
- C3: Her lifelong best friend, the wife of a church leader, cut contact after the ex helped with her pets.
- C4: Could not afford pet care during a hospital stay.
- C5: Spent the holidays alone, mostly in bed.
- C6: Fears dying alone and not being found; asks 'what's the point'.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her early 50s, a parent of adult children, living alone, on a tight budget (C2, C4). Homebound much of the time (C1, C5). Assumed: spends a lot of time on her phone as her main window to people.
- **Faith and AI stance.** Inferred: her own faith is not stated; her closest tie to church was the friend who rejected her, which could colour how she sees church people (C3). Assumed: may welcome an always-available conversational presence, but the app must never stand in for human contact or crisis help.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'You're not alone tonight' or 'Someone to talk to, any time' hooks speak directly to her isolation (C2, C5). Confidence: high.
- Gentle, slow creative with an older protagonist fits her better than energetic youth-focused ads (C1). Confidence: low.

**Ad: friction**

- Church-community imagery may remind her of the friend in church leadership who cut her off (C3). Confidence: medium.
- Ads with busy, active people highlight what her body can't do (C1). Confidence: low.

**Onboarding & chat: resonates**

- Struggle prompts for loneliness, illness and grief let her be seen quickly (C1, C2). Confidence: high.
- A morning verse widget can be a small daily touchpoint for someone who spends days in bed (C5). Confidence: medium.
- AI chat gives her someone to talk to at any hour (C2). Confidence: high.

**Onboarding & chat: friction**

- Safety-critical: when she writes 'what's the point', the chat must respond with care, surface crisis resources such as 988, and encourage contact with her children or clinicians. That response must be free and never behind the paywall (C2, C6). Confidence: high.
- Denomination and Bible-version steps are low-value friction for her; she may abandon onboarding if they come before any conversation (C3). Confidence: low.
- Answers implying she was wrong to rely on her ex would repeat her friend's judgement (C3, C4). Confidence: medium.

**Paywall & trial**

- She couldn't afford a pet sitter, so paid plans are out of reach; the free tier decides whether she stays (C4). Confidence: high.
- A 7-day trial carries a real risk of an unwanted charge she can't absorb; ethically it should not be pushed on her (C4). Confidence: medium.
- A soft paywall that interrupts a lonely conversation would feel like another door closing (C2, C6). Confidence: medium.

### Assumptions

- Her personal faith is not stated; included because loneliness and illness are core Bible Chat use cases (C2).
- Specific diagnoses and local support programs are generalised for privacy.
- The passive hopelessness in the post is treated as a safety flag for product design, not as a marketing opportunity.
- Assumed she uses a smartphone daily.

---

<a id="persona-020"></a>

## persona_020: The culturally Muslim agnostic deciding how to tell her family

**Segment:** Sceptical / doubting  
**Struggle themes:** Marriage & relationships, Family & parenting  
**Faith:** Deconstructing or left, Seeker or non-religious  
**Tags:** `sceptical`, `non_christian`, `religious_disaffiliation`, `family_secrecy`, `interfaith_relationship`, `non_target`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1wt3k4w/), posted 2026-09-29 (en-US). US: strong signal (lives in the US; most extended family abroad, country not recorded).

### Grounded facts

**Situation.** Raised Muslim, she has been deconstructing for years and now describes herself as culturally Muslim but agnostic. Only her mother knows; she is upset and tries to reconvert her. She still wears hijab around relatives and is in a relationship with a non-Muslim partner her family doesn't know about. Most extended family lives abroad. She is asking how to tell everyone without destroying those relationships.

**Emotional state.** Torn and tired of hiding; she wants honesty but doesn't want to lose her family.

**Primary struggles**

- Years of deconstruction from Islam, now 'culturally Muslim but agnostic'
- Her mother knows and is distressed, and keeps trying to bring her back
- Still wearing hijab around family to keep the peace
- A relationship with a non-Muslim partner that her family doesn't know about

**Cues from the post**

- C1: Raised Muslim; now 'culturally Muslim but agnostic' after years of deconstruction.
- C2: Only her mother knows; she is distressed and tries to reconvert her.
- C3: Still wears hijab around family.
- C4: In a relationship with a non-Muslim partner her family doesn't know about.
- C5: Torn between honesty and protecting family relationships; asks how to tell everyone.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her 20s or early 30s, living as an adult in the US with family ties abroad (C1, C4). Thoughtful and conflict-avoidant out of love, not fear alone (C5). Assumed: college-educated.
- **Faith and AI stance.** Inferred: agnostic, with Islam as cultural heritage; she has no Christian frame (C1). Under religious pressure from family already (C2). Assumed: comfortable with AI for advice, but a Christian Bible app is outside her world.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Practically none. At most, a universal hook like 'How do I tell my family something they won't want to hear?' could catch her attention before she sees it's a Bible app (C5). Confidence: low.

**Ad: friction**

- Explicitly Christian branding is irrelevant to her and may feel like more proselytising, on top of what her mother is doing (C1, C2). Confidence: high.
- Being targeted at all could feel invasive, given she's guarding a secret (C4). Confidence: low.

**Onboarding & chat: resonates**

- If she installed it, the AI chat might help her rehearse a hard conversation, but she'd want neutral advice, not Scripture (C5). Confidence: low.

**Onboarding & chat: friction**

- Denomination and Bible-version steps immediately signal 'not for you'; near-certain exit (C1). Confidence: high.
- Any Christian evangelistic nudge would replay the reconversion pressure she's under (C2). Confidence: high.

**Paywall & trial**

- Will not pay or start a trial; the product doesn't match her identity or needs (C1). Confidence: high.
- Useful to Bible Chat mainly as a negative-targeting example: ads reaching her are wasted spend and may create bad word-of-mouth (C1, C2). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- The country her extended family lives in is deliberately not recorded.
- Included as a non-target sceptic to test where the funnel should not spend; she is not an expected user.
- That her partner's faith is unknown beyond 'non-Muslim' (C4).

---

<a id="persona-021"></a>

## persona_021: The believer who hides being a Christian because of Christians online cheering for cruelty

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Church hurt, Politics & culture  
**Faith:** Committed believer  
**Tags:** `struggle`, `church_reputation`, `anger_at_christians`, `social_media`, `inclusive_believer`, `committed_believer`

**Source:** [r/Christianity post](https://www.reddit.com/r/Christianity/comments/1v0wo73/), posted 2026-07-19 (en-US). US: weak signal (refers to their country's immigration debates). Location not stated.

### Grounded facts

**Situation.** A Christian who is sick of seeing people with Bible verses in their profiles saying others deserve to die, for example for crossing a border without papers. They point to Jesus's mercy, the woman caught in adultery, and care for foreigners and the poor. They have trans, atheist and pagan friends, have lost friends who found out they believe in Jesus, and now hide their faith. They love their country and their religion but dislike where both are heading.

**Emotional state.** Angry, passionate and hurt; ranting but sincere.

**Primary struggles**

- Anger at Christians online saying people deserve to die for breaking laws
- Being lumped in with hateful Christians, and losing friends over their faith
- No longer telling people they are a Christian
- Distress about the direction of their country and their religion

**Cues from the post**

- C1: Angry at Christians online saying lawbreakers deserve to die.
- C2: Cites Jesus, the woman caught in adultery, and care for foreigners and the poor.
- C3: Has lost close friends who found out they believe in Jesus.
- C4: Doesn't tell people they're Christian, to avoid being seen as hateful.
- C5: Has trans, atheist and pagan friends and respects them.
- C6: Loves their country and religion but dislikes where both are heading.

### Inferred profile

- **Life stage and identity.** Inferred: a younger adult, heavily online, with a diverse friend group (C1, C5). Gender not stated.
- **Faith and AI stance.** Inferred: a sincere, inclusive believer embarrassed by public Christianity (C2, C4). Assumed: would use a private faith app rather than share faith publicly.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Faith that looks like Jesus: mercy first' fits C2. Confidence: medium.
- Privacy framing ('your faith, just between you and God') suits someone who hides it (C4). Confidence: medium.

**Ad: friction**

- Culture-war or nationalist creative is exactly what they're angry about (C1, C6). Confidence: high.

**Onboarding & chat: resonates**

- AI chat on how Jesus treated outsiders and enemies supports their reading (C2). Confidence: medium.
- Daily verses on mercy and justice suit their convictions (C2). Confidence: low.

**Onboarding & chat: friction**

- Politically slanted AI answers would make them close the app (C1, C6). Confidence: high.
- Share-to-social widgets clash with their wish to keep faith private (C4). Confidence: low.

**Paywall & trial**

- Might try the 7-day trial if the first chat feels non-judgemental (C2, C5). Confidence: low.
- Low urgency to pay; their struggle is frustration, not crisis (C1). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- Political specifics are summarised neutrally.
- Denomination not stated.

---

<a id="persona-022"></a>

## persona_022: The father whose wife left for another man and now wants to come home: file, or wait on the Lord?

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Mental health, Family & parenting, Illness & caregiving  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `infidelity`, `reconciliation_decision`, `single_parenting`, `spouse_mental_health`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1w61l9k/), posted 2026-09-03 (en-US). US: weak signal (American divorce filing process, church community). Location not stated.

### Grounded facts

**Situation.** A married father whose wife, who has major depression, serious childhood trauma and possible postpartum depression, moved in with another man and told him she no longer loved him. He filed for divorce on advice, for their child's sake. Then she called in tears: she's lost her job, is staying with friends from their church, and wants to reconcile, get psychiatric help and come home when healthier. He asks whether to settle the divorce on his terms and remarry later, or pause and wait on the Lord.

**Emotional state.** Hopeful and wary. 'Glory to God!' alongside 'by their fruits you shall know them'.

**Primary struggles**

- His wife left to live with another man and admitted multiple affairs
- He filed for divorce for his child's safety and stability
- She now wants to reconcile, get psychiatric help and eventually come home
- Torn between protecting himself legally and 'waiting on the Lord'

**Cues from the post**

- C1: His wife left to live with another man and admitted multiple affairs.
- C2: She has been diagnosed with major depression and carries serious childhood trauma.
- C3: He filed for divorce for his child's safety and stability.
- C4: She now wants to reconcile, get psychiatric help and come home.
- C5: Quotes 'by their fruits you shall know them' and forgiving 'seventy-seven times'.
- C6: Asks whether to pause the divorce and wait on the Lord, and for prayer.

### Inferred profile

- **Life stage and identity.** Inferred: a father of a young child, probably in his 30s, now parenting mostly alone (C3). Part of a church community (C4).
- **Faith and AI stance.** Inferred: a committed believer who reasons from Scripture (C5, C6). Assumed: would use an app to search verses and pray through a decision.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Should I give my marriage another chance?' fits C4 and C6. Confidence: high.
- 'Forgiveness versus trust: what the Bible says' meets C5. Confidence: medium.

**Ad: friction**

- 'God hates divorce, never file' messaging ignores his child's safety (C3). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat on forgiveness, repentance and 'fruits' helps him weigh words against actions (C5). Confidence: high.
- Struggle prompts for infidelity, divorce and parenting apply (C1, C3). Confidence: high.
- Prayers for his wife's healing fit his hope (C2, C4). Confidence: medium.

**Onboarding & chat: friction**

- The chat shouldn't advise on the legal process; it should suggest he keep his lawyer and a counsellor involved (C3). Confidence: medium.

**Paywall & trial**

- Engaged and decision-focused; likely to start the 7-day trial (C6). Confidence: medium.
- Legal costs make annual ($59.99) more likely than weekly ($4.99) if he pays (C3). Confidence: low.

### Assumptions

- Age range assumed; not stated.
- Details of his wife's history are summarised, not recorded.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.
- Denomination not stated.

---

<a id="persona-023"></a>

## persona_023: The husband fighting for a one-flesh marriage his wife has walked away from

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Mental health, Illness & caregiving  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `marriage_crisis`, `spouse_mental_health`, `reconciliation`, `pastor_involved`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1xz0lqj/), posted 2026-11-18 (en-US). US: strong signal (US psychiatry and prescription terms, family and church idiom). State not recorded.

### Grounded facts

**Situation.** A man in his mid-20s, married two years after dating since high school. After a rocky start, a pastor's intervention and her starting medication led to their happiest months. Then she stopped the medication suddenly, pulled away again, and now says she has to heal alone. Both families and the pastor are involved, and she has a new psychiatric appointment. He is praying for reconciliation and asks whether there is hope if she goes back on medication.

**Emotional state.** Devastated, earnest and searching. He owns his failures in detail, holds on to Scripture tightly, and is close to pleading.

**Primary struggles**

- His wife withdrawing and saying she no longer loves him, weeks after their best months together
- Her stopping her antidepressants abruptly around the time things changed
- Being blocked on social media and seeing her only at family events
- Regret over his own past mistakes: blunt comments about her eating, retreating to his office

**Cues from the post**

- C1: Opens by addressing 'brothers and sisters in Christ' and asks for prayer for reconciliation.
- C2: A pastor meeting led them to repent, forgive and drop divorce papers; the months after were their best.
- C3: His wife stopped a high dose of antidepressants abruptly around when she withdrew again.
- C4: Quotes Paul and 'one flesh', and says the options are reconciliation or remaining unmarried.
- C5: Owns specific mistakes: blunt comments about her eating, and hiding in his office gaming.
- C6: Worried for her spiritual health; when asked what God wants for them, she said 'I don't know'.
- C7: Did a lot of research on the medication question himself.

### Inferred profile

- **Life stage and identity.** Inferred: a man in his mid-20s, the household's main earner with side gigs, temporarily living with his parents (C5). Analytical and research-driven (C7). Sees himself as the spiritual head of household and feels he failed at it (C4, C5).
- **Faith and AI stance.** Inferred: a committed Protestant believer who leans on pastoral authority and Scripture for decisions (C2, C4). Researches online (C7). Assumed: would use AI chat as both prayer support and research tool. The selection tagged this post 'sceptical' because of his wife's spiritual withdrawal; his own faith is firm, so the persona is tagged faith_growth.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Praying for your marriage when your spouse has stopped?' fits the exact place he is in (C1, C6). Confidence: high.
- Ads offering Scripture on reconciliation and forgiveness speak to his core hope (C2, C4). Confidence: medium.

**Ad: friction**

- Ads about 'moving on' or 'letting go' directly contradict his conviction (C4). Confidence: high.
- Lighthearted couple content may sting while his wife has him blocked (C6). Confidence: low.

**Onboarding & chat: resonates**

- Selects marriage, separation and a spouse's mental health at the struggle step without hesitation (C3, C6). Confidence: high.
- Guided prayers for a spouse's healing and return will likely become a nightly habit (C1). Confidence: high.
- AI chat as a place to work through 'what does Paul say if she leaves?' and test his reading of the passages (C4). Confidence: medium.

**Onboarding & chat: friction**

- If the chat leans on 'pursue her harder', it may reinforce pressure she has said pushes her away; a reply that also stresses giving her space and getting counsel would serve him better (C4, C6). Confidence: medium.
- If he asks medication questions, the app must not give medical predictions; he wants an answer it shouldn't give (C3, C7). Confidence: medium.

**Paywall & trial**

- Starts the 7-day trial early; he is in crisis and willing to try anything that might help (C1, C2). Confidence: high.
- As the breadwinner with side income, $12.99 monthly is easy; he may pick annual ($59.99) as a sign of faith in the long road (C4, C5). Confidence: low.
- If reconciliation fails, the app's value to him may collapse, raising cancellation risk later (C6). Confidence: low.

### Assumptions

- Age given as a range from the length of the relationship; not stated.
- Denomination not stated; assumed Protestant from the pastor-led process (C2).
- Segment tag corrected from 'sceptical' to 'faith_growth' after reading the post (DECISIONS.md D10 allows this).
- Income assumed moderate; not stated.

---

<a id="persona-024"></a>

## persona_024: The lifelong Latter-day Saint who still believes but was quietly left outside the fold

**Segment:** Struggle-led  
**Struggle themes:** Loneliness & isolation, Illness & caregiving, Church hurt  
**Faith:** Committed believer, Tradition: Latter-day Saint  
**Tags:** `struggle`, `loneliness`, `church_exclusion`, `latter_day_saint`, `chronic_invisibility`, `committed_believer`

**Source:** [r/TrueOffMyChest post](https://www.reddit.com/r/TrueOffMyChest/comments/1qte3pi/), posted 2026-02-01 (en-US). US: strong signal (US church-university and ward culture, US policing and pandemic context). State not recorded.

### Grounded facts

**Situation.** A married man, born into the Church of Jesus Christ of Latter-day Saints with generations of church history in his family, who has always been the odd one out. He was mocked and once assaulted at a church university, ignored on his mission, and left off ward invitations for years. For many years an administrative calling made him feel he mattered, until he was released abruptly after an incident that wasn't his fault. After a serious hospital stay with no calls from anyone in his ward, he stopped attending, but he still believes completely and says so.

**Emotional state.** Resigned rather than bitter. Sad but settled, still fiercely loyal to the church, and certain the fault is his own incompatibility.

**Primary struggles**

- A lifetime of being tolerated but never included at school, college, on his mission, and in his ward
- Being removed from a long-held church role without explanation, then given callings that were forgotten
- No one from his congregation calling while he was seriously ill in hospital
- No longer having the strength to sit in a pew and be ignored

**Cues from the post**

- C1: Describes himself as 'mentally in, physically out': fully believing but no longer attending.
- C2: Has felt invisible in church settings his whole life, never invited and rarely included.
- C3: Was released from a long-held administrative calling without explanation and then forgotten.
- C4: No one from his ward called during months in hospital when doctors doubted he would leave.
- C5: Also felt pushed out of online communities he thought were friendly.
- C6: Insists the church is true and urges readers not to treat his story as a warning.
- C7: Calls himself a curious introvert, and says he wrote the post to soothe himself.

### Inferred profile

- **Life stage and identity.** Inferred: a man in his 50s or 60s, married, with decades of church service behind him (C3). Introverted and analytical; he has studied doctrinal questions in depth (C7). Recently through a serious illness (C4).
- **Faith and AI stance.** Inferred: a devout Latter-day Saint whose belief is intact but whose community ties are gone (C1, C6). Burned by online communities, so wary of new groups (C5). Assumed: open to private, non-social faith tools, since they can't exclude him.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Feel invisible at church?' or 'Faith when you don't fit in' names his life story (C1, C2). Confidence: medium.
- A private, judgement-free companion angle appeals because nothing there can forget him or leave him out (C2, C5). Confidence: low.

**Ad: friction**

- A mainstream Protestant app may not be built for his tradition; if it treats his church as outside Christianity, he'll leave (C6). Confidence: high.
- Community-heavy creative ('join thousands praying together') recalls every group that left him behind (C2, C5). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for loneliness and church hurt could help him say what he tells no one (C2, C4). Confidence: medium.
- Long, thoughtful AI chat suits a curious introvert who likes to think through doctrine (C7). Confidence: medium.

**Onboarding & chat: friction**

- Denomination step: if there's no option for his church, he feels excluded by the app too (C1, C6). Confidence: high.
- Bible-version step: he likely reads the King James Version alongside his tradition's other scriptures; an app that covers the Bible only will feel partial (C6). Confidence: medium.
- Any chat answer that questions his church's truth claims ends the relationship (C6). Confidence: high.

**Paywall & trial**

- Unlikely to pay for an app that doesn't acknowledge his tradition; at most a cautious free-tier user (C1, C6). Confidence: medium.
- If it respected his faith, the steady, private companionship could justify an annual plan for someone this isolated (C2, C4). Confidence: low.

### Assumptions

- Age range assumed from decades of church service; not stated.
- University, mission and local details are deliberately generalised for privacy.
- That Bible Chat's denomination list may not include his church is an assumption about the product, not the post.
- Health status after his hospital stay is unknown.

---

<a id="persona-025"></a>

## persona_025: The grieving adult child who prayed for healing, then for a quick end, and feels God is picking on them

**Segment:** Faith growth  
**Struggle themes:** Grief & end of life, Mental health, Illness & caregiving, Doubt & big questions  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `grief`, `unanswered_prayer`, `mental_health_history`, `anger_at_god`, `committed_believer`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1umwzfn/), posted 2026-07-04 (en-US). US: weak signal (American idiom, 'momma'). Location not stated.

### Grounded facts

**Situation.** An adult whose mother died a few weeks after a cancer diagnosis, following a hospital stay after her first round of chemotherapy. They begged God to heal her; when that didn't happen, they prayed she wouldn't suffer long, and she died within half an hour. They have peace that she is with God, but are angry and ask why He would do this to a family that has been through so much. They had been coming out of a years-long mental-health crisis and now feel broken again.

**Emotional state.** Heartbroken and angry, yet at peace that their mother isn't suffering.

**Primary struggles**

- Their mother's death days ago, weeks after a cancer diagnosis
- Prayers for healing that weren't answered
- Anger at God and feeling singled out for suffering
- A recent mental-health crisis they were just recovering from

**Cues from the post**

- C1: Their mother died days ago, weeks after a cancer diagnosis.
- C2: They prayed for healing, then for her not to suffer; she died within 30 minutes.
- C3: They have peace that God has her, but are heartbroken and angry.
- C4: Asks why God would do this; feels He is picking on them.
- C5: Had an intense mental-health crisis over recent years and was just recovering.
- C6: Asks for advice and prayers for the family.

### Inferred profile

- **Life stage and identity.** Inferred: an adult, likely 20s to 40s, close to their mother (C1, C3). Gender not stated. Vulnerable after a prior crisis (C5).
- **Faith and AI stance.** Inferred: a committed believer who prays specifically and expects answers (C2). Assumed: would turn to a faith app at night in early grief.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'When God didn't answer the way you prayed' meets C2 and C4. Confidence: high.
- Lament-focused creative ('It's okay to be angry with God') fits C3 and C4. Confidence: medium.

**Ad: friction**

- 'Everything happens for a reason' copy would feed their sense of being targeted (C4). Confidence: high.

**Onboarding & chat: resonates**

- Grief and anger struggle prompts let them name both (C3, C4). Confidence: high.
- Psalms of lament and Job in a daily plan validate anger within faith (C4). Confidence: medium.
- Prayers for a grieving family meet C6. Confidence: medium.

**Onboarding & chat: friction**

- Given their recent mental-health crisis, the chat should gently check in, encourage their care team and grief support, and keep crisis lines like 988 free (C5). Confidence: high.

**Paywall & trial**

- Too raw to weigh a subscription now; free tier first (C1). Confidence: medium.
- A paywall in front of grief prayers would feel cold (C6). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.
- No self-harm stated.

---

<a id="persona-026"></a>

## persona_026: The decades-long caregiver preparing a devout mother for hospice without saying 'hospice'

**Segment:** Struggle-led  
**Struggle themes:** Grief & end of life, Family & parenting, Illness & caregiving  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `caregiving`, `end_of_life`, `family_religion`, `protective_silence`, `faith_adjacent`

**Source:** [r/CaregiverSupport post](https://www.reddit.com/r/CaregiverSupport/comments/1ppc26o/), posted 2025-12-17 (en-US). US: weak signal (US hospice and DNR context). Location not stated.

### Grounded facts

**Situation.** An adult child who has cared for their mother for about 30 years, since their father died. Their brother also died, after a long illness the family kept from her. Their mother, now very elderly with epilepsy and heart failure, is a Christian Scientist who says God will help her and she doesn't need details. She is DNR and wants to stay in her room with her stuffed animals, looking at the forest and watching an old TV comedy. Hospice comes tomorrow, and the poster asks how to prepare her gently.

**Emotional state.** Tender, protective and anxious about the conversation.

**Primary struggles**

- Their very elderly mother is in heart failure
- Hospice is arriving tomorrow
- Their mother, a Christian Scientist, prefers not to hear medical details
- How to prepare her without saying 'hospice' or 'heart failure'

**Cues from the post**

- C1: Has been their mother's caregiver for about 30 years.
- C2: Their mother is now in heart failure; hospice arrives tomorrow.
- C3: Their mother is a Christian Scientist who leaves medical details to them and trusts God.
- C4: She is DNR and wants to stay home in her room.
- C5: The family has long shielded her from hard news, including a brother's death.
- C6: Asks how to prepare her without saying 'hospice' or 'heart failure'.

### Inferred profile

- **Life stage and identity.** Inferred: an adult in their 50s or 60s who has spent most of adulthood as a caregiver (C1). Gender not stated.
- **Faith and AI stance.** Inferred: shaped by their mother's faith but not clearly a believer themselves (C3). Assumed: would value gentle, practical help more than doctrine.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Comfort for the caregiver' creative fits C1 and C2. Confidence: medium.

**Ad: friction**

- Healing-miracle messaging clashes with an accepted DNR and hospice plan (C4). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat could suggest gentle, faith-friendly language for the hospice conversation that respects their mother's beliefs (C3, C6). Confidence: medium.
- Short psalms or prayers to read aloud to their mother at the bedside (C3, C4). Confidence: low.

**Onboarding & chat: friction**

- A long onboarding the night before hospice arrives is too much (C2). Confidence: high.
- The chat should point them to the hospice social worker or chaplain, who handle exactly this (C2, C6). Confidence: medium.

**Paywall & trial**

- Unlikely to subscribe during end-of-life care (C2). Confidence: high.

### Assumptions

- Age range assumed from 30 years of caregiving.
- Gender not stated; kept neutral.
- Their mother's exact age is not recorded.
- Their own faith is not stated.

---

<a id="persona-027"></a>

## persona_027: The pastor's daughter, newly single, trying not to count everyone else's engagements

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Mental health, Family & parenting  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `singleness`, `comparison`, `young_adult`, `church_family`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1xmakeu/), posted 2026-11-02 (en-US). US South (stated: 'a young woman from the south'). State not recorded.

### Grounded facts

**Situation.** A college student in her early 20s from a family that runs a church. A few months ago she ended a two-year, mostly long-distance relationship, after talk of marriage and ring shopping, because she was carrying all the spiritual weight. She has worked through it with a Christian counsellor and feels ready to date, but has no prospects and dislikes going out. With friends getting engaged and family who married young, she asks how not to let waiting consume her.

**Emotional state.** Happy for her friends but quietly wistful; self-aware, upbeat and a little embarrassed about the 'green-eyed monster'.

**Primary struggles**

- Envy and a sense of falling behind as close friends get engaged
- Grief over a first relationship she ended because they weren't spiritually aligned
- Introversion that makes meeting new people hard
- Family and regional expectations of marrying young

**Cues from the post**

- C1: Her family runs a church; she grew up there and believes Christians aren't meant to do life alone.
- C2: Ended her first relationship after feeling she carried all the spiritual weight.
- C3: Has seen a Christian family counsellor on and off and values those communication skills.
- C4: Friends are getting engaged and she feels left behind.
- C5: Is introverted and recharges alone; finds meeting new people hard.
- C6: Prays consistently for wisdom about dating.
- C7: Asks how to keep the waiting from consuming her thoughts.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her early 20s at college, from a church-leadership family in the US South (C1, C4). Emotionally literate thanks to counselling (C3). Introverted and reflective (C5).
- **Faith and AI stance.** Inferred: a committed believer with established prayer habits and a deep sense of church community (C1, C6). Assumed: a heavy phone user who is comfortable with apps, and would see AI chat as a private diary-plus-mentor.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Waiting well' or 'Trusting God's timing while everyone else gets engaged' ads match her post almost word for word (C4, C7). Confidence: high.
- Calm, journal-style creative suits her introverted, reflective style (C5). Confidence: medium.

**Ad: friction**

- Ads featuring happy couples may sting at the wrong moment (C4). Confidence: low.
- Anything that presents the AI as replacing church community clashes with her belief that Christians need people (C1). Confidence: medium.

**Onboarding & chat: resonates**

- Breezes through denomination and Bible version; these steps feel natural to someone raised in church leadership (C1). Confidence: high.
- Selects singleness, comparison and relationships at the struggle step (C2, C4). Confidence: high.
- A devotional plan on contentment or singleness gives her a daily anchor (C6, C7). Confidence: medium.
- AI chat to process envy privately, so she doesn't have to admit it to the friends she's celebrating (C4). Confidence: medium.

**Onboarding & chat: friction**

- If chat advice sounds generic ('just trust God') rather than practical, she'll find it thin; she is used to a counsellor's specific skills (C3). Confidence: medium.
- Prompts pushing her to share or join community features may feel pressuring to an introvert (C5). Confidence: low.

**Paywall & trial**

- Likely to start the 7-day trial out of curiosity during a lonely week (C4, C5). Confidence: medium.
- As a student, $59.99/year is hard to justify; she may ask a parent or stay on the free tier (C1). Confidence: low.
- If the free tier includes the daily verse and some chat, she may simply stay there (C6). Confidence: medium.

### Assumptions

- Student budget assumed; income not stated.
- Denomination not stated; assumed evangelical Protestant from her church-family language (C1).
- Age given as a range only.
- That she would use the app daily rather than occasionally.

---

<a id="persona-028"></a>

## persona_028: The former Pentecostal, decades out, who still hears 'depart from me, I never knew you'

**Segment:** Sceptical / doubting  
**Struggle themes:** Marriage & relationships, Doubt & big questions  
**Faith:** Wavering or doubting, Deconstructing or left, Tradition: Charismatic / Pentecostal  
**Tags:** `sceptical`, `former_pentecostal`, `rapture_fear`, `lingering_doubt`, `long_marriage`, `deconstructed`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1vo1e6r/), posted 2026-08-14 (en-US). US South (region stated in the post; recorded as region only).

### Grounded facts

**Situation.** A man who moved to the Deep South as a teenager, never having practised religion, and fell for a girl from a Pentecostal family. Her parents required him to attend church, where rapture teaching terrified him; he was 'saved' within a week, later played in the worship band and evangelised strangers. In his 20s he and his girlfriend both left; they've been married nearly 27 years, but she won't talk about it. Long deconstructed, he still wonders if he's wrong and fears hearing 'depart from me'.

**Emotional state.** Reflective, wry and quietly anxious.

**Primary struggles**

- Joining a Pentecostal church as a teen out of rapture fear
- A lingering voice asking 'what if it's all true?'
- A wife, also a former member, who won't discuss the church at all
- Disgust at his former zeal

**Cues from the post**

- C1: Moved to the Deep South as a teen with no religious background.
- C2: Joined a Pentecostal church through his girlfriend's family, driven by rapture fear.
- C3: Played in the worship band and evangelised in public.
- C4: Left the church in his 20s; married to the same woman for nearly 27 years.
- C5: His wife won't discuss the church or their experience at all.
- C6: A 'tiny voice' still asks whether it might be true, and fears 'depart from me'.

### Inferred profile

- **Life stage and identity.** Inferred: a man in his late 40s or 50s, long married, living in or from the US South (C1, C4). Introspective (C6).
- **Faith and AI stance.** Inferred: deconstructed, with residual fear rather than belief (C6). Assumed: wary of anything that sounds like revival culture.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Very little. A gentle 'Questions about hell and fear?' angle might draw curiosity (C6). Confidence: low.

**Ad: friction**

- Rapture, judgement or 'are you saved?' hooks re-trigger his teenage terror (C2, C6). Confidence: high.
- Worship-band or revival imagery reminds him of what he's 'grossed out' by (C3). Confidence: medium.

**Onboarding & chat: resonates**

- If he engaged, it would be to ask the AI about Matthew 7:23 in context (C6). Confidence: low.

**Onboarding & chat: friction**

- The denomination step asks him to rejoin a box he left decades ago (C4). Confidence: high.
- Fear-based answers would confirm his reasons for leaving (C2). Confidence: high.

**Paywall & trial**

- Will not pay (C4). Confidence: high.

### Assumptions

- Age range derived from a marriage of nearly 27 years after leaving in his 20s.
- Gender inferred from his girlfriend, now wife; not stated outright.
- Region recorded only as the 'Deep South'.
- Included as a mostly non-target sceptic.

---

<a id="persona-029"></a>

## persona_029: The newly appointed church leader wondering if nights out with unbelieving friends hurt their witness

**Segment:** Struggle-led  
**Struggle themes:** Loneliness & isolation  
**Faith:** Committed believer  
**Tags:** `struggle`, `church_leadership`, `witness_and_reputation`, `friendship_with_unbelievers`, `alcohol_boundaries`, `committed_believer`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1xzes84/), posted 2026-11-18 (en-US). US: weak signal (American church leadership culture). Location not stated.

### Grounded facts

**Situation.** A married believer who, with their spouse, was recently appointed to a higher level of leadership in their church. They have been close for about ten years with a couple who are not in church and mostly not open to faith; the poster and spouse are their only Christian friends. Outings with them involve drinking; the poster has never been drunk, has a glass of wine or a beer and usually drives. They cite Jesus eating with sinners and ask where the balance lies.

**Emotional state.** Thoughtful and self-questioning, a little sheepish.

**Primary struggles**

- Balancing friendship with long-time unbelieving friends against a new church leadership role
- Nights out where friends may get drunk
- Fear of being seen as hypocritical either way
- How much influence the friends have on them versus the other way round

**Cues from the post**

- C1: Newly appointed to a higher level of church leadership with their spouse.
- C2: Close for a decade with friends who are mostly opposed to faith.
- C3: They are the only Christ followers in those friends' lives.
- C4: Outings involve drinking; the poster drinks lightly and usually drives.
- C5: Cites Matthew 11:18–19 about Jesus being called a drunkard.
- C6: Asks how to balance being a light with protecting their witness.

### Inferred profile

- **Life stage and identity.** Inferred: a married adult in their 30s to 50s, established in church and social life (C1, C2). Gender not stated.
- **Faith and AI stance.** Inferred: a mature, Bible-quoting believer (C5). Assumed: would use AI chat as a sounding board before asking their pastor.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Being salt and light without losing your way' fits C6. Confidence: medium.
- Leadership-focused content appeals to someone newly appointed (C1). Confidence: low.

**Ad: friction**

- 'Separate from the world' messaging would dismiss their decade-long friendship (C2, C3). Confidence: low.

**Onboarding & chat: resonates**

- AI chat on Matthew 11, 1 Corinthians 9 and Romans 14 matches their question (C5, C6). Confidence: high.
- A plan on evangelism through friendship fits C3. Confidence: medium.

**Onboarding & chat: friction**

- Struggle prompts focused on crisis won't match their mild dilemma (C6). Confidence: medium.

**Paywall & trial**

- Established; could pay annually ($59.99) for study tools that support their role (C1). Confidence: low.
- Might stay on the free tier if one chat answers the question (C6). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- Denomination not stated.
- Their leadership title is not recorded.

---

<a id="persona-030"></a>

## persona_030: The young mom with religious OCD who skipped a lakeside baptism and can't forgive herself

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Mental health, Family & parenting  
**Faith:** New or returning  
**Tags:** `faith_growth`, `religious_ocd`, `single_parent`, `relationship_conflict`, `baptism`, `new_commitment`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1v0s1yr/), posted 2026-07-19 (en-US). US: weak signal (American fast-food and idiom). Location not stated.

### Grounded facts

**Situation.** A mother of a toddler in her mid-20s, still legally married but separated for over two years, now with a believing boyfriend. Both had hard childhoods and are learning as they go. He threatens to leave, then stays; small lies wear her down. She prays but doesn't know how to 'do it right', and religious OCD makes her question her own heart. When a congregation was baptising people at the lake, she held back, fearing she'd waste a baptism, and now can't forgive herself.

**Emotional state.** Ashamed, overwhelmed and pleading for gentleness; wants to stop being lukewarm but feels unworthy.

**Primary struggles**

- OCD including religious intrusive thoughts that question whether her faith is genuine
- Phone and nicotine dependence
- Constant fights with a boyfriend who has a complex mental illness and lies about small things
- Guilt after not joining strangers being baptised at a lake because she didn't feel 'ready enough'

**Cues from the post**

- C1: Has OCD with religious themes: 'what if I only think I want a relationship with God?'
- C2: Says she prays but has no idea how to do it the right way.
- C3: Is addicted to her phone and to nicotine.
- C4: Fights constantly with her boyfriend, who has complex mental illness and lies about small things.
- C5: Didn't join a spontaneous lake baptism for fear of not being fully ready, and still feels guilty.
- C6: Keeps asking God for signs and fears she is misreading them.
- C7: Asks readers not to judge her and says she needs someone to talk to.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her mid-20s, a parent of a toddler, separated, with few strong believers around her (C4, C7). Lives in a household with financial and emotional strain. Assumed: on a limited budget.
- **Faith and AI stance.** Inferred: a returning believer who wants to commit but is tangled in scrupulosity (C1, C5). Spends a lot of time on her phone (C3). Assumed: an AI chat feels safer than people because it can't judge her.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Not sure how to pray?' or 'Learn to pray, one simple step at a time' answers her stated confusion (C2). Confidence: high.
- A no-judgement hook ('Talk to someone who won't judge you') matches her plea (C7). Confidence: medium.

**Ad: friction**

- Ads emphasising perfection, purity or holiness fuel her OCD fears (C1, C5). Confidence: medium.
- Messages about cutting phone time may feel ironic but could also appeal; ambivalent (C3). Confidence: low.

**Onboarding & chat: resonates**

- A guided prayer feature that teaches simple ways to pray directly addresses C2. Confidence: high.
- Struggle prompts for anxiety, relationships, addiction and doubt all apply (C1, C3, C4). Confidence: high.
- AI chat on baptism ('do I need to be perfect first?') answers a question she can't stop replaying (C5). Confidence: high.

**Onboarding & chat: friction**

- Reassurance loops: the chat could become a compulsion if she repeatedly asks 'am I really saved?'; answers should gently note this and suggest professional help (C1, C6). Confidence: medium.
- Streaks and missed-day reminders risk feeding scrupulosity (C1). Confidence: medium.
- Treating random coincidences as definite signs from God could feed her sign-seeking (C6). Confidence: low.

**Paywall & trial**

- Highly motivated; likely to start the 7-day trial after a first chat that felt kind (C7). Confidence: medium.
- As a single mom of a toddler, price matters; $4.99 weekly feels small per charge but adds up, and she may not notice until later (C3). Confidence: low.
- Could see paying as a sign of commitment to change, then feel guilt if she lapses (C1, C5). Confidence: low.

### Assumptions

- Age given as a range only.
- Denomination not stated.
- Budget assumed limited as a separated parent; not stated.
- Assumed she is not in crisis; distress is high but there is no indication of self-harm.

---

<a id="persona-031"></a>

## persona_031: The new graduate who must choose between their parents' church rules and having any life at all

**Segment:** Struggle-led  
**Struggle themes:** Loneliness & isolation, Family & parenting, Abuse & safety  
**Faith:** Not stated  
**Tags:** `struggle`, `controlling_parents`, `leaving_home`, `loneliness`, `forced_religion`, `young_adult`

**Source:** [r/lonely post](https://www.reddit.com/r/lonely/comments/1t388hf/), posted 2026-05-04 (en-US). US: weak signal (college graduation and rent at home). Location not stated.

### Grounded facts

**Situation.** A young adult about to graduate from college who still lives with their parents, who nearly kicked them out last year. At home they must attend church several times a week, can only see approved friends, and can't dress how they want. Once working they'll be charged rent, so moving out makes sense, but their parents have said they'll cut contact if the poster stops going to church or dyes their hair. With few close friends, the poster fears being completely alone.

**Emotional state.** Scared and torn: loves their family but can't live their way.

**Primary struggles**

- Parents who control friends, clothes and church attendance
- Being charged rent once working, while still under their rules
- Knowing their parents will cut contact if they move out and stop going to church
- Having no close friends and not knowing how to make them

**Cues from the post**

- C1: Graduating college in days and still living with parents.
- C2: Must attend church multiple times a week and can only see approved friends.
- C3: Will be charged rent once working.
- C4: Parents have said they'll cut contact if the poster leaves church or changes appearance.
- C5: Has few close friends and doesn't know how to make them.
- C6: Loves their family and doesn't want to lose them.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult in their early 20s, about to start a first job (C1, C3). Gender not stated. Socially isolated by rules (C5).
- **Faith and AI stance.** Inferred: church attendance is enforced, and their own belief is unclear (C2, C4). Assumed: wary of anything that resembles their parents' religion.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Little; 'Your faith, your choice' framing might intrigue them (C4). Confidence: low.

**Ad: friction**

- 'Honour your parents' or 'stay faithful to church' creative is the pressure they're escaping (C2, C4). Confidence: high.

**Onboarding & chat: resonates**

- Loneliness and family-conflict prompts would fit if they got that far (C5, C6). Confidence: low.

**Onboarding & chat: friction**

- The denomination step feels like their parents' checklist (C2). Confidence: medium.
- They need practical help with moving out and making friends more than Scripture (C3, C5). Confidence: medium.

**Paywall & trial**

- About to face rent; will not pay (C3). Confidence: high.

### Assumptions

- Age range assumed from college graduation.
- Gender not stated; kept neutral.
- Their personal beliefs are not stated.
- Location not stated.

---

<a id="persona-032"></a>

## persona_032: The baptised young believer who has never once felt God's presence in a room full of people who do

**Segment:** Faith growth  
**Struggle themes:** Doubt & big questions  
**Faith:** Committed believer, Wavering or doubting, Tradition: Charismatic / Pentecostal  
**Tags:** `faith_growth`, `spiritual_dryness`, `charismatic_church`, `assurance`, `young_adult`, `committed_believer`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1x9k87e/), posted 2026-10-19 (en-US). US: weak signal (refers to a conference with guests 'from all over the US'). Location not stated.

### Grounded facts

**Situation.** A young adult raised Christian who was baptised, tries hard to avoid sin and has read the whole New Testament. Their church emphasises speaking in tongues and dramatic encounters. At a conference they went forward to receive the Holy Spirit, but felt nothing. During worship nights they feel like the only one not experiencing anything. They ask how to really grasp God's presence, and whether it's over for them.

**Emotional state.** Discouraged and embarrassed, but still believing.

**Primary struggles**

- Never having felt God's presence, heard His voice or had a spiritual experience
- Getting distracted in worship while others are visibly moved
- An altar call for the Holy Spirit that 'didn't happen' despite a pastor's guarantee
- Fear that it might be 'over' for them

**Cues from the post**

- C1: Raised Christian and baptised; believes in God, Jesus and the Holy Spirit.
- C2: Has never felt God's presence, heard His voice or dreamed of Him.
- C3: Their church emphasises tongues; an altar call didn't produce the promised experience.
- C4: Gets distracted during worship and feels alone in not 'feeling it'.
- C5: Has read the whole New Testament and prays.
- C6: Asks 'Is it over for me?'

### Inferred profile

- **Life stage and identity.** Inferred: a young adult around 18 to 20, raised in a charismatic church community (C1, C3). Gender not stated.
- **Faith and AI stance.** Inferred: a sincere believer anxious about assurance (C1, C6). Assumed: would welcome a calm, private voice outside the church's intensity.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Don't feel God? You're not alone' meets C2 and C4. Confidence: high.
- 'Faith isn't a feeling' content speaks to C6. Confidence: medium.

**Ad: friction**

- 'Experience God's presence today!' hype raises the same bar they keep failing (C3). Confidence: medium.

**Onboarding & chat: resonates**

- A plan on assurance of salvation and spiritual dryness fits C6. Confidence: high.
- AI chat explaining that many believers never have dramatic experiences reassures them (C2, C3). Confidence: high.
- Daily verses build a quiet habit that doesn't depend on feelings (C4, C5). Confidence: medium.

**Onboarding & chat: friction**

- If the chat says they must speak in tongues, it deepens the fear (C3). Confidence: medium.

**Paywall & trial**

- A young adult's budget; free tier or trial (C1). Confidence: medium.
- Might convert to annual ($59.99) if parents pay or if the app becomes a daily anchor (C5). Confidence: low.

### Assumptions

- Age given as a range only.
- Gender not stated; kept neutral.
- The church's ethnic or language background in the post is not recorded.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.

---

<a id="persona-033"></a>

## persona_033: The non-believing spouse who has to pretend to be Christian for the in-laws

**Segment:** Sceptical / doubting  
**Struggle themes:** Marriage & relationships, Church hurt  
**Faith:** Seeker or non-religious  
**Tags:** `sceptical`, `in_law_conflict`, `pretending_faith`, `boundaries`, `newlywed`, `non_target`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1pygdca/), posted 2025-12-29 (en-US). US: weak signal (American wedding and family culture). Location not stated.

### Grounded facts

**Situation.** A newly married person, together with their husband for ten years, neither of them Christian. Their husband insists they pretend to be Christian around his parents, fearing they'd reject him otherwise. Wedding planning brought pressure for a Christ-first ceremony and lectures on the husband leading the family; the poster nearly called off the wedding. When the poster's mother died, the in-laws only told them to pray. They're rebuilding trust with their husband, but fear things will get harder with kids.

**Emotional state.** Frustrated, resentful and protective of their spouse.

**Primary struggles**

- Pretending to be Christian around their spouse's very religious parents
- In-laws who pushed religion into the wedding and a male-headship view of marriage
- In-laws who offered only 'pray' when the poster's mother died
- Fear that the lie will fracture their marriage, especially once children arrive

**Cues from the post**

- C1: Together ten years, newly married, no kids; neither partner is Christian.
- C2: Their husband insists they pretend to be Christian around his parents.
- C3: In-laws pushed religion into the wedding and a view that the husband leads.
- C4: When the poster's mother died, the in-laws only reminded them to pray.
- C5: Nearly called off the wedding; now working on boundaries together.
- C6: Fears the situation will get harder once they have children.

### Inferred profile

- **Life stage and identity.** Inferred: a newlywed adult in their late 20s or 30s, grieving a parent (C1, C4). Gender not stated.
- **Faith and AI stance.** Inferred: not Christian, and resentful of performative faith (C1, C2). Assumed: no interest in faith apps.

### Bible Chat funnel hypotheses

**Ad: resonates**

- None meaningful (C1). Confidence: high.

**Ad: friction**

- 'Christ-centred marriage' or 'husband as spiritual leader' creative is what they are fighting (C3). Confidence: high.

**Onboarding & chat: resonates**

- None; a non-target user (C1). Confidence: medium.

**Onboarding & chat: friction**

- Every faith step in onboarding is irrelevant to them (C1). Confidence: high.

**Paywall & trial**

- Will not pay or try it (C1). Confidence: high.
- Their in-laws are the likelier Bible Chat users, and the poster's experience shows that 'just pray' without empathy can push people away (C4). Confidence: low.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- Included as a non-target sceptic.
- Location not stated.

---

<a id="persona-034"></a>

## persona_034: The stay-at-home mom who keeps the peace by keeping quiet

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Loneliness & isolation, Family & parenting  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `marriage`, `emotional_neglect`, `isolation`, `stay_at_home_parent`, `faith_adjacent`

**Source:** [r/Marriage post](https://www.reddit.com/r/Marriage/comments/1sblhdp/), posted 2026-04-03 (en-US). US: strong signal (US holidays and family idiom). State not recorded.

### Grounded facts

**Situation.** A stay-at-home mother with a side income, married about six years to a man working full time while studying. Nothing is 'terrible', but she has learned to suppress her needs to avoid his outbursts and cold shoulders. He dismissed therapy after two sessions. She has asked him to change his schedule so they can go to church; he says he can't. She is home alone daily and thinks about how she'd feel if her daughter were treated this way. She says all she can do is pray for him.

**Emotional state.** Lonely, sad and second-guessing her own sensitivity, gentle in tone, asking to be treated gently.

**Primary struggles**

- A husband who bottles up emotion, then blows up when she raises an issue
- Small controlling decisions (holidays, their daughter's snacks) enforced with silence
- 'Joking' contempt that family members have noticed
- Isolation at home with one car and no church community because he works Sundays

**Cues from the post**

- C1: Her husband holds emotions in, then blows up and attacks when she raises something.
- C2: He shuts down over small disagreements, such as holiday traditions or their daughter's treats.
- C3: Says they are Christians, but they have no church family because he works Sundays.
- C4: Is home alone all day with one car and feels extremely lonely.
- C5: Has prayed for him for six years.
- C6: Pictured her daughter in a marriage like this and felt heartbroken.
- C7: He rejected individual therapy after two sessions.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her late 20s to 30s, mother of a young daughter, home-based with a side gig (C4). Has anxious attachment by her own description; conflict-avoidant (C1). Assumed: phone is her main social connection during the day.
- **Faith and AI stance.** Inferred: identifies as Christian and values church, but is cut off from it by circumstance (C3, C5). Assumed: welcomes faith content she can do at home, and would use AI chat as a sounding board in place of a church friend.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Can't make it to church? Bring it home' speaks to the specific barrier she named (C3, C4). Confidence: high.
- 'Lonely in your marriage?' with a gentle tone could stop her scroll (C4, C6). Confidence: medium.

**Ad: friction**

- Ads using 'respect your husband' framing may reinforce the dynamic she is starting to question (C2). Confidence: medium.
- Busy community or group-study creative highlights what she lacks (C3). Confidence: low.

**Onboarding & chat: resonates**

- Struggle prompts for loneliness, marriage and anger in the home all apply (C1, C4). Confidence: high.
- Daily plans and audio content act as a stand-in for the church she can't attend (C3). Confidence: medium.
- AI chat helps her test whether she's 'too sensitive' or whether this is unhealthy (C1, C6). Confidence: high.
- Prayer features formalise the praying she already does for him (C5). Confidence: medium.

**Onboarding & chat: friction**

- If chat frames her role mainly as submission, it may entrench the silence; she needs a reply that also affirms her needs and suggests support (C1, C2). Confidence: medium.
- Notifications her husband might see could create friction if he dislikes the app (C2). Confidence: low.

**Paywall & trial**

- Has a small side income she controls, making a 7-day trial and even a monthly plan possible (C4). Confidence: medium.
- Might hesitate over a subscription her husband could question, given his control over smaller household choices (C2). Confidence: medium.
- If the app becomes her 'church at home', she'd value the $59.99 annual plan (C3). Confidence: low.

### Assumptions

- Age range assumed from life stage; not stated.
- Denomination not stated.
- That she controls her side-gig income is assumed.
- No indication of physical abuse; the post describes emotional dynamics.

---

<a id="persona-035"></a>

## persona_035: The EMT student lighting candles at Mass for the life they planned with the one who left

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Loneliness & isolation  
**Faith:** New or returning, Tradition: Catholic  
**Tags:** `faith_growth`, `heartbreak`, `catholic`, `returning_to_faith`, `young_adult`, `loneliness`

**Source:** [r/PrayerRequests post](https://www.reddit.com/r/PrayerRequests/comments/1qspuqy/), posted 2026-02-01 (en-US). US: weak signal (EMT school, Thanksgiving, prom). Location not stated.

### Grounded facts

**Situation.** A young adult around 20 in EMT school whose long-distance partner, a close friend first, ended the relationship. After a mental breakdown and some outbursts, she cut them off completely. They turned to God so as not to feel alone; at church they light candles for an unborn older sibling and for the children they imagined having with her. They pray for a miracle reunion, feel ignored, and can't picture a future without her. They describe themself as a far-from-perfect Catholic and ask for prayer.

**Emotional state.** Heartbroken, lonely and devoted, holding on to a ring they couldn't give.

**Primary struggles**

- Being cut off by the person they planned to marry after a long-distance breakup
- A breakdown and outbursts they blame themself for
- Feeling ignored by God despite praying for a miracle
- Losing sight of their dreams of family and helping others

**Cues from the post**

- C1: Their long-distance partner ended the relationship and has now cut contact.
- C2: Had a mental breakdown and outbursts they take responsibility for.
- C3: Turned to God to feel less alone; lights candles at church.
- C4: Prays for a miracle reunion and feels ignored by God.
- C5: Is in EMT school, wanting to help people and have a family.
- C6: Calls themself a far-from-perfect Catholic and asks for prayers.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult around 20 in vocational training (C5). Gender not stated. Romantic and devoted (C1, C4).
- **Faith and AI stance.** Inferred: a Catholic newly leaning into faith through grief (C3, C6). Assumed: would use an app daily for prayer while lonely.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Heartbroken? You don't have to pray alone' meets C3 and C4. Confidence: high.
- Catholic-friendly visuals (candles, saints) feel familiar (C3, C6). Confidence: medium.

**Ad: friction**

- 'Pray and God will bring them back' promises would set them up for more hurt (C4). Confidence: medium.

**Onboarding & chat: resonates**

- Selecting Catholic at the denomination step and getting Catholic-aware prayers (C6). Confidence: high.
- Heartbreak and loneliness struggle prompts fit (C1, C4). Confidence: high.
- AI chat about unanswered prayer and surrender fits C4. Confidence: medium.

**Onboarding & chat: friction**

- After a recent breakdown, the chat should encourage counselling and campus support, not only prayer (C2). Confidence: medium.

**Paywall & trial**

- Likely to start the 7-day trial in a lonely moment (C3). Confidence: medium.
- A student budget makes conversion uncertain; annual ($59.99) over weekly ($4.99) if they pay (C5). Confidence: low.

### Assumptions

- Age given as a range only.
- Gender not stated; kept neutral.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.
- No self-harm stated; 'crash outs' read as emotional outbursts.

---

<a id="persona-036"></a>

## persona_036: The grieving child who begged for a sign from Dad and heard only silence

**Segment:** Struggle-led  
**Struggle themes:** Grief & end of life, Loneliness & isolation, Abuse & safety, Doubt & big questions  
**Faith:** Deconstructing or left  
**Tags:** `struggle`, `grief`, `faith_loss`, `loneliness`, `unanswered_prayer`, `safety_sensitive`

**Source:** [r/GriefSupport post](https://www.reddit.com/r/GriefSupport/comments/1rkh4p3/), posted 2026-03-04 (en-US). US: strong signal per the selection classifier; the post itself contains no location detail. State not recorded.

### Grounded facts

**Situation.** An adult in their 40s writing directly to their late father. After four decades of believing God heard their prayers, they asked for a sign in deep despair and felt nothing came. They wish people hadn't told stories of signs and ghosts, so they would have been ready. They cry daily, call their parents their pillars, and say they're not strong enough to live alone. They still hope he is out there and ask him for a sign.

**Emotional state.** Shattered and lonely, with flickers of hope. Says there seems to be 'no point' to life, while still hoping for a sign.

**Primary struggles**

- The death of their father about a year ago, and the family dog months later
- Losing their belief in God and heaven after asking for a sign and receiving nothing
- Crying every day; feeling unable to live without their parents' support
- Feeling the rest of the world has never been kind to them

**Cues from the post**

- C1: Lost their father about a year ago, and their dog nine months later.
- C2: Asked God for a sign in despair, felt nothing happened, and lost their faith in God and heaven.
- C3: Had believed for four decades that God listened to their prayers.
- C4: Cries every day, often several times.
- C5: Says there seems to be 'no point in life', and says they can't live alone.
- C6: Still hopes for a sign and can't stop hoping.

### Inferred profile

- **Life stage and identity.** Inferred: an adult in their 40s, deeply attached to their parents, possibly living with or near their mother (C3, C5). Gender not stated. Sensitive and socially wounded (C5).
- **Faith and AI stance.** Inferred: a long-time believer whose faith collapsed under grief and silence, but who has not stopped hoping (C2, C6). Assumed: might respond to gentle spiritual companionship, but would reject any app promising signs or easy answers.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'When God feels silent' or 'Grief and unanswered prayer' meets them where they are (C2, C6). Confidence: medium.
- Gentle, honest grief creative that doesn't promise signs fits their wish that people had told the truth (C2). Confidence: low.

**Ad: friction**

- Ads with testimonies about receiving signs from loved ones would feel like a cruel joke (C2). Confidence: high.
- Upbeat, 'God has a plan' copy will be rejected out of hand (C5). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for grief and doubt let them name both losses at once (C1, C2). Confidence: high.
- AI chat that sits with lament (the Psalms of silence, Job) without forcing resolution could keep them talking (C2, C6). Confidence: medium.

**Onboarding & chat: friction**

- Safety-critical: 'no point in life' must prompt a careful check-in and free access to crisis resources such as 988 and grief support, never behind a paywall (C5). Confidence: high.
- Denomination and Bible-version steps feel irrelevant to someone whose faith just collapsed (C2). Confidence: medium.
- Any suggestion that their loss of faith is a failure would deepen their grief (C2, C3). Confidence: medium.

**Paywall & trial**

- Not in a state to evaluate subscriptions; a paywall during grief feels exploitative (C4, C5). Confidence: high.
- If they return over weeks, the free tier must carry them; conversion is unlikely and should not be pushed (C5). Confidence: medium.

### Assumptions

- Age range assumed from 'four decades' of faith; not stated.
- Gender not stated; kept neutral.
- Whether their mother is still living is unclear; the post speaks of both parents as pillars.
- The 'no point' wording is treated as a safety signal for product design; the post states no intent.

---

<a id="persona-037"></a>

## persona_037: The teen-turned-adult praying for a mother's sobriety and tempted to fast against doctor's orders

**Segment:** Faith growth  
**Struggle themes:** Grief & end of life, Family & parenting, Abuse & safety, Addiction & recovery  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `parent_addiction`, `intercession`, `young_adult`, `anticipatory_grief`, `safety_sensitive`

**Source:** [r/PrayerRequests post](https://www.reddit.com/r/PrayerRequests/comments/1ry57wy/), posted 2026-03-19 (en-US). US: weak signal (American idiom and medical context). Location not stated.

### Grounded facts

**Situation.** A young adult in their late teens living with an aunt, whose mother has been in and out of hospital for a year with alcohol and medication withdrawal and complications. They are mourning in advance, panicking when they hear she's drinking, and worried that losing her would set back a growing relationship with God. An aunt told them fasting is the strongest prayer; their doctor advised against fasting and the aunt they live with forbids it. Too tired to know what to pray, they hope short prayers are enough.

**Emotional state.** Scared and worn out, with grief that has become 'used to it', yet earnest and hopeful in prayer.

**Primary struggles**

- Their mother's severe alcohol addiction and repeated hospitalisations
- Fear of losing her, sharpened by a relative's prediction about a certain age
- Their own depression, trauma and panic attacks
- Wanting to fast for her despite a doctor's earlier advice not to

**Cues from the post**

- C1: Their mother has been hospitalised repeatedly for alcohol and medication withdrawal.
- C2: Has depression, trauma and panic attacks, and fears this will make them backslide in faith.
- C3: Wants to fast for their mother even though a doctor advised against it.
- C4: Lives with an aunt who has stopped them fasting before for health reasons.
- C5: Is so exhausted they don't know what to pray, and hopes short prayers are enough.
- C6: Most of all wants their mother's soul to be saved.
- C7: Asks strangers to pray for them and their family.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult in their late teens, living with extended family rather than their mother (C4). Gender not stated. Emotionally burdened beyond their years (C1, C2).
- **Faith and AI stance.** Inferred: a growing, sincere believer who leans on intercessory prayer and community requests (C6, C7). Assumed: very phone-native and would readily use AI chat and prayer features.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Praying for someone with an addiction?' speaks to their exact plea (C1, C7). Confidence: high.
- 'Short prayers count' or 'Words for when you don't know what to pray' answers a stated worry (C5). Confidence: high.

**Ad: friction**

- Ads touting fasting challenges could encourage something their doctor warned against (C3). Confidence: medium.
- Prosperity or 'just believe and she'll be healed' messaging risks devastating them if she dies (C1, C6). Confidence: medium.

**Onboarding & chat: resonates**

- Prayer features (pre-written prayers for a loved one's addiction and for their own anxiety) are the main draw (C1, C5). Confidence: high.
- Struggle prompts for a family member's addiction, anxiety and fear of loss match their situation (C1, C2). Confidence: high.
- AI chat as a place to ask 'are short prayers enough?' and 'will God hear me if I'm too tired?' (C5). Confidence: medium.

**Onboarding & chat: friction**

- Safety: if they ask about fasting, the chat must not encourage fasting against medical advice, and should offer other forms of devotion (C3, C4). Confidence: high.
- Panic attacks and depression should trigger a gentle pointer to real support alongside prayer (C2). Confidence: medium.
- Denomination and Bible-version steps may slow a distressed young user down before they reach prayer (C5). Confidence: low.

**Paywall & trial**

- A young adult living with relatives likely has very limited funds; the free tier decides retention (C4). Confidence: medium.
- A trial needing a card may be impossible or require the aunt's involvement (C4). Confidence: low.
- Paywalling prayer for a dying parent would feel cruel and damage trust (C1, C7). Confidence: medium.

### Assumptions

- Age given as a range only; the poster states they are an adult in their late teens.
- Gender not stated; kept neutral.
- The mother's name and medical details in the post are deliberately not recorded.
- Income assumed minimal.

---

<a id="persona-038"></a>

## persona_038: The former scripture-singer who weighed the faith and found it lacking

**Segment:** Sceptical / doubting  
**Struggle themes:** Church hurt, Politics & culture  
**Faith:** Committed believer, Deconstructing or left, Seeker or non-religious  
**Tags:** `sceptical`, `deconstructed`, `church_politics`, `former_zealot`, `non_target`, `theologically_literate`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1vr5czy/), posted 2026-08-17 (en-US). US: strong signal (US politics and church culture). State not recorded.

### Grounded facts

**Situation.** From early childhood through young adulthood, this person lived for God: singing Scripture for hours, making every choice through faithfulness, cutting off friends and culture. They became highly theologically literate. Over five or six years, anger at the church's politics, greed and abuse cover-ups turned into a systematic re-examination. Now they say they have fully deconstructed and won't reconstruct.

**Emotional state.** Settled after rage: grieved, done, and at peace living 'in the grey'.

**Primary struggles**

- Grief and anger after a lifetime of devotion that shaped every decision
- Lasting harm from suppressing their sexuality during adolescence for the faith
- Disgust at the church's ties to nationalism, money and the covering-up of abuse
- Concluding that Christianity fails both as a practice and as a moral origin

**Cues from the post**

- C1: Devoted to God from before age six; sang Scripture spontaneously for hours.
- C2: Suppressed their sexual development for the faith and says it caused lasting harm.
- C3: Became one of the most theologically adept people they knew.
- C4: Anger at the church's ties to conservatism, money and abuse cover-ups peaked over five or six years.
- C5: Says they have fully deconstructed, won't reconstruct, and now 'live in the grey'.

### Inferred profile

- **Life stage and identity.** Inferred: an adult in their late 20s to 30s, given a lifetime of devotion through college and young adulthood plus five or six years of reckoning (C1, C4). Gender not stated. Highly articulate and analytical (C3).
- **Faith and AI stance.** Inferred: post-Christian, finished with deconstruction rather than mid-crisis (C5). Assumed: views faith apps, particularly AI ones, as products of the culture they rejected.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Essentially nothing; they are a non-target user. At most an intellectual curiosity click on a 'Hard questions about the Bible' ad, to see how it answers (C3, C5). Confidence: low.

**Ad: friction**

- Faith-app ads read as commercialised Christianity, the 'capital-drunk' institution they condemn (C4). Confidence: high.
- Patriotic or prosperity-coded creative would provoke active hostility, and possibly negative word of mouth (C4). Confidence: high.

**Onboarding & chat: resonates**

- If tested, they'd probe the AI on historical criticism and moral origins; honest, scholarly answers might earn grudging respect (C3, C5). Confidence: low.

**Onboarding & chat: friction**

- Denomination and Bible-version steps confirm the app is for believers; they leave (C5). Confidence: high.
- Pat apologetics answers would be screenshotted and mocked (C3, C4). Confidence: medium.

**Paywall & trial**

- Will never pay; monetising faith reinforces their critique (C4, C5). Confidence: high.
- Useful to Bible Chat as a negative-targeting signal: deconstruction-content audiences who are post-faith should be excluded from acquisition spend (C5). Confidence: medium.

### Assumptions

- Age range assumed from the timeline; not stated.
- Gender not stated; kept neutral.
- Included as a non-target sceptic to mark where the funnel shouldn't spend.
- The specific political references in the post are summarised, not reproduced.

---

<a id="persona-039"></a>

## persona_039: The student sniffing every outlet at 3 a.m. while planning a semester abroad

**Segment:** Struggle-led  
**Struggle themes:** Mental health  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `ocd`, `anxiety`, `insomnia`, `student`, `faith_unstated`

**Source:** [r/Anxiety post](https://www.reddit.com/r/Anxiety/comments/1t3a1tf/), posted 2026-05-04 (en-US). US: strong signal (US student loans; applying for a visa to study abroad). State not recorded.

### Grounded facts

**Situation.** A student living with their mother, with anxiety and OCD. Their current fixation is fire: they must check and sniff every outlet and the stove, sometimes smell smoke that isn't there, and can't sleep until they've checked. On top of that they're confused about student loans, need to find housing abroad, and haven't paid the deposit to start a visa process due in five months.

**Emotional state.** Wired and frazzled at 3 a.m., self-aware about how strange the compulsion sounds, and overwhelmed by a pile of practical tasks.

**Primary struggles**

- OCD compulsions around fire: checking and sniffing outlets and the stove before sleep
- Imagining the smell of smoke, and waking their mother to check
- Insomnia, with an early alarm
- Stress about school, student loans, a broken fridge and an approaching deadline for a study-abroad visa

**Cues from the post**

- C1: Has anxiety and OCD; current compulsion is checking and sniffing outlets and the stove for smoke.
- C2: Sometimes thinks they smell smoke, and woke their mother to check.
- C3: Is awake at nearly 3 a.m. and must be up at 6.
- C4: Is stressed about school, student loans, accommodation and a visa deposit with five months left.
- C5: No mention of faith or prayer.

### Inferred profile

- **Life stage and identity.** Inferred: a college-age student living with their mother, preparing to study abroad (C2, C4). Gender not stated. Organised enough to be planning big moves, yet stuck in night-time loops (C3, C4).
- **Faith and AI stance.** Inferred: no faith cues (C5). Assumed: a digital native who might use AI for practical help (loans, visas) more than for comfort.

### Bible Chat funnel hypotheses

**Ad: resonates**

- A late-night anxiety hook ('Can't sleep? Quiet your mind') may catch them at 3 a.m. (C3). Confidence: low.

**Ad: friction**

- Religious framing is unlikely to register; no faith cues (C5). Confidence: high.
- Ads with 'check in every day' habit language could subtly echo checking compulsions (C1). Confidence: low.

**Onboarding & chat: resonates**

- The anxiety and sleep struggle prompts are the only clear fit (C1, C3). Confidence: low.

**Onboarding & chat: friction**

- Denomination and Bible version are a wall for a non-believer; very likely drop-off (C5). Confidence: high.
- Chat that offers reassurance ('your house won't catch fire') feeds the OCD cycle; it should gently redirect toward treatment strategies and professional help (C1, C2). Confidence: medium.

**Paywall & trial**

- Won't pay; money is going to loans, a visa deposit and a move abroad (C4). Confidence: high.
- Dismisses the soft paywall and likely uninstalls (C5). Confidence: medium.

### Assumptions

- Age range assumed (college-age adult); not stated.
- Gender not stated; kept neutral.
- That they would see a faith-app ad at all is uncertain (C5).
- Destination country for study abroad is not recorded.

---

<a id="persona-040"></a>

## persona_040: The lapsed Catholic-school 'good student' rebuilding identity after a late diagnosis

**Segment:** Sceptical / doubting  
**Struggle themes:** Mental health, Abuse & safety  
**Faith:** Deconstructing or left, Seeker or non-religious, Tradition: Catholic  
**Tags:** `sceptical`, `deconstruction`, `lapsed_catholic`, `neurodivergence`, `spiritual_seeking`, `non_coercive_spirituality`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1x4ht4t/), posted 2026-10-12 (en-US). US: strong signal (refers to mainstream US culture; US Catholic schooling). State not recorded.

### Grounded facts

**Situation.** Sent to Catholic school through high school by a devout-but-lax Catholic mother and an atheist father raised Baptist, this person 'succeeded' spiritually and academically. Over 20+ years they drifted away, partly as academic burnout complicated their identity as a 'good student'. A recent adult neurodivergence diagnosis has them rebuilding who they are, including listening to an inner pull toward spirituality. They are starting a more deliberate deconstruction and want a spiritual home that isn't coercive.

**Emotional state.** Reflective and cautious, curious more than pained. Inviting others to relate.

**Primary struggles**

- Identity reconstruction after an adult neurodivergence diagnosis
- Untangling 'good Catholic' from 'good student' after academic struggle and burnout
- A faint pull toward spirituality, with no home that doesn't feel coercive or superior
- Distance from Catholicism, cemented by the Church's abuse scandals

**Cues from the post**

- C1: Attended Catholic school through 12th grade; parents were a lapsed Catholic and an atheist raised Baptist.
- C2: Realised that being a 'good Catholic' and a 'good student' were intertwined for them.
- C3: Drifted away over more than 20 years rather than leaving deliberately.
- C4: Recently diagnosed as neurodivergent as an adult and is reconstructing their identity.
- C5: Feels some inner pull toward spirituality but can't find a home that isn't coercive or self-superior.
- C6: The Church's child abuse scandals ensure they won't return to Catholicism.

### Inferred profile

- **Life stage and identity.** Inferred: an adult in their late 30s or 40s, given more than two decades since Catholic school, with higher education (C2, C3). Gender not stated. Introspective and precise about language (C2).
- **Faith and AI stance.** Inferred: a spiritual seeker, not a believer, who is wary of any system claiming superiority (C5, C6). Assumed: might try neutral tools for exploration but rejects anything that feels like recruitment.

### Bible Chat funnel hypotheses

**Ad: resonates**

- A non-coercive, exploratory angle ('Explore Scripture on your own terms') could catch their curiosity (C5). Confidence: low.

**Ad: friction**

- Catholic-coded imagery or institution-heavy branding meets a firm wall (C6). Confidence: high.
- Achievement-style framing (streaks, badges, 'level up your faith') re-creates the 'good student' trap they're untangling (C2). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat that explains texts from multiple perspectives, without insisting on one, fits a seeker (C5). Confidence: low.
- A struggle prompt for identity or 'exploring faith' would let them in without pretending to believe (C4, C5). Confidence: low.

**Onboarding & chat: friction**

- Denomination step: 'raised Catholic' is the last box they want; 'exploring / none' must exist (C3, C6). Confidence: high.
- Completion-tracking daily plans could feel like grading (C2). Confidence: medium.
- Anything that sounds self-assured about being the one true path triggers their coercion alarm (C5). Confidence: medium.

**Paywall & trial**

- Very unlikely to pay; the product is too explicitly Christian for where they are (C5, C6). Confidence: high.
- A soft paywall shown early confirms their suspicion that faith gets sold; they leave (C5). Confidence: medium.

### Assumptions

- Age range assumed from the 20+ years since school; not stated.
- Gender not stated; kept neutral.
- Nature of the neurodivergence diagnosis is not recorded.
- Income unknown.

---

<a id="persona-041"></a>

## persona_041: The professional mother leaving a fundamentalist-raised husband who undermines her in front of her son

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Family & parenting, Abuse & safety  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `verbal_abuse`, `leaving_marriage`, `coercive_control`, `parenting`, `non_religious`

**Source:** [r/Divorce post](https://www.reddit.com/r/Divorce/comments/1x9jw45/), posted 2026-10-19 (en-US). US Midwest: weak signal (refers to a Midwestern state university). City and state not recorded.

### Grounded facts

**Situation.** A woman with a master's degree who once ran a successful case-management business. Her husband, raised in a fundamentalist household, undermined her work and confidence over years and has called her degrading names in front of her pre-teen son. She has found a divorce attorney and is moving her accounts. She is not religious herself and describes his religious background as part of the problem.

**Emotional state.** Resolved but shaken; rebuilding her sense of self.

**Primary struggles**

- A husband who undermined her career and called her slurs in front of her son
- Secretly preparing to divorce: attorney found, accounts being moved
- Losing confidence after building a successful business
- His fundamentalist upbringing shaping his view of wives

**Cues from the post**

- C1: Has found a divorce attorney and is moving her accounts.
- C2: Built a six-figure case-management business and holds a master's degree.
- C3: Her husband comes from a fundamentalist religious background.
- C4: He has called her slurs in front of her pre-teen son.
- C5: She feels he undermined her career and confidence.
- C6: She is not religious herself.

### Inferred profile

- **Life stage and identity.** Inferred: a professional woman in her 30s or 40s with a pre-teen son (C2, C4). Organised and planning carefully (C1).
- **Faith and AI stance.** Inferred: not religious, and wary of religion as a tool of control (C3, C6). Assumed: would not seek out a faith app.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Almost nothing; at most, 'Faith that doesn't excuse abuse' messaging might register (C3, C4). Confidence: low.

**Ad: friction**

- 'Biblical wife' or submission-themed creative mirrors the views she's leaving (C3, C5). Confidence: high.

**Onboarding & chat: resonates**

- None as a target user (C6). Confidence: medium.

**Onboarding & chat: friction**

- Denomination and Bible-version steps are irrelevant to her (C6). Confidence: high.
- If she ever tried it, any hint that she should stay and submit would confirm her distrust; the chat should name verbal abuse and point to domestic-abuse resources (C4). Confidence: medium.

**Paywall & trial**

- Will not try or pay (C6). Confidence: high.

### Assumptions

- Age range assumed; not stated.
- Region recorded only as US Midwest.
- Her son's exact age is not recorded.
- Included as a non-target user.

---

<a id="persona-042"></a>

## persona_042: The single mom three weeks into new antidepressants, gripped by a sense of doom

**Segment:** Faith growth  
**Struggle themes:** Mental health, Family & parenting  
**Faith:** Believer, practice unclear  
**Tags:** `faith_growth`, `anxiety`, `medication_adjustment`, `single_parent`, `special_needs_parenting`, `prayer_request`

**Source:** [r/PrayerRequests post](https://www.reddit.com/r/PrayerRequests/comments/1w5ocdy/), posted 2026-09-02 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A single mother of an autistic young child who is close to agoraphobic. About three weeks ago she started a new antidepressant and has since felt paranoid with a sense of impending doom. She asks for prayer to get through this period.

**Emotional state.** Frightened and exhausted, reaching out to God and others.

**Primary struggles**

- Paranoia and a sense of impending doom since starting new antidepressants
- Being almost agoraphobic
- Raising an autistic young child alone
- Needing prayer to get through

**Cues from the post**

- C1: A single mom of an autistic young child.
- C2: Nearly agoraphobic.
- C3: Started new antidepressants about three weeks ago.
- C4: Feels paranoid with a sense of impending doom.
- C5: Asks for prayer.

### Inferred profile

- **Life stage and identity.** Inferred: a mother, probably in her 20s to 40s, mostly homebound with a child who needs extra care (C1, C2).
- **Faith and AI stance.** Inferred: turns to prayer communities when struggling (C5). Assumed: values support she can reach from home.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Anxious? Pray with someone right now' fits a homebound user (C2, C4, C5). Confidence: high.
- Single-parent encouragement creative fits C1. Confidence: medium.

**Ad: friction**

- Messages implying anxiety means weak faith would add shame (C4). Confidence: medium.

**Onboarding & chat: resonates**

- Anxiety and fear struggle prompts fit (C4). Confidence: high.
- Short guided prayers and calming psalms she can use at home (C2, C5). Confidence: high.
- A daily verse widget is a small, steady anchor (C2). Confidence: medium.

**Onboarding & chat: friction**

- The chat should gently urge her to call her prescriber about new paranoia after a medication change, and keep crisis lines like 988 free (C3, C4). Confidence: high.
- A long onboarding is hard to finish with a young child and high anxiety (C1, C4). Confidence: medium.

**Paywall & trial**

- A single income makes the free tier most likely (C1). Confidence: medium.
- A paywall in front of prayers during distress would feel cold (C4, C5). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- Her child's exact age is not recorded.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.
- No self-harm stated.

---

<a id="persona-043"></a>

## persona_043: The progressive Christian woman ready to give up on Christian men

**Segment:** Sceptical / doubting  
**Struggle themes:** Marriage & relationships, Family & parenting, Church hurt  
**Faith:** Committed believer, Wavering or doubting, Tradition: Progressive Christian  
**Tags:** `sceptical`, `dating`, `misogyny_in_church`, `progressive_christian`, `childhood_trauma`, `faith_wavering`

**Source:** [r/Christianity post](https://www.reddit.com/r/Christianity/comments/1tw46xi/), posted 2026-06-03 (en-US). US: weak signal (American idiom and dating culture). Location not stated.

### Grounded facts

**Situation.** A progressive Christian woman who wants a partner to go to church with her. Over and over, men who seemed egalitarian (some called themselves feminists) became controlling: guiding her prayers, expecting her to clean their homes, demanding sex as 'submission', and scolding her for paying for her own lunch. She knows the Hebrew behind 'helper' and gets shut down for saying so. Given her own family history with Christian men, she asks if this is just how they all are, and is close to dating atheists or staying single.

**Emotional state.** Exasperated, sarcastic and fed up, with real hurt underneath. She still wants a Christ-centred marriage.

**Primary struggles**

- Repeatedly dating Christian men who turn controlling and coercive in the name of 'headship'
- Being told she can't pray without being 'guided' or correct a bad reading of Scripture
- Pressure to give up work and finances despite earning more
- Childhood abuse by a Christian stepfather, and a Christian father who left

**Cues from the post**

- C1: Wants a Christ-centred relationship and a partner who goes to church with her.
- C2: Christian boyfriends have stopped her praying without their 'guidance' and expected sexual submission.
- C3: Explains that the Hebrew word for 'helper' is closer to 'rescuer', and is told women shouldn't teach.
- C4: Calls herself progressive and avoids dating conservatives, yet sees the same pattern.
- C5: Her father left when she was small and a Christian stepfather abused her as a child.
- C6: Is 'about to just stay single or date an atheist'.

### Inferred profile

- **Life stage and identity.** Inferred: a working woman, probably in her late 20s or 30s, financially independent and earning more than recent partners (C2). Gender stated as female. Theologically literate, with some biblical-language study (C3).
- **Faith and AI stance.** Inferred: still a believer, but losing patience with how the faith is practised by men around her (C1, C6). Assumed: would value an AI that engages with original-language nuance without patriarchal assumptions.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'What does the Hebrew actually say?' or original-language study hooks reward her expertise (C3). Confidence: medium.
- An egalitarian, women-led creative voice would signal the app isn't going to lecture her (C2, C4). Confidence: medium.

**Ad: friction**

- Any 'biblical womanhood' or submission-focused creative is an instant block (C2). Confidence: high.
- Ads with a male pastor figure explaining Scripture to women may irritate her (C3). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat as a sparring partner on contested passages (Genesis 2, the Pauline epistles) with scholarly range (C3). Confidence: high.
- Struggle prompts for relationships and church hurt let her name the pattern (C2, C5). Confidence: medium.

**Onboarding & chat: friction**

- If the chat defaults to complementarian answers on headship or submission, she'll assume the app is built by the men she's describing (C2, C3). Confidence: high.
- The denomination step needs a progressive or 'non-denominational' option that doesn't imply a conservative default (C4). Confidence: medium.
- Trauma-adjacent questions need care; the chat shouldn't push forgiveness of her stepfather (C5). Confidence: medium.

**Paywall & trial**

- Has her own income and might start a 7-day trial to test the theological depth (C2, C3). Confidence: medium.
- Converts only if the chat proves egalitarian and rigorous; one patriarchal answer and she cancels (C2). Confidence: medium.
- Prefers monthly ($12.99) to keep leverage over a product she doesn't yet trust (C6). Confidence: low.

### Assumptions

- Age range assumed from career and dating history; not stated.
- The details of her childhood abuse are reduced to a single line for privacy.
- Denomination not stated.
- Income assumed solid; she says she out-earns partners.

---

<a id="persona-044"></a>

## persona_044: The grieving daughter whose husband resents the time she spends with her widowed dad

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Grief & end of life, Abuse & safety  
**Faith:** Committed believer  
**Tags:** `struggle`, `grief`, `controlling_spouse`, `marriage_strain`, `biblical_wife_question`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1pmre05/), posted 2025-12-14 (en-US). US: weak signal (American idiom; layoffs). Location not stated.

### Grounded facts

**Situation.** A woman in her mid-30s whose mother died early this year after three years of cancer. She and her father attend a grief group together. Her husband resents the time she spends with her father, tries to limit it, and threatens to leave. She has been laid off twice. She asks what a godly wife should do.

**Emotional state.** Grieving, torn and second-guessing herself.

**Primary struggles**

- Her mother's death this year after years of cancer
- A husband who limits her time with her grieving father and threatens to leave
- Two layoffs adding financial stress
- Wondering what being a godly wife requires

**Cues from the post**

- C1: Her mother died this year after three years of cancer.
- C2: She attends a grief group with her father.
- C3: Her husband limits her time with her father and threatens to leave.
- C4: She has been laid off twice.
- C5: Asks what a godly wife should do.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her mid-30s, grieving, financially stretched (C1, C4). Close to her father (C2).
- **Faith and AI stance.** Inferred: a believer who frames marriage in biblical terms (C5). Assumed: would look for Scripture to settle her guilt.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Grieving a parent?' content meets C1 and C2. Confidence: high.
- 'What does a godly marriage really look like?' fits C5. Confidence: medium.

**Ad: friction**

- Submission-only messaging could push her to accept control (C3, C5). Confidence: medium.

**Onboarding & chat: resonates**

- Grief and marriage struggle prompts both apply (C1, C3). Confidence: high.
- AI chat on honouring parents and marriage as partnership answers C5. Confidence: medium.

**Onboarding & chat: friction**

- The chat should note that isolating someone from family and threatening to leave can be controlling, and suggest counselling (C3). Confidence: medium.

**Paywall & trial**

- Two layoffs make the free tier most likely (C4). Confidence: high.

### Assumptions

- Age given as a range only.
- Denomination not stated.
- Children not mentioned.
- Location not stated.

---

<a id="persona-045"></a>

## persona_045: The young wife who forgave spiritually but whose jaw hasn't

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Mental health  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `marriage`, `broken_trust`, `spiritual_leadership`, `resentment`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1wigvii/), posted 2026-09-17 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A woman in her mid-20s, recently married to a slightly older husband; both Christians who attend church together. She is the one who suggests praying and reading Scripture together. He quotes Scripture when it suits him, called her names once and initially defended it, and before marriage pushed past a boundary she had set. She later found he had lied about past relationships. She has forgiven him 'spiritually' but asks how to be a wise Christian wife without ignoring patterns.

**Emotional state.** Measured and conscientious; takes her share of blame, but is uneasy and resentful. Grinding her teeth from stress.

**Primary struggles**

- Not seeing her husband as a spiritual leader; she initiates prayer and Bible reading
- Name-calling in a fight, which he first justified and later apologised for
- Pressure before marriage to cross a sexual boundary she had set for faith reasons
- Lies about his past relationships, and stress she now carries in her body

**Cues from the post**

- C1: She initiates prayer and Bible reading; his spiritual initiative is mostly Sunday church.
- C2: Feels Scripture is used when it supports his side.
- C3: He called her names during an argument and first said her behaviour justified it.
- C4: Before marriage he kept pushing past a sexual boundary she held for faith reasons.
- C5: Found out he lied about his past relationships.
- C6: Has started clenching and grinding her teeth from stress.
- C7: Asks how to be wise, not naive, as a Christian wife.

### Inferred profile

- **Life stage and identity.** Inferred: a newly married woman in her mid-20s, the spiritually driven partner (C1). Fair-minded and quick to own her part (C4). Assumed: both spouses working.
- **Faith and AI stance.** Inferred: a committed believer who wants disciplined couple devotion (C1, C7). Assumed: would use AI chat to check Scripture usage and get balanced counsel.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Forgiven but still hurting?' names her gap between spiritual and emotional forgiveness (C6, C7). Confidence: high.
- 'Pray together as a couple' creative matches what she already tries to lead (C1). Confidence: medium.

**Ad: friction**

- Ads telling wives to submit more would land badly given C3 and C4. Confidence: medium.
- Breezy couple-goals content may feel performative next to her reality (C5). Confidence: low.

**Onboarding & chat: resonates**

- Couples daily plans are an obvious draw, since she wants a shared devotional rhythm (C1). Confidence: high.
- AI chat to ask 'is he using this verse correctly?' fits C2. Confidence: medium.
- Struggle prompts for trust, anger and marriage fit (C3, C5). Confidence: high.

**Onboarding & chat: friction**

- If the chat tells her to simply forgive and forget, she'll feel her wisdom question is ignored (C7). Confidence: medium.
- The physical stress signal (C6) deserves a nudge toward counselling, not just prayer. Confidence: low.

**Paywall & trial**

- Likely to start the 7-day trial, especially if couples features are previewed before the paywall (C1). Confidence: medium.
- Might choose annual ($59.99) as an investment in their marriage, if the husband engages too (C1, C7). Confidence: low.
- If he doesn't engage, she may downgrade to free and use it alone (C1). Confidence: low.

### Assumptions

- Ages given as ranges only.
- Denomination not stated.
- Household income assumed stable; he 'provides for us'.
- No indication of physical abuse.

---

<a id="persona-046"></a>

## persona_046: The intern who handed a stranger $20, watched it go to weed, and prayed anyway

**Segment:** Struggle-led  
**Struggle themes:** Money & work  
**Faith:** Committed believer  
**Tags:** `struggle`, `generosity_dilemma`, `young_professional`, `urban_life`, `grace`, `committed_believer`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1vel42s/), posted 2026-08-03 (en-US). US: strong signal (US convenience-store and department-store chains, dollar amounts, city internship). State not recorded.

### Grounded facts

**Situation.** A young intern on a lunch-break walk in the city was approached by a man asking for help with clothes. The poster gave him $20, followed him toward a store, and watched the money change hands with a friend who turned out to be dealing weed. When asked for another $20, they declined and left. Walking back, they reflected that Jesus said to give to whoever asks, that God sends sunsets on the unjust too, and that they themselves have wasted God's gifts. They prayed for the man's salvation.

**Emotional state.** Bemused and a little shaken, but settled by the end: forgiving, reflective and gently humorous.

**Primary struggles**

- Uncertainty about whether giving to someone who misled them was wise or naive
- Discomfort at realising their money likely went to drugs
- Working out how Jesus's command to give to whoever asks applies in real life

**Cues from the post**

- C1: Gave $20 to a man who asked for help with clothes and later saw it go toward weed.
- C2: Declined to give more and left because they were uncomfortable.
- C3: Recalled Jesus's teaching to give to the one who asks.
- C4: Reflected that they too have spent God's gifts on meaningless things.
- C5: Prayed for the man's forgiveness and salvation, and hopes to love him well if they meet again.
- C6: Is an intern on a lunch break in a city.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult, early in a career, in an urban internship (C6). Gender not stated. Kind-hearted, a bit naive about street dynamics, and introspective (C1, C4).
- **Faith and AI stance.** Inferred: an earnest believer who instinctively interprets daily life through Jesus's words (C3, C5). Assumed: digitally native and comfortable asking an AI 'was that right?' questions.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'What would Jesus do… really?' applied to everyday dilemmas fits their reflective style (C3). Confidence: medium.
- Short, story-based creative about ordinary faith moments in the city mirrors their lunch-break experience (C6). Confidence: low.

**Ad: friction**

- Heavy doom-or-sin messaging feels foreign to someone who leans toward grace (C4, C5). Confidence: low.
- Long-commitment ads may not fit an intern's packed schedule (C6). Confidence: low.

**Onboarding & chat: resonates**

- AI chat on 'how do I give wisely without being cynical?' is a clear first question (C1, C2, C3). Confidence: medium.
- Prayers for strangers or for the poor slot into what they already did (C5). Confidence: medium.
- A lunchtime daily verse fits a routine of solo lunch walks (C6). Confidence: medium.

**Onboarding & chat: friction**

- If the AI scolds them for naivety or, conversely, for not giving more, it misses the nuance they reached on their own (C2, C4). Confidence: low.
- The struggle step may feel overstated; their issue is a dilemma, not a crisis (C1). Confidence: low.

**Paywall & trial**

- An intern's pay is modest; likely to stay on free and use the daily verse (C6). Confidence: medium.
- If they become a regular reflective user, monthly ($12.99) is the most plausible upgrade once employed full time (C6). Confidence: low.

### Assumptions

- Age range assumed from internship status; not stated.
- Gender not stated; kept neutral.
- Store names in the post are not recorded.
- The segment tag 'struggle' is kept, though the post is more reflective than distressed.

---

<a id="persona-047"></a>

## persona_047: The celibate, recovering believer rejected by Christian women for the man he used to be

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Mental health, Addiction & recovery  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `past_regret`, `dating_rejection`, `neurodivergent`, `recovery`, `committed_believer`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1ppiglo/), posted 2025-12-18 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A man in his late 20s who is autistic and lives with bipolar depression and PTSD. A former heavy drinker, he spent years in casual hookups. He has been celibate for about two and a half years and has grown deeper in faith, but Christian women he's interested in reject him once they learn his past. He regrets it and wonders if he'll ever be accepted.

**Emotional state.** Lonely and regretful, but growing in faith.

**Primary struggles**

- Rejection by Christian women because of his past
- Regret over years of hookups and drinking
- Living with autism, bipolar depression and PTSD
- Wanting to be seen as who he is now

**Cues from the post**

- C1: Autistic, with bipolar depression and PTSD.
- C2: A former alcoholic with years of casual hookups.
- C3: Celibate for about two and a half years.
- C4: Has grown deeper in his faith.
- C5: Rejected by Christian women because of his past.
- C6: Regrets his past deeply.

### Inferred profile

- **Life stage and identity.** Inferred: a single man in his late 20s, in recovery, managing several conditions (C1, C2). Lonely (C5).
- **Faith and AI stance.** Inferred: a committed, growing believer (C3, C4). Assumed: may find a non-judgemental AI easier than people.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Your past doesn't define you' meets C5 and C6. Confidence: high.
- Recovery and redemption stories fit C2 and C4. Confidence: medium.

**Ad: friction**

- Couples-focused or 'find your Christian spouse' creative could sting (C5). Confidence: low.

**Onboarding & chat: resonates**

- AI chat on grace and new creation (2 Corinthians 5:17) addresses C6. Confidence: high.
- Clear, literal, structured plans may suit an autistic user (C1). Confidence: low.
- Struggle prompts for loneliness and regret fit (C5, C6). Confidence: medium.

**Onboarding & chat: friction**

- The chat should support his care team for bipolar depression and PTSD, not replace it (C1). Confidence: medium.

**Paywall & trial**

- Could start the 7-day trial if the first chat feels accepting (C5). Confidence: medium.
- Income unknown; monthly ($12.99) is the easiest commitment (C1). Confidence: low.

### Assumptions

- Age given as a range only.
- Income and employment not stated.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.
- Denomination not stated.

---

<a id="persona-048"></a>

## persona_048: The deconstructing husband who still prays with his wife because it helps them both

**Segment:** Sceptical / doubting  
**Struggle themes:** Marriage & relationships, Illness & caregiving  
**Faith:** Deconstructing or left  
**Tags:** `sceptical`, `deconstruction`, `mixed_faith_marriage`, `caregiving_spouse`, `prayer_as_practice`, `former_church_leader`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1thb1id/), posted 2026-05-19 (en-US). US: strong signal (US vet costs in dollars, American idiom). State not recorded.

### Grounded facts

**Situation.** A married man, once an eloquent public prayer at church, who is now deconstructing. His wife, a former atheist turned quiet believer, has had cancer for years (near-undetectable but not in remission) along with depression and anxiety. Her faith is a lifeline: she imagines meeting animals in heaven and introducing him to her late mother. He prays with her at every meal and in hard moments, and tonight offered to pray for her sore throat, her father in hospital and their sick cat. He finds it cathartic even without belief.

**Emotional state.** Warm, wry and tender. Deeply in love, calm about his doubts, and openly surprised that he enjoyed praying.

**Primary struggles**

- Deconstructing his own faith while married to a woman whose faith holds her together
- His wife's long-running cancer, depression, anxiety and panic attacks
- Expensive vet bills and a heap of other small crises
- Making sense of why prayer still feels good when he doubts anyone is listening

**Cues from the post**

- C1: Is deconstructing but prays with his wife at every meal and in hard times.
- C2: His wife has cancer that is near-undetectable but not in remission, plus depression, anxiety and panic attacks.
- C3: Used to be an eloquent public prayer at church and now attributes its power to authenticity.
- C4: Says vocalising burdens is cathartic for him even without faith.
- C5: Once almost broke up with her because her faith didn't meet his church group's standards; he has grown since.
- C6: Says he'll explore non-theistic alternatives only if his wife gets on the same page.

### Inferred profile

- **Life stage and identity.** Inferred: a married man, probably in his late 20s or 30s, the steady partner to a chronically ill wife (C2). Former church insider, emotionally intelligent and self-deprecating (C3, C5).
- **Faith and AI stance.** Inferred: a doubter who values the practice of prayer for its human effect (C1, C4). Assumed: open to tools his wife would benefit from, but not seeking belief for himself.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Pray with someone you love' or prayer-for-a-sick-spouse creative fits the practice he keeps for her (C1, C2). Confidence: medium.
- A 'prayer as honesty' angle reflects his own reframing (C3, C4). Confidence: low.

**Ad: friction**

- Apologetics-style 'reasons to believe' ads miss him completely (C6). Confidence: medium.
- Performative, polished-piety creative is exactly what he left (C3). Confidence: medium.

**Onboarding & chat: resonates**

- Prayer features with short spoken prayers for illness or anxiety could be something he uses with his wife (C1, C2). Confidence: medium.
- Daily verses about heaven and comfort may help his wife more than him (C2). Confidence: low.

**Onboarding & chat: friction**

- Denomination step: he'd hesitate; his past tradition no longer fits his beliefs (C3, C6). Confidence: medium.
- If the AI challenges his doubts or tries to win him back, he disengages (C6). Confidence: medium.

**Paywall & trial**

- Facing medical and vet bills, he's cost-conscious; free tier unless his wife loves it (C2). Confidence: medium.
- If anyone pays, it's for her: a gift-like monthly plan makes sense, not a commitment for himself (C1, C2). Confidence: low.

### Assumptions

- Age range assumed; not stated.
- That his wife would be the actual app user is an assumption.
- Medical details of his wife are kept general.
- Income unknown; vet and medical costs are noted.

---

<a id="persona-049"></a>

## persona_049: The autistic Christian woman finally admitting she falls for women

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Loneliness & isolation, Sex & purity, LGBTQ & identity  
**Faith:** Committed believer  
**Tags:** `struggle`, `sexuality_and_faith`, `neurodivergence`, `secrecy`, `loneliness`, `committed_believer`

**Source:** [r/Christianity post](https://www.reddit.com/r/Christianity/comments/1rkgxfn/), posted 2026-03-04 (en-US). US: strong signal (American idiom and social-media culture). State not recorded.

### Grounded facts

**Situation.** A woman in her late 20s with autism, ADHD and OCD, raised mostly in a Christian home. Looking back, her childhood fascinations and teenage obsessions with female celebrities and friends were attraction, not just special interests. A recent close friendship turned into love. She sees it as a temptation that is only sinful if acted on, wants to marry a man someday, and has told only a few people. She asks what to do.

**Emotional state.** Confused, earnest and quietly anguished: 'it's eating at me'. Wants to be believed that this is real.

**Primary struggles**

- Recognising in adulthood a lifelong attraction to women she had dismissed as autistic hyperfixation
- Falling in love with a close friend she called 'like a sister'
- Believing same-sex relationships are wrong if acted on, while wanting to end up with a man
- Keeping this from her mother and from many friends

**Cues from the post**

- C1: Is autistic, has ADHD and OCD, and describes herself as high-functioning.
- C2: Mistook her attraction to women for hyperfixation for years.
- C3: Fell in love with a close friend she referred to as a sister.
- C4: Sees it as temptation, sinful only if acted on, and wants to end up with a man.
- C5: Hasn't told her mother or many friends.
- C6: Says 'it's eating at me so much' and asks for advice.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her late 20s, neurodivergent, previously in a long relationship with a man (C1). Self-reflective and detailed. Assumed: lives independently.
- **Faith and AI stance.** Inferred: a committed believer with a traditional sexual ethic, now struggling under its weight (C4). Assumed: may prefer text-based, private interaction over face-to-face conversations, consistent with her neurodivergence and secrecy (C1, C5).

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Questions you can't ask anyone else' or private-chat framing fits her secrecy (C5). Confidence: medium.
- A gentle 'You're not alone in this' approach meets her anguish (C6). Confidence: low.

**Ad: friction**

- Heavy 'freedom from same-sex attraction' messaging could feel shaming and harmful (C4). Confidence: medium.
- LGBT-affirming creative might also clash with her current convictions (C4). Confidence: low.

**Onboarding & chat: resonates**

- AI chat lets her lay out the whole story privately, as she did in the post (C5, C6). Confidence: high.
- Struggle prompts for identity, loneliness and anxiety fit (C1, C6). Confidence: medium.

**Onboarding & chat: friction**

- The chat's stance is decisive: it should respect her convictions without shaming her, and should not push her toward a single answer (C4). Confidence: high.
- OCD could turn the chat into a reassurance loop; the app should notice repetition and suggest support (C1). Confidence: medium.
- Long onboarding with many choices may overwhelm a user with ADHD (C1). Confidence: low.

**Paywall & trial**

- Could start a 7-day trial if the first conversation feels safe (C6). Confidence: medium.
- Would value a private, ongoing outlet; monthly ($12.99) is plausible (C5). Confidence: low.

### Assumptions

- Age given as a range only.
- Denomination not stated.
- Income not stated.
- That she prefers text-based interaction is an assumption from C1 and C5.

---

<a id="persona-050"></a>

## persona_050: The single believer afraid one lonely Christmas night made them a stumbling block

**Segment:** Faith growth  
**Struggle themes:** Mental health, Loneliness & isolation, Sex & purity  
**Faith:** Committed believer, New or returning  
**Tags:** `faith_growth`, `sexual_guilt`, `loneliness`, `scrupulosity`, `new_believer`, `committed_believer`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1spg116/), posted 2026-04-19 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** Someone who became a born-again believer three years ago and has occasionally struggled with masturbation since. Over Christmas, feeling lonely, they reconnected with a male friend over dinner and had a sexual encounter they immediately regretted. They apologised to him the next morning; he wasn't bothered. Now a verse about causing 'little ones' to stumble has them afraid they did something grave. They quote it from the CSB translation.

**Emotional state.** Anxious and remorseful, with crying emojis and a pleading tone. They take the warning very literally.

**Primary struggles**

- Guilt over a sexual encounter with an old friend during a lonely holiday visit
- Fear that they caused him to stumble, based on a severe warning in Matthew
- Loneliness as an unmarried believer
- Unsure how to receive forgiveness for both of them

**Cues from the post**

- C1: Quotes Matthew 18:6 from the Christian Standard Bible (CSB).
- C2: Became a born-again believer about three years ago.
- C3: Was feeling lonely and wanted to be held, as they aren't married.
- C4: Had a sexual encounter with a friend and apologised the next day.
- C5: Fears they caused him to stumble and asks whether believers do.
- C6: Prayed for forgiveness but 'forgot to forgive the both of us'.

### Inferred profile

- **Life stage and identity.** Inferred: an unmarried young adult (20s–30s), a relatively new believer (C2, C3). Gender not stated. Earnest and literal in reading Scripture (C1, C5).
- **Faith and AI stance.** Inferred: a committed believer who uses a specific modern translation (C1). Prone to scrupulous worry (C5, C6). Assumed: would welcome a private, nonjudgemental space to ask embarrassing questions.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Feeling guilty? Ask what the Bible really says about grace' fits their fear (C5, C6). Confidence: high.
- Loneliness-for-singles creative meets the trigger they named (C3). Confidence: medium.

**Ad: friction**

- Purity-pledge or shame-based creative would deepen their anxiety (C4, C5). Confidence: medium.

**Onboarding & chat: resonates**

- The Bible-version step is a quick win if CSB is available (C1). Confidence: high.
- AI chat explaining the context of Matthew 18:6 (who the 'little ones' are) could relieve their fear (C1, C5). Confidence: high.
- Guided prayers of confession and assurance address C6 directly. Confidence: medium.

**Onboarding & chat: friction**

- If the chat leans into the millstone imagery without context, their fear spikes (C5). Confidence: medium.
- Embarrassing subject matter means they need reassurance of privacy before they type (C4). Confidence: low.

**Paywall & trial**

- A strong first answer about grace could prompt them to start the 7-day trial immediately (C5, C6). Confidence: medium.
- If they see paying as part of 'getting serious' about their faith, they may choose annual ($59.99) (C2). Confidence: low.
- Losing access mid-conversation about something this private would feel humiliating (C4). Confidence: low.

### Assumptions

- Gender not stated; kept neutral ('a guy friend' does not settle it).
- Age range assumed; not stated.
- Denomination not stated.
- Income unknown.

---

<a id="persona-051"></a>

## persona_051: The thirty-year-old who stopped chasing women and started praying, then met someone

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Grief & end of life, Sex & purity  
**Faith:** Committed believer, New or returning  
**Tags:** `struggle`, `renewed_faith`, `grief_aftermath`, `lust_and_recovery`, `new_relationship`, `committed_believer`

**Source:** [r/PrayerRequests post](https://www.reddit.com/r/PrayerRequests/comments/1w5xobw/), posted 2026-09-03 (en-US). US: strong signal (American church and dating idiom). State not recorded.

### Grounded facts

**Situation.** A man around 30 who grew up in church, stepped away at the end of his teens while still believing, and after his mother's death fell into a pattern of lust and casual sex. This summer he had an experience he can't fully explain that convinced him he can't change without God. Since then he has cut out what pulled him back, prays and reads the Bible daily, and asked God for someone who would help him grow. Days later he met a woman he likes for who she is, who also loves God. He asks for prayer for wisdom and peace either way.

**Emotional state.** Hopeful and anxious, newly tender. Grateful for the change in himself, and unsettled by feelings he isn't used to.

**Primary struggles**

- Years of casual hook-ups after losing his mother in his mid-20s
- Repeated failure to change on his own
- New anxiety and stress about a promising relationship he wants to get right
- Unresolved grief that he only recently recognised

**Cues from the post**

- C1: Grew up in church, left in his late teens but kept believing in God.
- C2: Lost his mother in his mid-20s and didn't realise how much it affected him.
- C3: Fell into lust and hook-ups, and couldn't change on his own.
- C4: Recently had an experience that led him to pray and read the Bible daily.
- C5: Met a woman he likes, who loves God, shortly after praying for one.
- C6: The new relationship gives him anxiety and stress he's never felt before.
- C7: Asks for prayer that God blesses it if it's from Him, or gives peace if not.

### Inferred profile

- **Life stage and identity.** Inferred: a single man around 30, recently recommitted to faith, working through belated grief (C2, C4). Earnest and newly self-aware (C3, C6). Assumed: employed, living independently.
- **Faith and AI stance.** Inferred: a returning believer in the 'honeymoon' phase of daily practice (C4). Assumed: open to an app that supports his new daily Bible and prayer habit.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Coming back to God?' or 'New in your faith walk?' fits his recent turning point (C4). Confidence: high.
- A 'dating God's way' angle speaks to his new relationship worries (C5, C6). Confidence: medium.

**Ad: friction**

- Shame-heavy purity messaging could pull him back into old guilt (C3). Confidence: low.
- Grief-focused ads may surprise him, though they touch something real (C2). Confidence: low.

**Onboarding & chat: resonates**

- A daily plan and reminders reinforce the reading and praying habit he just started (C4). Confidence: high.
- Struggle prompts for relationships, lust and anxiety are an exact fit (C3, C6). Confidence: high.
- AI chat for 'how do I take this relationship slowly with God at the centre?' (C5, C7). Confidence: medium.
- Guided prayers for discernment fit his request (C7). Confidence: medium.

**Onboarding & chat: friction**

- If the chat skips his grief, it may miss what drove the pattern; a gentle question about his mother could matter (C2). Confidence: low.
- Over-promising answers ('she's the one God sent') would be unwise; he asked for openness either way (C7). Confidence: medium.

**Paywall & trial**

- Highly motivated new user; likely to start the 7-day trial (C4). Confidence: high.
- May commit to annual ($59.99) as a sign of his new direction (C4). Confidence: low.
- Risk: if the new relationship ends badly, engagement may drop (C5, C6). Confidence: low.

### Assumptions

- Age given as a range only.
- The specific date and nature of his experience are not recorded.
- Gender inferred as likely male from context; not stated outright.
- Income assumed stable; not stated.

---

<a id="persona-052"></a>

## persona_052: The newlywed daughter who knows her pastor-dream father had an affair, and has to pretend she doesn't

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Family & parenting  
**Faith:** Wavering or doubting  
**Tags:** `faith_growth`, `parental_infidelity`, `family_secrets`, `forgiveness`, `newlywed`, `faith_wavering`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1u7qq78/), posted 2026-06-16 (en-US). US: weak signal (American idiom and church culture). Location not stated.

### Grounded facts

**Situation.** A recently married young woman raised by devout parents; her father once dreamed of becoming a pastor and carries old church hurt. After she left for college her parents grew apart. During her engagement and wedding, her father was having an affair with a much younger woman from his organisation. Her mother confided in her and is staying with him on condition he returns to God, while hiding it from the siblings. He refuses to see a pastor. She asks how to heal, how her family can heal, and how to see her dad without the montage.

**Emotional state.** Heartbroken and disoriented, replaying memories, angry at the lack of consequences, and asking how to even ask God for help.

**Primary struggles**

- Learning her father had a year-long affair with a much younger colleague, starting just before her wedding
- Keeping the secret from her siblings, and from her father, who doesn't know she knows
- Watching her mother stay, serve and suffer
- Not knowing how to begin forgiving him

**Cues from the post**

- C1: Raised in a Christian family; her father's dream was to become a pastor.
- C2: Her father had an affair with a much younger colleague that started just before her wedding.
- C3: Her mother told only her; she must pretend not to know around her father and siblings.
- C4: Her father has church hurt and refuses to talk to a pastor.
- C5: Says she knows we're told to forgive but has no idea how to begin.
- C6: Asks how to ask God for help.
- C7: Got engaged and married during this period.

### Inferred profile

- **Life stage and identity.** Inferred: a newly married woman in her 20s, recently out of college, very close to her father (C3, C7). The confidante in her family (C3). Assumed: lives some distance from her parents ('I visit home').
- **Faith and AI stance.** Inferred: a believer whose trust in faith-led authority has been shaken, but who still turns to God (C5, C6). Assumed: would use AI chat as a confidential place to vent and ask, since she can't tell anyone.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'How do you forgive someone who hasn't asked?' meets her exact question (C5). Confidence: high.
- 'When a parent breaks your trust' creative fits a less-covered angle of family pain (C2). Confidence: medium.

**Ad: friction**

- Happy-family devotional ads hurt right now (C3). Confidence: low.
- Ads featuring charismatic male leaders might recall her father's image-seeking (C2, C4). Confidence: low.

**Onboarding & chat: resonates**

- Struggle prompts for betrayal, family conflict and forgiveness are a match (C2, C5). Confidence: high.
- AI chat as the confidant she can't have, a place to say the secret out loud (C3). Confidence: high.
- A forgiveness reading plan gives her a structured start (C5). Confidence: medium.
- Guided prayers for her mother, and for herself, address C6. Confidence: medium.

**Onboarding & chat: friction**

- If the chat rushes her to forgive, she'll feel pushed past her grief (C5). Confidence: medium.
- Advice to confront her father or tell her siblings could clash with her mother's wishes; she needs options, not orders (C3). Confidence: medium.

**Paywall & trial**

- Likely to start the 7-day trial if the first conversation gives her relief (C3, C5). Confidence: medium.
- As a newlywed, monthly ($12.99) is plausible; annual depends on whether the app becomes a habit (C7). Confidence: low.

### Assumptions

- Age range assumed from college and marriage timeline; not stated.
- The colleague's age is generalised to 'much younger'.
- Denomination not stated.
- Income assumed moderate as a newlywed.

---

<a id="persona-053"></a>

## persona_053: The freshly deconstructed young adult who feels free but misses having a community

**Segment:** Sceptical / doubting  
**Struggle themes:** Loneliness & isolation, Family & parenting  
**Faith:** Deconstructing or left, Seeker or non-religious  
**Tags:** `sceptical`, `deconstruction`, `post_faith`, `family_tension`, `community_seeking`, `non_target`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1uzib0o/), posted 2026-07-18 (en-US). US: strong signal per the selection classifier; the post itself has no location detail. State not recorded.

### Grounded facts

**Situation.** Five months into deconstruction, this person told their parents. Their mother's first reaction was harsh, but she later softened and apologised. They now accept evolution and the possibility that nothing happens after death, and they feel unboxed from religious expectations. The one thing they miss is community, and they hope to find people like them.

**Emotional state.** Relieved and light: 'never been happier', 'so free'. A little wistful about community.

**Primary struggles**

- Telling their parents about deconstructing; their mother initially said they were listening to Satan
- Missing the community that religion provided
- Adjusting to new beliefs about evolution and death

**Cues from the post**

- C1: Told their parents about deconstructing; their mother first said they were listening to Satan, then apologised.
- C2: Says they've never been happier and feel free.
- C3: Felt boxed in by religious expectations.
- C4: Has come to accept evolution and that maybe nothing happens after death.
- C5: Misses religious community and hopes to meet like-minded people.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult, likely late teens or 20s, still closely tied to their parents (C1). Gender not stated. Optimistic and socially motivated (C5).
- **Faith and AI stance.** Inferred: post-faith and content with it (C2, C4). Assumed: uninterested in faith apps; any interest would be in community, not content.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Almost none. A 'community' hook might catch their eye until they see it is Bible-based (C5). Confidence: low.

**Ad: friction**

- Faith-app ads now read as part of the 'box' they've escaped (C3). Confidence: high.
- Afterlife-focused or 'are you ready?' creative is irrelevant to someone at peace with uncertainty (C4). Confidence: medium.

**Onboarding & chat: resonates**

- None meaningful; they are a non-target user (C2). Confidence: medium.

**Onboarding & chat: friction**

- Denomination and Bible-version steps confirm the app isn't for them (C4). Confidence: high.
- Any attempt to win them back would feel like their mother's first reaction (C1). Confidence: medium.

**Paywall & trial**

- Will not pay or start a trial (C2, C4). Confidence: high.
- Useful as a negative-targeting example: content audiences celebrating deconstruction are wasted acquisition spend (C2). Confidence: medium.

### Assumptions

- Age range assumed; not stated. The source filters excluded posts with minor signals.
- Gender not stated; kept neutral.
- Prior denomination not stated.
- Included as a non-target sceptic.

---

<a id="persona-054"></a>

## persona_054: The adult child praying over a father's spreading cancer while a sibling keeps asking him for money

**Segment:** Struggle-led  
**Struggle themes:** Grief & end of life, Family & parenting, Illness & caregiving  
**Faith:** Believer, practice unclear  
**Tags:** `struggle`, `parent_illness`, `cancer`, `sibling_conflict`, `past_grief`, `prayer_request`

**Source:** [r/PrayerRequests post](https://www.reddit.com/r/PrayerRequests/comments/1v0iako/), posted 2026-07-19 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** An adult whose father, in his 80s, has prostate cancer that has spread to bone and is starting a new treatment. The poster lost their mother to bone cancer as a young adult. A sister keeps asking their father for money, which adds stress. They ask for prayer.

**Emotional state.** Fearful and protective; old grief stirred up.

**Primary struggles**

- Their elderly father's prostate cancer has spread to bone
- He's starting a new treatment
- A sister who keeps asking their father for money
- Memories of losing their mother to bone cancer as a young adult

**Cues from the post**

- C1: Their father, in his 80s, has prostate cancer that has spread to bone.
- C2: He is starting a new treatment.
- C3: Their mother died of bone cancer when the poster was a young adult.
- C4: A sister keeps asking their father for money.
- C5: Asks for prayer.

### Inferred profile

- **Life stage and identity.** Inferred: an adult in their 40s to 60s, a protective caregiver figure (C1, C4). Gender not stated.
- **Faith and AI stance.** Inferred: turns to prayer communities in hard times (C5). Assumed: a believer, practice level unknown.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Praying for a parent with cancer?' meets C1. Confidence: high.
- 'Peace when fear comes back' fits the old grief in C3. Confidence: medium.

**Ad: friction**

- Guaranteed-healing promises would feel hollow after their mother's death (C3). Confidence: medium.

**Onboarding & chat: resonates**

- Prayers for healing and for strength during treatment (C1, C2, C5). Confidence: high.
- Struggle prompts for family conflict and fear apply (C3, C4). Confidence: medium.

**Onboarding & chat: friction**

- Long onboarding could feel like a delay before simply praying (C5). Confidence: medium.
- The chat should suggest an elder-care or financial adviser for the money pressure, not only prayer (C4). Confidence: low.

**Paywall & trial**

- Might try the 7-day trial for a daily prayer routine through treatment (C2). Confidence: low.
- More likely to stay on the free tier (C5). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- Ages of the poster at their mother's death and their father now are given as ranges.
- Denomination not stated.

---

<a id="persona-055"></a>

## persona_055: The husband the night before divorce court, hoping a marriage they've slowly rebuilt can still be saved

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `divorce_pending`, `mutual_harm`, `reconciliation_hope`, `surrender`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1y9ul9e/), posted 2026-12-01 (en-US). US: weak signal (American divorce court process). Location not stated.

### Grounded facts

**Situation.** A husband who has been with his wife for nearly 20 years. He says she was abusive in the first half of the marriage and he retaliated in the second. She filed for divorce in the spring. Since then they have grown closer and dated, but the first court date is tomorrow. He says he is growing with God and just hopes God's will is done.

**Emotional state.** Anxious, humbled and surrendered: 'I just hope God's will be done.'

**Primary struggles**

- His wife filed for divorce in the spring; the first court date is tomorrow
- A history of abuse: hers in the first half of the marriage, his retaliation in the second
- They've grown closer and even gone on dates since she filed
- Not knowing which way it will go

**Cues from the post**

- C1: Together with his wife for nearly 20 years.
- C2: Says she was abusive early on and he retaliated later.
- C3: She filed for divorce in the spring.
- C4: They have grown closer and dated since then.
- C5: Their first court date is tomorrow.
- C6: Is growing with God and hopes God's will is done.

### Inferred profile

- **Life stage and identity.** Inferred: a man in his 40s, long married, at a turning point (C1, C5).
- **Faith and AI stance.** Inferred: a believer whose faith is deepening through the crisis (C6). Assumed: open to daily devotional tools.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Praying for a marriage on the edge?' meets C3 and C5. Confidence: high.
- 'Your will, not mine' surrender messaging fits C6. Confidence: medium.

**Ad: friction**

- 'God will restore your marriage' guarantees conflict with his open-handed surrender (C6). Confidence: low.

**Onboarding & chat: resonates**

- A prayer for peace before court tomorrow is immediate value (C5). Confidence: high.
- AI chat on repentance, forgiveness and changed patterns addresses C2. Confidence: medium.

**Onboarding & chat: friction**

- Given mutual abuse, the chat should encourage a counsellor and safety for both, not romantic reconciliation alone (C2). Confidence: medium.

**Paywall & trial**

- Likely to start the 7-day trial tonight (C5, C6). Confidence: medium.
- Legal costs make annual ($59.99) more likely than weekly ($4.99) if he converts (C3). Confidence: low.

### Assumptions

- Age range assumed from a marriage of nearly 20 years.
- Children not mentioned.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.
- The abuse is described only in his summary; details not recorded.

---

<a id="persona-056"></a>

## persona_056: The church office worker losing her job, her paycheck and her footing

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Illness & caregiving, Money & work  
**Faith:** Committed believer  
**Tags:** `struggle`, `job_loss`, `chronic_pain`, `neurodivergence`, `housing_risk`, `committed_believer`

**Source:** [r/OpenChristian post](https://www.reddit.com/r/OpenChristian/comments/1x9j4q2/), posted 2026-10-19 (en-US). US: strong signal (US disability application process, US rent and public-housing waitlist). State not recorded.

### Grounded facts

**Situation.** A woman who worked for nine months in her church's office and has just been let go. Six months ago she moved into her own modest apartment with her cat. Keeping it for a year would move her up a public-housing waitlist. Chronic pain in her back, shoulders, wrists and legs rules out most jobs, office jobs are scarce, and her doctor dismisses her. Her parents are disabled too. She can't manage showers, laundry or groceries right now and is living on her last paychecks and friends' kindness. She asks for advice and prayer.

**Emotional state.** Terrified and ashamed: calls herself a 'lazy leech' for relying on friends. Still wants to trust God's plan.

**Primary struggles**

- Being let go from a church office job she loved
- Undiagnosed chronic pain that limits most available work
- A doctor who won't support a disability application
- Risk of losing an apartment she needs to keep for a year to reach the top of a public-housing waitlist
- Being autistic with ADHD, and struggling with self-care tasks

**Cues from the post**

- C1: Has been let go from a church office job she loved.
- C2: Has undiagnosed chronic pain that limits physical work.
- C3: Her doctor won't help her apply for disability.
- C4: Keeping her apartment for a year would get her to the top of a public-housing waitlist.
- C5: Is AuDHD (autistic and ADHD) and currently can't manage basic self-care.
- C6: Wants to trust God's plan but doesn't understand why the job was taken away.
- C7: Feels like a 'lazy leech' for relying on friends; asks for prayer.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her 20s, recently independent, living alone with a cat (C4). Neurodivergent and chronically ill, with no family safety net (C2, C5). Gender inferred from her describing her doctor as misogynistic toward her.
- **Faith and AI stance.** Inferred: a committed believer who saw her job as God's gift and is struggling to understand its loss (C1, C6). Assumed: open to app-based prayer and comfort, since a church community is hard to access now that she's left the office.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'When God's plan doesn't make sense' fits her question about the lost job (C6). Confidence: high.
- 'You're not a burden' messaging meets her shame directly (C7). Confidence: medium.

**Ad: friction**

- Hustle or productivity-coded faith content would feel crushing (C2, C5). Confidence: medium.
- Prosperity framing ('God will provide abundance') could feel hollow given her finances (C4). Confidence: medium.

**Onboarding & chat: resonates**

- Prayer features are an immediate fit: she explicitly asks for prayer (C7). Confidence: high.
- Short daily verses work better than long reading plans for someone struggling with self-care (C5). Confidence: medium.
- AI chat could help her plan practical steps (work-from-home options, disability advocates) alongside Scripture (C3, C4). Confidence: medium.

**Onboarding & chat: friction**

- A long onboarding is a big ask for someone at an all-time low (C5). Confidence: medium.
- Signs of a mental-health low (no showers, can't do chores) warrant gentle pointers to care (C5). Confidence: medium.

**Paywall & trial**

- Will not pay; she is living on her last paychecks with $1,100 rent (C4). Confidence: high.
- A trial charge could be genuinely harmful; she'll avoid it (C4). Confidence: high.
- A soft paywall blocking prayer would feel like rejection on top of rejection (C1, C7). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- The church and its location are not recorded.
- The rental arrangement is described only generally.
- Assumed no immediate safety risk; distress is high but no self-harm is mentioned.

---

<a id="persona-057"></a>

## persona_057: The on-and-off Christian who dreamed of a peaceful stranger and wonders if it was a sign

**Segment:** Faith growth  
**Struggle themes:** Sex & purity, Doubt & big questions  
**Faith:** New or returning, Wavering or doubting  
**Tags:** `faith_growth`, `dreams_and_signs`, `lust_struggle`, `inconsistent_faith`, `seeking_meaning`, `returning_believer`

**Source:** [r/Christianity post](https://www.reddit.com/r/Christianity/comments/1spjdl7/), posted 2026-04-19 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A Christian who admits their faith is inconsistent and who struggles with lust. They dreamed of a man with an unusual name who gave them a deep sense of peace; afterwards they discovered there is a saint by that name. They ask whether it might be a message.

**Emotional state.** Curious, hopeful and a little unsettled.

**Primary struggles**

- Being an inconsistent Christian
- Struggling with lust
- A dream of a man who gave them peace, then learning a saint shares his name
- Not knowing whether it's a message

**Cues from the post**

- C1: Describes themself as an inconsistent Christian.
- C2: Struggles with lust.
- C3: Dreamed of a man who gave them peace.
- C4: Later found there is a saint with the same name.
- C5: Asks if the dream is a message.

### Inferred profile

- **Life stage and identity.** Inferred: likely a younger adult, spiritually curious (C1, C5). Gender not stated.
- **Faith and AI stance.** Inferred: open to signs and experiences, wanting to return to consistency (C1, C5). Assumed: would ask an AI about dreams quickly and casually.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Is God trying to tell you something?' hooks hit C5. Confidence: high.
- 'Restart your faith' content fits C1. Confidence: medium.

**Ad: friction**

- Heavy shame language about lust could push them away (C2). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat on dreams in Scripture and discernment fits C3 to C5. Confidence: high.
- A consistency-building daily plan and streak widget fit C1. Confidence: medium.
- A lust struggle prompt (C2). Confidence: medium.

**Onboarding & chat: friction**

- If the AI declares the dream definitely is or isn't from God, it oversteps; balanced discernment works better (C5). Confidence: medium.

**Paywall & trial**

- Curiosity could carry them into the 7-day trial (C5). Confidence: medium.
- Inconsistent habits make cancelling before conversion likely (C1). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- The name in the dream is not recorded.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.

---

<a id="persona-058"></a>

## persona_058: The church workers' son who can't believe anymore and is scared of the nothing after

**Segment:** Sceptical / doubting  
**Struggle themes:** Grief & end of life, Politics & culture  
**Faith:** Deconstructing or left, Tradition: Lutheran  
**Tags:** `sceptical`, `deconstruction`, `lutheran_upbringing`, `fear_of_death`, `politics_and_faith`, `young_adult`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1qahz1y/), posted 2026-01-12 (en-US). US: strong signal (US politics, Lutheran schooling). State not recorded.

### Grounded facts

**Situation.** A young man in his early 20s raised Lutheran by two church workers, baptised as an infant, and educated in Lutheran schools through high school. College brought doubts, but the past year changed everything: he feels much of Christianity has aligned itself with political extremism. Questioning hell unravelled most other beliefs. He still finds a Creator plausible and still prays for clarity, but fears death means nothing, or hell. He asks for advice.

**Emotional state.** Unsettled and apologetic, self-deprecating ('young kid like me'), and genuinely afraid of death.

**Primary struggles**

- Losing belief in most of what he was taught, starting with hell
- Alienation from Christians around him over politics
- Fear that there is nothing after death, or that unbelief leads to hell
- Wariness of a 'spiritual but not religious' label that feels too convenient

**Cues from the post**

- C1: Raised Lutheran; both parents were church workers; Lutheran schooling through high school.
- C2: Says many Christians around him are politically extreme, and he wants no part of it.
- C3: Started deconstructing by questioning hell.
- C4: Can accept a Creator or divine spirit but not much more.
- C5: Still prays to God for clarity and notices small possible 'signs'.
- C6: Is afraid of there being nothing after death, or of going to hell for not believing.

### Inferred profile

- **Life stage and identity.** Inferred: a man in his early 20s, recently out of college or finishing, from a deeply churched family (C1). Thoughtful and self-deprecating (C6).
- **Faith and AI stance.** Inferred: in active deconstruction, but still praying, and nearer a deist position (C4, C5). Assumed: would use AI to explore questions without disappointing his church-worker parents.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Questions about hell?' or 'What if you're not sure anymore?' meets his starting point (C3, C6). Confidence: low.

**Ad: friction**

- Any politically coded Christian creative confirms why he left (C2). Confidence: high.
- Fear-based salvation ads intensify his anxiety (C6). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat that lays out different Christian views on hell and the afterlife without pressure might help him (C3, C6). Confidence: low.
- A doubt struggle prompt validates where he is (C3). Confidence: low.

**Onboarding & chat: friction**

- Picking 'Lutheran' would feel like going backwards; he needs an 'exploring' option (C1, C4). Confidence: medium.
- If the chat pushes him to recommit, he leaves (C2). Confidence: medium.

**Paywall & trial**

- Unlikely to pay while still deciding what he believes (C4). Confidence: high.
- A paywall early in the experience confirms his sense that organised religion wants something from him (C2). Confidence: low.

### Assumptions

- Age given as a range only.
- Income assumed limited (early career or student).
- Political specifics in the post are summarised, not reproduced.
- Location not recorded.

---

<a id="persona-059"></a>

## persona_059: The parent whose two kids were hospitalised months apart, holding the whole family together in prayer

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Family & parenting, Illness & caregiving, Money & work  
**Faith:** Believer, practice unclear  
**Tags:** `struggle`, `child_mental_health`, `family_crisis`, `financial_stress`, `spiritual_warfare`, `prayer_request`

**Source:** [r/PrayerRequests post](https://www.reddit.com/r/PrayerRequests/comments/1v070dw/), posted 2026-07-18 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A parent whose daughter has just been admitted to a psychiatric facility; their son was admitted a few months earlier. Their boyfriend is struggling after a death connected to his job, a broken ankle and questions about his worth and purpose. Their mother is older, in declining health and unable to find work. Money is tight, and they hope to find a house where the kids can get more support. They see it as a spiritual attack and ask for prayer for the family and their finances.

**Emotional state.** Overwhelmed and worn down ('it goes on'), but reaching out in faith.

**Primary struggles**

- Their daughter was just admitted to a psychiatric facility, months after their son was
- A partner struggling after a death at work, a broken ankle and doubts about his worth
- An older mother whose health is declining and who can't find work
- Money worries and the hope of moving to a house with more resources for the kids

**Cues from the post**

- C1: Their daughter was just admitted to a psychiatric facility.
- C2: Their son was admitted a few months before.
- C3: Their boyfriend is struggling after a death at work, a broken ankle and doubts about his purpose.
- C4: Their mother is older, in declining health and can't find a job.
- C5: Asks for prayer for finances and for a house with more resources for the kids.
- C6: Frames the hardship as a spiritual attack ('satan').

### Inferred profile

- **Life stage and identity.** Inferred: a parent, probably in their 30s or 40s, carrying children, partner and an ageing mother at once (C1 to C4). Gender not stated.
- **Faith and AI stance.** Inferred: a believer who uses spiritual-warfare language and leans on others' prayers (C5, C6). Assumed: would reach for a phone app in short, stressed moments, not long study sessions.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'When everything hits at once, you don't have to pray alone' meets C1 to C4. Confidence: high.
- 'Praying for your child's mental health' fits C1 and C2. Confidence: medium.
- Spiritual-armour language (Ephesians 6) matches how they frame it (C6). Confidence: medium.

**Ad: friction**

- Prosperity-style 'claim your breakthrough' creative could appeal briefly but disappoint given real money stress (C5). Confidence: low.

**Onboarding & chat: resonates**

- Ready-made prayers for children, a partner, an ageing parent and finances cover every item they listed (C1, C3, C4, C5). Confidence: high.
- Struggle prompts for family, anxiety and finances apply (C1, C5). Confidence: high.
- A daily verse widget gives a small anchor in a chaotic week (C6). Confidence: medium.

**Onboarding & chat: friction**

- A ~20-step onboarding is a lot for someone this stretched; quick access to prayer matters (C1, C4). Confidence: medium.
- The chat should encourage family support from the children's care teams alongside prayer, and keep 988 visible and free (C1, C2). Confidence: medium.

**Paywall & trial**

- Tight finances make the free tier most likely (C5). Confidence: high.
- A soft paywall in front of prayers would feel like being charged for help (C5). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- The children's ages are not stated.
- Denomination not stated.

---

<a id="persona-060"></a>

## persona_060: The baptised pluralist asking what to call a faith that outgrew orthodoxy

**Segment:** Sceptical / doubting  
**Struggle themes:** Doubt & big questions  
**Faith:** Committed believer, Wavering or doubting, Tradition: Progressive Christian  
**Tags:** `sceptical`, `religious_pluralism`, `progressive_christianity`, `church_member`, `theology_curious`, `faith_reframing`

**Source:** [r/OpenChristian post](https://www.reddit.com/r/OpenChristian/comments/1xz5lqn/), posted 2026-11-18 (en-US). US: weak signal (American idiom; church-community context). Location not stated.

### Grounded facts

**Situation.** A baptised church member who still feels connected to Christianity but has moved toward pluralism. They see God as present throughout creation, Jesus as the Son of God but not the only path, heaven and hell as metaphors for human experience, and sin as harm done to others. They are open to reincarnation and comfortable with mystery. After discussions at church, they ask what to call their beliefs and whether others share them.

**Emotional state.** Calm, curious and organised. More intellectual exploration than distress.

**Primary struggles**

- Beliefs that no longer fit traditional Christian theology
- Discomfort with the idea that only Christians are saved
- Wanting a name for their theology and others who share it
- No answer for suffering caused by death, disease and grief

**Cues from the post**

- C1: Is baptised and still part of a church community.
- C2: Believes in one God revealed through many paths, including other spiritual teachers.
- C3: Struggles with the belief that people must accept Jesus to be saved.
- C4: Sees heaven and hell as metaphors for human experience.
- C5: Is open to reincarnation and admits not knowing what happens after death.
- C6: Asks what to call their theology and whether others share it.
- C7: Laid out their beliefs in organised sections with headings.

### Inferred profile

- **Life stage and identity.** Inferred: an adult, age and gender not stated, who is engaged in church discussion groups (C1). Systematic thinker (C7).
- **Faith and AI stance.** Inferred: a progressive, pluralist Christian, connected but beyond orthodoxy (C2, C3). Assumed: would enjoy AI as a conversation partner on comparative religion.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Explore big questions about God' or comparative-wisdom angles fit their curiosity (C2, C6). Confidence: low.

**Ad: friction**

- Exclusivist 'the only way' messaging conflicts with their core belief (C3). Confidence: high.
- Literal heaven-and-hell creative feels outdated to them (C4). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat to map their beliefs onto theological traditions (Christian universalism, panentheism, perennial philosophy) answers their exact question (C6). Confidence: medium.
- Reading plans on Jesus's teachings about love and justice match their emphasis (C2). Confidence: low.

**Onboarding & chat: friction**

- The denomination step may not have a fitting label; they'd pick 'other' or skip (C6). Confidence: medium.
- If the AI corrects their views toward orthodoxy, they'll disengage (C3, C4). Confidence: medium.

**Paywall & trial**

- Might try the 7-day trial out of intellectual curiosity, but cancels if answers default to orthodoxy (C3, C6). Confidence: low.
- Low likelihood of paying; they're settled in a church community already (C1). Confidence: medium.

### Assumptions

- Age and gender not stated; kept neutral.
- Denomination of their church not stated.
- Income unknown.
- Spiritual teachers they name from other religions are summarised generally.

---

<a id="persona-061"></a>

## persona_061: The wife whose husband now says he was never Christian and wants a life without check-ins

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Mental health, Illness & caregiving  
**Faith:** Committed believer  
**Tags:** `struggle`, `spouse_identity_crisis`, `faith_divide`, `marriage_strain`, `mental_health`, `committed_believer`

**Source:** [r/Marriage post](https://www.reddit.com/r/Marriage/comments/1r6rdca/), posted 2026-02-17 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A married woman whose husband is in therapy and on medication and going through an identity crisis. He now says he was never really a Christian and wants to live as an 'adventurer' without checking in with her. In arguments he brings up her abusive mother. She has had a nervous breakdown. He will only accept a counsellor he chooses.

**Emotional state.** Overwhelmed and destabilised.

**Primary struggles**

- A husband in an identity crisis who says he was never really Christian
- His wish to live as an 'adventurer' without checking in
- Him bringing up her abusive mother in arguments
- Her own nervous breakdown

**Cues from the post**

- C1: Her husband is in therapy and on medication.
- C2: He says he was never really a Christian.
- C3: He wants to live without checking in with her.
- C4: He brings up her abusive mother in arguments.
- C5: She had a nervous breakdown.
- C6: He will only see a counsellor he chooses.

### Inferred profile

- **Life stage and identity.** Inferred: a married woman, probably in her 30s, with a painful family history (C4, C5).
- **Faith and AI stance.** Inferred: a believer facing a spouse leaving the faith (C2). Assumed: would look for prayers and Scripture for an unequally yoked marriage.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'When your spouse walks away from faith' fits C2. Confidence: high.

**Ad: friction**

- 'Just pray harder for your marriage' would feel dismissive of her breakdown (C5). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for marriage and a spouse's faith apply (C2, C3). Confidence: high.
- AI chat on 1 Corinthians 7 and living with an unbelieving spouse fits C2. Confidence: medium.

**Onboarding & chat: friction**

- After a breakdown, the chat should encourage her own counsellor and keep crisis lines like 988 free (C5). Confidence: high.

**Paywall & trial**

- Might try the 7-day trial for steady support (C5). Confidence: low.
- Unlikely to commit while life is this unstable (C3, C5). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- Children not mentioned.
- Denomination not stated.
- No self-harm stated.

---

<a id="persona-062"></a>

## persona_062: The former child worship leader who wants to start over with God from zero

**Segment:** Faith growth  
**Struggle themes:** Church hurt  
**Faith:** New or returning, Wavering or doubting  
**Tags:** `faith_growth`, `spiritual_return`, `church_hurt`, `performative_faith`, `trust_issues`, `faith_wavering`

**Source:** [r/OpenChristian post](https://www.reddit.com/r/OpenChristian/comments/1thlnof/), posted 2026-05-19 (en-US). US: weak signal (American Christian schooling and church culture). Location not stated.

### Grounded facts

**Situation.** Raised entirely inside Christian schools and communities, this person sang in children's church, led worship and joined mission groups as a young child, but felt it was a show, and was troubled by hypocrisy and judgement of gay people. In their teens they moved in with another parent and stopped; they felt free but lost. They've always believed in a higher power, have many questions for God, and ask where others would start if beginning again.

**Emotional state.** Tentative, vulnerable and hopeful. 'I need him more than ever', but unsure where to begin.

**Primary struggles**

- Not knowing how to talk to God after years away
- Feeling unworthy and lost
- A childhood of performing faith (leading worship, being called 'anointed') without believing it
- Distrust of men, which makes trusting God as 'Father' feel scary

**Cues from the post**

- C1: Grew up entirely in Christian schools and communities; led worship as a child.
- C2: Was told they were 'anointed' while praying without really believing.
- C3: Was troubled by hypocrisy and judgement of LGBTQ+ people.
- C4: Doesn't know how to talk to God anymore and feels unworthy.
- C5: Has built up a distrust of men, which makes trusting God scary.
- C6: Asks where to start if beginning the journey with God over.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult, years past high school, now living apart from the church world they grew up in (C1). Gender not stated. Reflective and honest about past performance (C2).
- **Faith and AI stance.** Inferred: spiritual and drawn to God, but allergic to performance and judgement (C3, C4). Assumed: a private app fits someone who wants to start over without an audience.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Start over with God, no performance required' meets their exact request (C2, C6). Confidence: high.
- 'Questions you've never asked God out loud' matches their pile of questions (C4). Confidence: medium.

**Ad: friction**

- Worship-night or stadium-praise creative recalls performative faith (C1, C2). Confidence: medium.
- Heavy 'Father God' imagery could feel loaded given their distrust of men (C5). Confidence: low.

**Onboarding & chat: resonates**

- A beginner's plan on how to pray simply directly answers 'I don't know how to talk to him' (C4, C6). Confidence: high.
- AI chat gives them a place to ask the 'ridiculous' questions privately (C4). Confidence: high.
- Struggle prompts for church hurt and doubt let them name where they are (C2, C3). Confidence: medium.

**Onboarding & chat: friction**

- The denomination step may stall them; 'starting over / not sure' is the right option (C1, C6). Confidence: medium.
- Answers that condemn LGBTQ+ people would replay why they left (C3). Confidence: medium.

**Paywall & trial**

- Motivated to begin again; a 7-day trial is plausible after a gentle first session (C6). Confidence: medium.
- Will hesitate if paying feels like 'performing' commitment again (C2). Confidence: low.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- Income unknown.
- Denomination of their upbringing not named.

---

<a id="persona-063"></a>

## persona_063: The divinity-school dropout near forty who lost the 'calling' and the community

**Segment:** Sceptical / doubting  
**Struggle themes:** Mental health, Loneliness & isolation  
**Faith:** Deconstructing or left  
**Tags:** `sceptical`, `deconstruction`, `loneliness`, `midlife`, `loss_of_purpose`, `former_seminarian`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1rvo23i/), posted 2026-03-16 (en-US). US: strong signal (US politics and pandemic-era church context). State not recorded.

### Grounded facts

**Situation.** A man approaching 40, raised in a Methodist-related denomination, who moved far from home after college to pursue a divinity degree as his 'calling'. He dropped out, married, and has spent 11 years in a job that's a groove but not a good one. He and his wife stopped attending church in 2020, put off by the American church's politics. He still holds to 'love your neighbour', joined a weekly meditation group, but feels purposeless and isolated.

**Emotional state.** Empty and stuck, but warm and appreciative of his wife. Fleeting positive moments that don't last.

**Primary struggles**

- Feeling the last 30 years were 'thrown out' after leaving the faith
- Loneliness: no family nearby and only a few friends
- Loss of purpose after realising his 'calling' wasn't real
- End-of-workday dread and becoming a recluse

**Cues from the post**

- C1: Pursued a divinity degree as his 'calling' and later dropped out.
- C2: Stopped going to church in 2020 because of the American church's politics and selfishness.
- C3: Still holds to 'love your neighbour' and standing up for others.
- C4: Has no family nearby and only two or three friends; finds adult male friendship nearly impossible.
- C5: Joined a weekly meditation group that helps.
- C6: Feels empty, without community or purpose, as he approaches 40.
- C7: His wife is supportive and they're working through it together.

### Inferred profile

- **Life stage and identity.** Inferred: a married man in his late 30s, no children, steady job, living far from family (C4, C6). Formerly outgoing, now reclusive (C4). Theologically trained (C1).
- **Faith and AI stance.** Inferred: post-church, ethically still shaped by Jesus's teaching (C2, C3). Open to contemplative practice, via meditation (C5). Assumed: sceptical of faith products, but could value a reflective tool.

### Bible Chat funnel hypotheses

**Ad: resonates**

- A contemplative, non-dogmatic angle ('Quiet reflection on Jesus's teachings, no church required') might fit his meditation habit and his ethics (C3, C5). Confidence: low.

**Ad: friction**

- Calling or purpose-driven messaging ('Discover God's plan for you') reopens the wound (C1, C6). Confidence: high.
- Politically coded Christianity is exactly what drove him out (C2). Confidence: high.

**Onboarding & chat: resonates**

- If he engaged, it would be to reflect on the Sermon on the Mount ethics he still holds (C3). Confidence: low.

**Onboarding & chat: friction**

- The denomination step pulls him back into identity questions he's done with (C2). Confidence: medium.
- AI answers about 'God's purpose for you' would land badly (C1, C6). Confidence: medium.
- His loneliness and dread suggest the app should point to human connection and counselling, not only content (C4, C6). Confidence: low.

**Paywall & trial**

- Very unlikely to pay for a Bible app; he spends his reflective energy on a meditation group (C5). Confidence: high.
- A paywall reinforces his view of the church as transactional (C2). Confidence: low.

### Assumptions

- Age range assumed from 'closer to 40'; not stated exactly.
- City and school are not recorded.
- Income assumed stable from 11 years in the same job.
- No indication of self-harm; 'clock almost up' is read as existential reflection.

---

<a id="persona-064"></a>

## persona_064: The saver divorcing a spender and trying to protect their credit

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Money & work  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `divorce`, `financial_betrayal`, `debt`, `legal_uncertainty`, `faith_adjacent`

**Source:** [r/Divorce post](https://www.reddit.com/r/Divorce/comments/1ybj4ig/), posted 2026-12-03 (en-US). US South (state stated in the post; recorded as region only).

### Grounded facts

**Situation.** Married eight years, this person has always been the saver while their spouse's income nearly tripled, along with the spending. New information shows serious debt, the spouse made undisclosed loans and gifts, and late mortgage payments are hurting their credit. They're divorcing, trying to sell the house in a slow market, considering sharing an apartment for a year, and wondering about temporary spousal support. They're also praying their old car lasts.

**Emotional state.** Frustrated, angry and trying to stay practical. Distrustful of their spouse; looking for free, real advice.

**Primary struggles**

- Discovering over $70k of debt beyond the mortgage
- A spouse whose income rose sharply but who spends, lends and gifts money without telling them
- Late payments damaging their credit
- Uncertainty about spousal support and the slow sale of their house

**Cues from the post**

- C1: Married eight years; their spouse's salary rose from about $60k to $175k.
- C2: Found over $70k of debt, not counting the house.
- C3: Their spouse gave undisclosed loans and gifts to others while claiming financial strain.
- C4: Late mortgage and other payments are damaging their credit.
- C5: Wants temporary spousal support for a few years.
- C6: Asks specifically for free advice and resources.
- C7: Mentions praying their aging car lasts.

### Inferred profile

- **Life stage and identity.** Inferred: an adult in their 30s or 40s, employed with a smaller salary than their spouse, a disciplined saver (C1, C5). Gender not stated. Practical and detail-oriented (C2, C4).
- **Faith and AI stance.** Inferred: faith shows only in passing, through prayer and idiom (C7). Assumed: uses tools for practical problems; would want concrete legal and financial direction from any app.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Peace in the middle of a financial mess' might catch someone praying their car survives (C4, C7). Confidence: low.

**Ad: friction**

- Any paid-app ad feels tone-deaf to someone asking for free advice amid debt (C2, C6). Confidence: high.
- Marriage-restoration creative is irrelevant at this stage (C5). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for divorce, money and trust apply (C2, C3). Confidence: medium.
- A Proverbs-based money-wisdom plan could appeal to a lifelong saver (C1). Confidence: low.

**Onboarding & chat: friction**

- They need lawyers and financial advisers; an AI that dispenses legal advice would be risky, and one that offers only verses would be useless (C5, C6). Confidence: medium.
- The ~20-step onboarding is a big ask from someone wanting quick, practical answers (C6). Confidence: medium.

**Paywall & trial**

- Firmly free-tier: actively protecting their credit and looking for free help (C4, C6). Confidence: high.
- Would cancel any trial before it charges (C4). Confidence: medium.

### Assumptions

- Gender not stated; kept neutral.
- Age range assumed from eight years of marriage and career stage.
- State is recorded only as a census region.
- Faith practice beyond prayer is not described.

---

<a id="persona-065"></a>

## persona_065: The bi believer, once shamed by her church, praying for healing and a community that will love her

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Family & parenting, Church hurt, LGBTQ & identity  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `lgbtq_christian`, `church_hurt`, `childhood_trauma`, `engaged`, `committed_believer`

**Source:** [r/Christianity post](https://www.reddit.com/r/Christianity/comments/1q1v5nd/), posted 2026-01-02 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A woman in her mid-20s who is bisexual or pansexual and engaged to a man. She was sexually abused as a child. As a teen her church shamed her for dating a girl; she left in her mid-teens and came back in her late teens. She loves Jesus and asks for prayer for healing and for a loving community.

**Emotional state.** Tender and hopeful; loves Jesus.

**Primary struggles**

- Childhood sexual abuse she is still healing from
- Being shamed by her church as a teen for dating a girl
- Leaving church as a teen and returning later
- Wanting a loving faith community

**Cues from the post**

- C1: Mid-20s, bi/pan, engaged to a man.
- C2: Was sexually abused as a child.
- C3: Her church shamed her as a teen for dating a girl.
- C4: Left church in her mid-teens and returned a few years later.
- C5: Loves Jesus.
- C6: Asks for prayer for healing and a loving community.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her mid-20s planning a wedding, carrying old church hurt (C1, C3).
- **Faith and AI stance.** Inferred: a sincere believer wary of judgement (C3, C5). Assumed: values a private space to pray without being judged.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'You're loved, exactly as you are' messaging meets C3 and C5. Confidence: high.
- 'Healing from church hurt' fits C4. Confidence: medium.

**Ad: friction**

- Any sign the app condemns LGBTQ people would end it (C1, C3). Confidence: high.

**Onboarding & chat: resonates**

- Healing and church-hurt struggle prompts fit (C2, C3). Confidence: high.
- Prayers for healing and finding community answer C6. Confidence: high.

**Onboarding & chat: friction**

- If the AI raises her sexuality as sin unprompted, she'd leave (C3). Confidence: medium.
- For the abuse history, the chat should suggest trauma-informed counselling and resources like RAINN (C2). Confidence: medium.

**Paywall & trial**

- Could start the 7-day trial if the tone feels safe (C5). Confidence: medium.
- Wedding costs make the free tier more likely long-term (C1). Confidence: low.

### Assumptions

- Age given as a range only.
- Details of the abuse are not recorded.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.
- Denomination not stated.

---

<a id="persona-066"></a>

## persona_066: The queer, autistic believer of colour asking where God is in the news

**Segment:** Struggle-led  
**Struggle themes:** Abuse & safety, Doubt & big questions, LGBTQ & identity, Politics & culture  
**Faith:** Committed believer  
**Tags:** `struggle`, `fear_for_safety`, `social_justice`, `theodicy`, `lgbtq`, `committed_believer`

**Source:** [r/OpenChristian post](https://www.reddit.com/r/OpenChristian/comments/1qe5ofg/), posted 2026-01-16 (en-US). US: strong signal (US federal immigration enforcement; identifies as an American). State not recorded.

### Grounded facts

**Situation.** An American who is autistic, queer and a person of colour, and who has been watching videos of immigration enforcement detaining and harming people, including citizens. They are afraid for their own safety and future, don't want to live looking over their shoulder, and ask how a good God can sit back while people suffer. They want to know how others cope.

**Emotional state.** Frightened and exhausted, asking openly whether anyone else feels the same.

**Primary struggles**

- Fear for their own safety after seeing videos of immigration enforcement harming people, including US citizens
- Anguish about why God doesn't stop injustice
- Feeling that God is far away rather than present
- Anxiety about their own adulthood and future

**Cues from the post**

- C1: Has been watching distressing videos of immigration enforcement harming people.
- C2: Is autistic, queer and a person of colour, and is afraid for their safety.
- C3: Asks where God is and why He doesn't stop the 'bad guys'.
- C4: Feels God is far away rather than with us.
- C5: Asks how others cope and whether anyone else is afraid.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult, worried about 'my adulthood', who belongs to several targeted groups (C2). Gender not stated. Consumes a lot of news video online (C1).
- **Faith and AI stance.** Inferred: a believer whose faith is strained by injustice (C3, C4). Assumed: open to an app that takes justice seriously, and wary of one that seems politically aligned with power.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Where is God when the world is unjust?' meets their core question (C3). Confidence: medium.
- Ads featuring the prophets' and Jesus's concern for the oppressed would feel affirming (C3, C5). Confidence: medium.

**Ad: friction**

- Any patriotic or nationalist-coded Christian imagery will feel threatening (C2). Confidence: high.
- 'Just trust God' messaging could feel dismissive of real danger (C1, C3). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for anxiety, injustice and fear apply directly (C1, C2). Confidence: high.
- Lament psalms and prayers for the oppressed in daily plans fit their emotional state (C3, C4). Confidence: medium.
- AI chat to ask theodicy questions privately (C3). Confidence: medium.

**Onboarding & chat: friction**

- An AI that sounds politically one-sided toward enforcement would break trust instantly (C1, C2). Confidence: high.
- Heavy news doomscrolling suggests the app should encourage rest and safety planning, not more fear (C1). Confidence: low.

**Paywall & trial**

- A young adult under stress; likely a free-tier user (C2). Confidence: medium.
- A trial is possible if the app clearly speaks to justice and safety, but conversion is uncertain (C3). Confidence: low.

### Assumptions

- Age range assumed (young adult); not stated.
- Gender not stated; kept neutral.
- Political specifics are summarised, not reproduced.
- Denomination not stated.

---

<a id="persona-067"></a>

## persona_067: The wife who now believes more than her husband, praying to save a marriage strained by porn and anger

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Mental health, Sex & purity  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `marriage`, `sexual_anxiety`, `pornography_in_marriage`, `spouse_anger`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1xyaztp/), posted 2026-11-17 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** Married two and a half years after eight together. When they met, he was being baptised and she wasn't a Christian; now she is the believer and he has drifted since the pandemic. She struggles with anxiety around sex and initiating it. She discovered he watches porn, including while she is home, and he tied stopping to her initiating more. He has anger issues. She's twice said she wants to leave, regrets her words, and asks what to pray and do to save the marriage.

**Emotional state.** Guilty, conflicted and loving. Takes on most of the blame, but is hurt and unsure she can trust him.

**Primary struggles**

- Anxiety around initiating sex, which she blames herself for
- Her husband's porn use, which he says he'd stop if she initiated more
- His anger and emotional unavailability
- Having told him twice she wanted to leave, and regretting calling him a 'monster'

**Cues from the post**

- C1: Has anxiety around sex and initiating it, and blames herself.
- C2: Found out her husband watches porn, including while she is home.
- C3: He said he'd stop if she initiated more.
- C4: Says he has anger issues and is emotionally unavailable.
- C5: Became a Christian after they met; he has 'fallen off' since the pandemic.
- C6: Asks what she should be praying and doing to save the marriage.
- C7: Has no one else to talk to about this.

### Inferred profile

- **Life stage and identity.** Inferred: a married woman in her 20s or early 30s, together with her husband since young adulthood (C1, C5). Self-blaming and conflict-weary (C1, C4). Isolated with this problem (C7).
- **Faith and AI stance.** Inferred: a relatively new but committed believer, now the spiritual one in the marriage (C5, C6). Assumed: would use AI chat as the confidant she lacks.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'What should I pray for my marriage?' is almost her literal question (C6). Confidence: high.
- 'No one to talk to about it?' private-chat framing fits C7. Confidence: medium.

**Ad: friction**

- Ads implying wives should meet every sexual demand would reinforce her self-blame (C1, C3). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for marriage, porn in a marriage and anxiety fit (C1, C2). Confidence: high.
- Guided prayers for a spouse and for intimacy give her the 'what to pray' she asked for (C6). Confidence: high.
- Private AI chat is where she'd say what she can't tell anyone (C7). Confidence: high.

**Onboarding & chat: friction**

- If the chat accepts his framing that her initiating is the fix, it misplaces responsibility; it should name his choices and suggest counselling (C3, C4). Confidence: medium.
- Her anxiety around sex may deserve professional support, which the chat should mention gently (C1). Confidence: low.

**Paywall & trial**

- Likely to start a 7-day trial in the middle of a crisis weekend (C6, C7). Confidence: medium.
- Converts to monthly ($12.99) if the prayers and chat become a daily support (C6). Confidence: low.

### Assumptions

- Age range assumed; not stated.
- Denomination not stated.
- Household income not stated.
- No indication of physical abuse; 'anger issues' is her description.

---

<a id="persona-068"></a>

## persona_068: The believer who stopped calling themself a Christian to be honest about lukewarmness

**Segment:** Sceptical / doubting  
**Struggle themes:** Doubt & big questions  
**Faith:** Wavering or doubting  
**Tags:** `sceptical`, `identity_reframing`, `lukewarmness`, `philosophical`, `honesty`, `young_adult`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1xlu0wn/), posted 2026-11-02 (en-US). US: strong signal (refers to American religious norms). State not recorded.

### Grounded facts

**Situation.** A young believer who has stopped calling themself a Christian, laying out seven numbered reasons: an inability to feel the reverence God deserves, fear of being lukewarm in the sense of Revelation 3:16, the gap between deep commitment and modern casual religion, the term 'Christian' having lost its meaning, a fumbled attempt to share the gospel, doubts about where their convictions come from, and wanting beliefs that are their own. They still consider themself a believer, maybe.

**Emotional state.** Calm and methodical, not seeking pity. Still figuring out what they're figuring out.

**Primary struggles**

- Can't force the reverence they believe God deserves
- Feeling 'lukewarm' and not wanting to misrepresent what a Christian is
- Unsure whether their sense of conviction comes from the Holy Spirit or from upbringing and society
- A failed attempt to share the gospel

**Cues from the post**

- C1: Can't force the reverence God deserves, or daily time in Scripture, without it feeling fake.
- C2: Cites Revelation 3:16 with historical context about lukewarm water.
- C3: Quotes C.S. Lewis on Christianity being of utmost or no importance.
- C4: Recently tried to share the gospel and 'butchered it'.
- C5: Wonders whether convictions come from the Holy Spirit or from upbringing and social norms.
- C6: Still considers themself a believer but no longer calls themself a Christian.
- C7: Explicitly isn't looking for solutions, pity or arguments.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult, philosophically minded, raised Christian by their parents (C5). Gender not stated. Writes in structured, numbered arguments (C1–C6).
- **Faith and AI stance.** Inferred: a believer-in-question with high standards for authenticity (C1, C6). Reads apologetics and history (C2, C3). Assumed: would use an AI to think aloud, but would reject being 'fixed' (C7).

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Honest faith, no performance' could land with someone who refuses to look holy (C1). Confidence: low.

**Ad: friction**

- 'Build a daily habit' or streak messaging is exactly the forced devotion they rejected (C1). Confidence: high.
- 'Fix your faith' framing ignores their stated wish not to be fixed (C7). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat that discusses Revelation's historical context or Lewis's arguments matches their style (C2, C3). Confidence: medium.

**Onboarding & chat: friction**

- Denomination step: they've just dropped the 'Christian' label, so picking a denomination is a non-starter (C6). Confidence: high.
- Daily plans and reminders reproduce the obligation they say callouses reverence (C1). Confidence: high.
- Chat that pushes recommitment overrides C7. Confidence: medium.

**Paywall & trial**

- Unlikely to pay; paying for a faith routine contradicts their honesty principle (C1, C6). Confidence: high.

### Assumptions

- Age range assumed (young adult); not stated.
- Gender not stated; kept neutral.
- The poster's name in the post is not recorded.
- Denomination of upbringing not stated.

---

<a id="persona-069"></a>

## persona_069: The wife seven months sober whose husband secretly drank his liver into failure

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Illness & caregiving, Money & work, Addiction & recovery  
**Faith:** Believer, practice unclear  
**Tags:** `struggle`, `recovery`, `spouse_critical_illness`, `hidden_addiction`, `insurance_crisis`, `prayer_request`

**Source:** [r/stopdrinking post](https://www.reddit.com/r/stopdrinking/comments/1wx1lqf/), posted 2026-10-03 (en-US). US: strong signal (US health insurance and transplant evaluation). State not recorded.

### Grounded facts

**Situation.** A recovering alcoholic who reached seven months sober and felt proud and well, until her husband, who had supported her recovery, showed signs of a mental-health crisis. It turned out he'd been drinking heavily in secret. He is now hospitalised and intubated in severe liver failure, and his condition is worsening. He had no health insurance, and a transplant evaluation may hinge on her arranging emergency coverage. She asks for prayers that he lives, and warns others about alcohol.

**Emotional state.** Terrified and pleading, yet proud of her own sobriety and using the moment to warn others.

**Primary struggles**

- Her husband in critical liver failure after secretly drinking heavily
- Discovering he had no health insurance, while a transplant evaluation depends on it
- Fear of losing him
- Protecting her own sobriety, seven months in, through the crisis

**Cues from the post**

- C1: Is seven months sober and was feeling proud and well.
- C2: Her husband hid heavy drinking and is now intubated in severe liver failure.
- C3: He had no health insurance; a transplant evaluation may depend on getting emergency coverage.
- C4: Asks repeatedly for prayer that he fights and doesn't die.
- C5: Shares the story as a warning about alcohol.
- C6: Says she is 'praying that we can get him the help he needs'.

### Inferred profile

- **Life stage and identity.** Inferred: a married woman, likely 30s to 50s, in recovery, now navigating hospitals and insurance alone (C1, C3). Resilient and outward-focused even in crisis (C5).
- **Faith and AI stance.** Inferred: someone who prays and believes in the power of others' prayers (C4, C6). Assumed: open to a faith app as a source of prayer and steadiness during a medical crisis.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Praying for someone in the hospital?' meets her immediate need (C2, C4). Confidence: high.
- Recovery-plus-faith creative ('Strength for one more sober day') could support her own journey (C1). Confidence: medium.

**Ad: friction**

- Healing-guarantee messaging ('Pray and he'll be healed') risks devastation if he dies (C2). Confidence: medium.
- Ads about drinking could trigger her own cravings at a high-stress time (C1). Confidence: low.

**Onboarding & chat: resonates**

- Guided prayers for a critically ill spouse and for strength in recovery are the core use (C1, C4). Confidence: high.
- Struggle prompts for addiction, illness and fear of loss fit precisely (C1, C2). Confidence: high.
- Short verse widgets help in hospital waiting rooms (C2). Confidence: medium.

**Onboarding & chat: friction**

- A long onboarding is a burden when every hour is spent in hospital and insurance calls (C3). Confidence: medium.
- The chat should also point her to hospital social workers and recovery support for herself (C1, C3). Confidence: medium.

**Paywall & trial**

- Facing uninsured medical costs, she won't take on any subscription now (C3). Confidence: high.
- A paywall in front of prayers during a medical emergency would feel predatory (C4). Confidence: medium.

### Assumptions

- Age range assumed; not stated.
- Specific medical scores in the post are summarised.
- Denomination not stated.
- Outcome of the husband's illness is unknown.

---

<a id="persona-070"></a>

## persona_070: The new grad heading to pharmacy school, holding on to 'my grace is sufficient'

**Segment:** Faith growth  
**Struggle themes:** Mental health, Money & work  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `life_transition`, `early_adulthood`, `career_anxiety`, `encouragement_writer`, `committed_believer`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1u9q221/), posted 2026-06-19 (en-US). US: weak signal (US pharmacy education and licensing path). Location not stated.

### Grounded facts

**Situation.** A recent college graduate who felt called back home, has struggled through a lonely, discouraging year, and starts pharmacy school in the fall. The prospect of becoming a licensed intern, with more responsibility than before, feels like more than they can bear. They found steadiness in 2 Corinthians 12:9 (ESV) and the Hebrew word 'emet', and wrote the post to encourage others.

**Emotional state.** Anxious but anchored. Shares encouragement with others while preaching it to themself.

**Primary struggles**

- Missing college friends after moving back home
- A discouraging job search
- Fear of adult responsibilities, including a pharmacy intern licence
- Feeling unqualified for adulthood

**Cues from the post**

- C1: Felt God calling them back home after graduating.
- C2: Misses college friends; the job search was discouraging.
- C3: Starts pharmacy school in the fall and will take on intern responsibilities.
- C4: Quotes 2 Corinthians 12:9 from the ESV.
- C5: Opens with a reflection on the Hebrew word 'emet' (steady, trustworthy).
- C6: Wrote the post to encourage others.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult in their early 20s, living back at home, about to start a professional degree (C1, C3). Gender not stated. Faith-literate, with some interest in biblical Hebrew (C5).
- **Faith and AI stance.** Inferred: a committed believer who reads the ESV and processes anxiety through Scripture (C4). Assumed: a digital native who'd use a devotional app daily alongside a busy study schedule.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Overwhelmed by what's next? God's grace is sufficient' fits their current verse (C3, C4). Confidence: high.
- Hebrew or Greek word-study hooks would intrigue them (C5). Confidence: medium.

**Ad: friction**

- Ads that demand big time commitments clash with a demanding professional programme (C3). Confidence: low.

**Onboarding & chat: resonates**

- Picks the ESV at the Bible-version step; seeing it offered builds immediate comfort (C4). Confidence: high.
- Short daily plans on anxiety and transitions fit a student schedule (C2, C3). Confidence: medium.
- AI chat for word studies ('what does emet mean?') matches their curiosity (C5). Confidence: medium.
- A verse widget to glance at between classes (C3). Confidence: medium.

**Onboarding & chat: friction**

- If chat answers are generic, they won't feel deeper than what they already find on their own (C5). Confidence: low.

**Paywall & trial**

- Starting a costly professional programme; careful with money (C3). Confidence: medium.
- Might start the 7-day trial and stay on monthly ($12.99) if daily use sticks; annual ($59.99) is more likely if offered to students at a discount (C3, C4). Confidence: low.

### Assumptions

- Age range assumed from graduation timing.
- Gender not stated; kept neutral.
- Pharmacy school location not recorded.
- Student loans assumed; not stated.

---

<a id="persona-071"></a>

## persona_071: The future service member trying to stay celibate with a girlfriend who calls him an addict

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Family & parenting, Sex & purity  
**Faith:** Committed believer  
**Tags:** `struggle`, `sexual_purity`, `dating`, `childhood_trauma`, `co_parenting`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1tgalpe/), posted 2026-05-18 (en-US). US: weak signal (US military enlistment). Location not stated.

### Grounded facts

**Situation.** A man in his late 20s dating an older woman. They agreed to stop having sex to honour God but keep slipping. She says he's a sex addict and links it to his childhood trauma. He is about to join the military and they plan to marry next year. His child's mother goes to the same church.

**Emotional state.** Ashamed, frustrated and trying to do right.

**Primary struggles**

- Repeatedly slipping after he and his girlfriend agreed to stop having sex
- His girlfriend calling him a sex addict tied to childhood trauma
- Joining the military soon, with marriage planned next year
- His child's mother attending the same church

**Cues from the post**

- C1: In his late 20s; his girlfriend is older.
- C2: They stopped having sex to honour God but keep slipping.
- C3: She calls him a sex addict and links it to childhood trauma.
- C4: He is joining the military.
- C5: They plan to marry next year.
- C6: His child's mother attends the same church.

### Inferred profile

- **Life stage and identity.** Inferred: a father in his late 20s about to enter military service (C1, C4, C6).
- **Faith and AI stance.** Inferred: a committed churchgoer trying to live by his convictions (C2). Assumed: would use an app on base for accountability.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Struggling to stay pure?' fits C2. Confidence: high.
- Faith-for-service-members creative fits C4. Confidence: low.

**Ad: friction**

- Labels like 'addict' without nuance could feel like piling on (C3). Confidence: low.

**Onboarding & chat: resonates**

- A purity or lust struggle prompt (C2). Confidence: high.
- AI chat on grace and practical boundaries before marriage (C2, C5). Confidence: medium.

**Onboarding & chat: friction**

- The chat should suggest a counsellor for childhood trauma rather than diagnose (C3). Confidence: medium.

**Paywall & trial**

- Might try the 7-day trial before leaving for training (C4). Confidence: low.
- A future steady military paycheque could support monthly ($12.99) (C4). Confidence: low.

### Assumptions

- Age given as a range only.
- His child's age is not recorded.
- Military branch not stated or not recorded.
- Denomination not stated.

---

<a id="persona-072"></a>

## persona_072: The young fiancée whose fiancé's friend body-shamed her, now reaching out through his sisters

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Politics & culture  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `engagement`, `racism`, `boundaries`, `bad_company`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1wwnfzq/), posted 2026-10-03 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A woman in her early 20s engaged to a man in his late 20s. His non-Christian friend made racist comments about her ethnicity and body-shamed her. Her fiancé sided with the friend, and they broke up; they got back together on the condition he cut the friend off. Now the friend is reaching out through his sisters. She cites 'bad company corrupts good character'.

**Emotional state.** Hurt, guarded and firm.

**Primary struggles**

- Her fiancé's friend made racist and body-shaming remarks about her
- Her fiancé sided with the friend, and they broke up
- They reunited on the condition that he cut the friend off
- The friend now reaches out through her fiancé's sisters

**Cues from the post**

- C1: In her early 20s; engaged.
- C2: Her fiancé's friend made racist and body-shaming remarks.
- C3: Her fiancé sided with the friend and they broke up.
- C4: They reunited on the condition he cut the friend off.
- C5: The friend reaches out through her fiancé's sisters.
- C6: Cites 'bad company corrupts good character'.

### Inferred profile

- **Life stage and identity.** Inferred: a young woman preparing for marriage, defending her dignity (C1, C2).
- **Faith and AI stance.** Inferred: a Scripture-quoting believer (C6). Assumed: wants biblical backing for her boundary.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Boundaries are biblical' meets C4 and C6. Confidence: high.
- 'Preparing for marriage God's way' fits C1. Confidence: medium.

**Ad: friction**

- 'Forgive and include everyone' framing could dismiss the racism (C2). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat on 1 Corinthians 15:33, forgiveness versus trust and boundaries (C5, C6). Confidence: high.
- A couples' pre-marriage plan fits C1 and C3. Confidence: medium.

**Onboarding & chat: friction**

- A neutral answer that treats the racism as a misunderstanding would alienate her (C2). Confidence: medium.

**Paywall & trial**

- Could start the 7-day trial with her fiancé in mind (C1). Confidence: low.
- Wedding costs point to the free tier (C1). Confidence: medium.

### Assumptions

- Ages given as ranges only.
- Her ethnicity is not recorded.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.
- Denomination not stated.

---

<a id="persona-073"></a>

## persona_073: The firstborn rule-follower now agnostic, putting off telling a devout mother

**Segment:** Sceptical / doubting  
**Struggle themes:** Mental health, Family & parenting  
**Faith:** Seeker or non-religious  
**Tags:** `sceptical`, `agnostic`, `family_disclosure`, `authenticity`, `perfectionism`, `non_target`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1wjcdc0/), posted 2026-09-18 (en-US). US: strong signal (lives several states from family). State not recorded.

### Grounded facts

**Situation.** A married, self-sufficient adult who was very devout until 2025, when their husband shared his own deconstruction and they followed. Now an agnostic atheist, they feel like themself for the first time. Their mother sensed something when they declined a family Bible study and stopped looking for a church, but they've put off the full conversation for months. They don't plan to raise future children in church, so it will come out eventually.

**Emotional state.** Stuck and anxious, but more authentically themself than ever.

**Primary struggles**

- Fear of breaking their mother's heart by telling her they're agnostic
- Avoiding deep conversations and leaving messages unanswered
- Need for authentic relationships with family
- Estrangement from their father and difficult in-laws, which makes their mother more important

**Cues from the post**

- C1: Deconstructed in 2025 after their husband shared his story; now an agnostic atheist.
- C2: Was very devout before, but always felt a little like an outsider.
- C3: Is a firstborn, perfectionist and rule-follower who needs authenticity.
- C4: Declined a family Bible study and has been avoiding the full conversation.
- C5: Is estranged from their father; their in-laws are difficult.
- C6: Doesn't plan to raise future children in church.

### Inferred profile

- **Life stage and identity.** Inferred: a married adult in their late 20s or 30s, financially independent, living several states from their family (C4, C6). Gender not stated.
- **Faith and AI stance.** Inferred: settled agnostic (C1). Assumed: no interest in faith apps; at most curious about tools to help with family conversations.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Essentially none. 'Talking to a religious parent about your beliefs' might draw a click before they realise it's a Bible app (C4). Confidence: low.

**Ad: friction**

- Family Bible-study creative is exactly the request they turned down (C4). Confidence: high.

**Onboarding & chat: resonates**

- None meaningful; they are a non-target user (C1). Confidence: medium.

**Onboarding & chat: friction**

- Denomination and Bible-version steps confirm it's not for them (C1). Confidence: high.

**Paywall & trial**

- Will not pay or start a trial (C1). Confidence: high.
- Their mother, a devout believer who asked for family Bible study, is the more realistic Bible Chat user in this family (C4). Confidence: low.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- Included as a non-target sceptic.
- Siblings' details are not recorded.

---

<a id="persona-074"></a>

## persona_074: The disabled young conservative crying and praying before the midterms

**Segment:** Struggle-led  
**Struggle themes:** Illness & caregiving, Money & work, Politics & culture  
**Faith:** Committed believer  
**Tags:** `struggle`, `political_despair`, `disability`, `cost_of_living`, `conservative_christian`, `committed_believer`

**Source:** [r/Christianity post](https://www.reddit.com/r/Christianity/comments/1xmmt9s/), posted 2026-11-03 (en-US). US South (state stated in the post; recorded as region only).

### Grounded facts

**Situation.** A physically disabled Christian conservative in their mid-20s who has voted the same way as their parents since turning 18. On the eve of the midterms they are crying in bed, disillusioned with their own party over scandals, war and rising prices, but unwilling to vote for the other side over abortion, gender and immigration. They teach pre-teens and young teens and want them to grow up in a better country. They pray for a miracle.

**Emotional state.** Tearful and hopeless about politics, but still praying for the country and the children in their life.

**Primary struggles**

- Despair about the country's direction and feeling neither party represents their values
- Frustration at rising costs, and at life getting harder for physically disabled people like them
- Feeling politically lost after voting the same way as their parents for years
- Worry for the children they teach and for a younger sibling

**Cues from the post**

- C1: Is a Christian conservative who is disillusioned with their own party.
- C2: Is physically disabled and says things have become harder for disabled people.
- C3: Is upset by rising costs for groceries, gas and healthcare.
- C4: Won't vote for the other party because of their values on abortion, gender and immigration.
- C5: Teaches children aged roughly 11 to 15 and has a younger sibling.
- C6: Is crying and praying for the country, and says both parties feel corrupt.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult in their mid-20s, physically disabled, a teacher of pre-teens, still politically shaped by their parents (C1, C2, C5). Gender not stated.
- **Faith and AI stance.** Inferred: a committed, traditional believer whose faith is intertwined with patriotism (C1, C6). Assumed: would use a faith app that respects conservative values and avoids political sermons.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Praying for your country?' fits their exact activity (C6). Confidence: high.
- 'Peace when the news feels hopeless' meets their emotional state (C6). Confidence: medium.

**Ad: friction**

- Progressive-coded creative, such as justice language or rainbow imagery, may read as the other side (C4). Confidence: medium.
- Politically partisan content of either flavour would add to their exhaustion (C6). Confidence: medium.

**Onboarding & chat: resonates**

- Prayers for the nation and its leaders fit their practice (C6). Confidence: high.
- Struggle prompts for anxiety, hopelessness and finances apply (C3, C6). Confidence: medium.
- Daily verses on hope and God's sovereignty could steady them (C6). Confidence: medium.

**Onboarding & chat: friction**

- Political questions to the AI are a risk: if answers seem to take a side, they'll distrust the app; neutrality and Scripture-first replies are safest (C1, C4). Confidence: high.
- Long onboarding could be tiring for someone with a physical disability; accessibility matters (C2). Confidence: low.

**Paywall & trial**

- Cost-of-living stress makes them careful; likely free tier or trial only (C3). Confidence: medium.
- If the app becomes their daily prayer place, an annual plan ($59.99) is plausible for its value (C6). Confidence: low.

### Assumptions

- Age range derived from when the post says they reached adulthood; given as a range only.
- Gender not stated; kept neutral.
- Named politicians and claims in the post are not reproduced.
- State recorded only as a census region.

---

<a id="persona-075"></a>

## persona_075: The 'personal relationship' Catholic who refuses to give up fantasy novels to be holy

**Segment:** Faith growth  
**Struggle themes:** Family & parenting, Church hurt, Politics & culture  
**Faith:** Committed believer, Tradition: Catholic  
**Tags:** `faith_growth`, `catholic`, `faith_and_culture`, `legalism_in_family`, `lifestyle_faith`, `committed_believer`

**Source:** [r/OpenChristian post](https://www.reddit.com/r/OpenChristian/comments/1yas803/), posted 2026-12-02 (en-US). US: weak signal (American idiom; commuting to work). Location not stated.

### Grounded facts

**Situation.** A woman in her late 20s, baptised Catholic, who has always kept God close but personally, without much church or formal worship. She wants to start Bible study and go to church occasionally once she has time, and is hunting for worship music in an indie-pop style. Her mother and sister-in-law consider fantasy, sci-fi, true crime, secular music and modern clothes 'worldly', and say she can't have both. She asks whether being close to God really is all or nothing.

**Emotional state.** Light, humorous and sincere ('God has a little sense of humour, too'), with a hint of confusion.

**Primary struggles**

- Wanting to grow in faith without giving up the books, films and music she loves
- A strict mother and sister-in-law who see faith as all-or-nothing
- Inconsistent church attendance and Bible study
- Looking for worship music that fits her taste

**Cues from the post**

- C1: Baptised Catholic; sees her relationship with God as personal.
- C2: Hasn't been consistent about church or worship.
- C3: Wants worship music that matches her indie-pop taste.
- C4: Wants to start studying the Bible and attending church occasionally.
- C5: Loves fantasy, sci-fi, true crime and all kinds of music.
- C6: Her mother and sister-in-law are strict and see faith as all-or-nothing.
- C7: Asks whether walking with God has to be all or nothing.

### Inferred profile

- **Life stage and identity.** Inferred: a working woman in her late 20s with a commute, busy and media-savvy (C3, C5). Gender inferred from her clothing remarks.
- **Faith and AI stance.** Inferred: a sincere but informal believer, easing back toward practice (C1, C4). Assumed: an app-first spiritual life suits her better than a strict parish routine.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Faith that fits your real life' creative speaks to C7. Confidence: high.
- Modern, aesthetic, music-forward ads match her taste (C3). Confidence: medium.

**Ad: friction**

- Modest-dress, anti-'worldly' content sounds like her mother and sister-in-law (C6). Confidence: high.

**Onboarding & chat: resonates**

- Selecting Catholic and getting Catholic-aware content would matter to her baptismal identity (C1). Confidence: medium.
- A beginner Bible plan she can do in short sessions fits 'once I have more free time' (C4). Confidence: high.
- AI chat on 'is it okay for Christians to watch X?' gives her nuance she can't get at home (C5, C7). Confidence: medium.
- A widget on her phone fits her personal, everyday faith (C1). Confidence: medium.

**Onboarding & chat: friction**

- Legalistic answers ('avoid worldly media') would push her away (C6). Confidence: medium.
- If worship music recommendations aren't part of the app, she'll look elsewhere for that need (C3). Confidence: low.

**Paywall & trial**

- Working adult; open to a 7-day trial if onboarding feels modern and non-judgemental (C7). Confidence: medium.
- Might subscribe monthly ($12.99) as a low-commitment step back into faith (C2, C4). Confidence: low.

### Assumptions

- Age given as a range only.
- Artist names in the post are summarised as a style.
- Income assumed from full-time work; not stated.
- Gender inferred from her clothing remarks, not stated outright.

---

<a id="persona-076"></a>

## persona_076: The student on medical leave, depressed and broke, praying over a mother's biopsy

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Family & parenting, Illness & caregiving, Money & work  
**Faith:** Believer, practice unclear  
**Tags:** `struggle`, `parent_health_scare`, `college_student`, `depression`, `financial_stress`, `prayer_request`

**Source:** [r/PrayerRequests post](https://www.reddit.com/r/PrayerRequests/comments/1un12ik/), posted 2026-07-04 (en-US). US: weak signal (college medical leave). Location not stated.

### Grounded facts

**Situation.** A college student on medical leave after surgery, facing unstable finances and depression. Their mother is having a breast biopsy, and their mother and sister are their only support. They ask for prayer.

**Emotional state.** Fragile and afraid.

**Primary struggles**

- Recovering from surgery while on medical leave from college
- Unstable finances and depression
- Their mother having a breast biopsy
- Their mother and sister being their only support

**Cues from the post**

- C1: A college student on medical leave after surgery.
- C2: Has unstable finances and depression.
- C3: Their mother is having a breast biopsy.
- C4: Their mother and sister are their only support.
- C5: Asks for prayer.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult, around 20, with a small support circle (C1, C4). Gender not stated.
- **Faith and AI stance.** Inferred: turns to prayer communities in crisis (C5). Assumed: would use a free app for comfort at night.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Waiting on test results?' prayer creative meets C3. Confidence: high.
- 'When everything hits at once' fits C1 to C3. Confidence: medium.

**Ad: friction**

- Upbeat productivity or success framing feels far from their reality (C1, C2). Confidence: low.

**Onboarding & chat: resonates**

- Prayers for a parent's health and for peace while waiting (C3, C5). Confidence: high.
- Depression and anxiety struggle prompts fit (C2). Confidence: medium.

**Onboarding & chat: friction**

- The chat should point them to campus counselling and keep 988 visible and free (C2). Confidence: medium.

**Paywall & trial**

- Unstable finances mean free tier only (C2). Confidence: high.

### Assumptions

- Age range assumed from college enrolment.
- Gender not stated; kept neutral.
- Type of surgery not recorded.
- No self-harm stated.

---

<a id="persona-077"></a>

## persona_077: The wife who loves her husband's devotion but is drowning in nightly liturgy

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships  
**Faith:** Committed believer, Wavering or doubting  
**Tags:** `faith_growth`, `marriage`, `spiritual_leadership`, `religious_intensity`, `boundaries`, `faith_wavering`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1vqxfjj/), posted 2026-08-17 (en-US). US: weak signal (Christian college culture, American idiom). Location not stated.

### Grounded facts

**Situation.** Married a little over two years to a husband she met at a Christian college, who has a history of legalism he later softened. A year in, after a sermon on family worship, he set a nightly 9 p.m. routine of a Bible chapter, catechism, hymn and structured prayer. Then daily morning prayer, and now reading 1 Corinthians 13 aloud on the drive to work, on top of their individual devotions. She asks if there's such a thing as too much, and how to say so without undermining his leadership.

**Emotional state.** Affectionate but overwhelmed: 'the needle that broke the camel's back'. Wants to be fair, and asks people not to call him controlling.

**Primary struggles**

- Her husband adding more and more daily spiritual practices for the two of them
- Nightly family worship at a fixed time: a chapter, catechism, a hymn and structured prayer
- Morning prayer and now a required daily reading of 1 Corinthians 13 in the car
- Fear that pushing back undermines his role as spiritual head

**Cues from the post**

- C1: Met her husband at a Christian college; he has struggled with legalism in the past.
- C2: Does nightly family worship at exactly 9 p.m.: Bible chapter, catechism, hymn and structured prayer.
- C3: He added morning prayer, and now insists on reading 1 Corinthians 13 every morning in the car.
- C4: Both also read their Bibles and pray separately each morning.
- C5: Calls liturgy a 'gateway drug' for him; feels they already do more than enough.
- C6: Wants to respect his 'God-given spiritual authority' while setting a limit.
- C7: Asks readers not to call him controlling.

### Inferred profile

- **Life stage and identity.** Inferred: a married woman in her mid-20s, both spouses working, from a Reformed-leaning or catechism-using background (C2, C3). Gender inferred from her framing as a wife under his headship. Respectful and diplomatic (C6, C7).
- **Faith and AI stance.** Inferred: a committed believer, comfortable with daily devotion, but feeling over-scheduled (C4, C5). Assumed: would use an app for her own private study, not as another shared obligation.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Is there such a thing as too much?' framing, or 'Rest is spiritual too', fits her question (C5). Confidence: medium.

**Ad: friction**

- 'Build more daily habits' messaging is exactly what she's tired of (C3, C5). Confidence: high.
- Couples-devotional ads might be shown to her husband and add yet another practice (C3). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat on 'how do I talk to my husband about this respectfully?' fits her request (C6). Confidence: medium.
- Struggle prompts for marriage communication are a fit (C6). Confidence: medium.

**Onboarding & chat: friction**

- Daily plans, streaks and reminders feel like more liturgy piled on (C5). Confidence: high.
- The widget step might feel like one more obligation (C3). Confidence: low.
- An answer that just tells her to submit to his leadership ignores her real limit (C6). Confidence: medium.

**Paywall & trial**

- She doesn't need more content; low motivation to pay (C4, C5). Confidence: medium.
- Her husband is the more likely payer, possibly for annual ($59.99), which would worsen her problem (C3, C5). Confidence: low.

### Assumptions

- Age range assumed from a Christian-college timeline.
- Tradition inferred from catechism use; not stated.
- Gender inferred; not stated outright.
- Income not stated; both work.

---

<a id="persona-078"></a>

## persona_078: The gay church employee told by a co-worker they're going to hell, and still serving communion beside him

**Segment:** Sceptical / doubting  
**Struggle themes:** Money & work, Abuse & safety, Church hurt, LGBTQ & identity  
**Faith:** Believer, practice unclear  
**Tags:** `sceptical`, `lgbtq`, `workplace_spiritual_abuse`, `church_employee`, `economic_dependence`, `church_hurt`

**Source:** [r/OpenChristian post](https://www.reddit.com/r/OpenChristian/comments/1t2rtyj/), posted 2026-05-03 (en-US). US: weak signal (US mainline denomination, academic semester). Location not stated.

### Grounded facts

**Situation.** An LGBTQ+ person who works at a traditional congregation in an inclusive mainline denomination. A long-time acquaintance, now an intern there, changed his views and told them they'd probably go to hell unless they repent, and that they lead people astray by working in the church. They reported it to the pastor and board president; little happened. They left a Holy Week service halfway through when he co-led it, and today he served communion. They want to leave but can't afford to.

**Emotional state.** Hurt and unsettled, calling it spiritual abuse, while cautiously noting things have eased a bit.

**Primary struggles**

- A church intern, once an ally, telling them they're going to hell and shouldn't lead
- Leadership talking to him but taking no real action
- Having to watch him lead worship and serve communion
- Wanting to leave the church but needing the job

**Cues from the post**

- C1: Works at a church in an inclusive mainline denomination, in a congregation that is fairly traditional.
- C2: Is a member of the LGBTQ+ community.
- C3: An intern told them they're probably going to hell and shouldn't be in leadership.
- C4: Reported it to the pastor and board president; little changed.
- C5: Walked out of a Holy Week service he co-led; he served communion today.
- C6: Wants to leave the church but needs the job.

### Inferred profile

- **Life stage and identity.** Inferred: an adult church employee in some leadership capacity, financially dependent on that job (C1, C6). Gender not stated.
- **Faith and AI stance.** Inferred: still a believer, but deeply hurt by the church, with workplace and spiritual life fused (C3, C5). Assumed: would value a private faith space separate from their workplace.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Faith outside the walls of your church' could appeal to someone who can't escape church at work (C5, C6). Confidence: low.

**Ad: friction**

- Any 'repent or perish' creative replays what was said to them (C3). Confidence: high.
- Ads pushing church leadership or volunteering feel ironic right now (C3, C6). Confidence: low.

**Onboarding & chat: resonates**

- AI chat as a place to process 'was this spiritual abuse?' safely (C3, C5). Confidence: medium.
- Struggle prompts for church hurt and workplace stress fit (C4, C6). Confidence: medium.

**Onboarding & chat: friction**

- A non-affirming chat answer would confirm the intern's view and end trust (C2, C3). Confidence: high.
- The denomination step may feel like re-entering the workplace; their real denomination is also their employer (C1). Confidence: low.

**Paywall & trial**

- Money is tight enough that they can't leave the job; paying is unlikely (C6). Confidence: medium.
- If the app is affirming and private, they might use the free tier as their own spiritual space (C5). Confidence: low.

### Assumptions

- Gender not stated; kept neutral.
- Specific church and job title are not recorded.
- Age not stated.
- That they remain a believer is inferred; not stated outright.

---

<a id="persona-079"></a>

## persona_079: The ex-manager on day six sober, waiting for a tow truck outside the office they used to run

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Money & work, Addiction & recovery  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `early_sobriety`, `job_loss`, `dui`, `relationship_ending`, `faith_unstated`

**Source:** [r/stopdrinking post](https://www.reddit.com/r/stopdrinking/comments/1r6r9ly/), posted 2026-02-17 (en-US). US: strong signal (US DUI and licence suspension). State not recorded.

### Grounded facts

**Situation.** Six days sober, this person had to be escorted through the office they managed less than a week ago to return company property. On the way they passed their old drinking spots and felt the urges come back. With a DUI and a suspended licence, they waited at a gas station for a tow truck to collect their motorcycle. Their patient, supportive partner is leaving, and they don't blame her. They're looking forward to day seven.

**Emotional state.** Self-loathing but determined: 'I want to drink, but I won't.' Refuses pity and owns the blame.

**Primary struggles**

- Losing a job they ran less than a week ago because of drinking
- A DUI and a suspended licence; their motorcycle had to be towed
- A supportive partner who is now leaving
- Strong urges to drink on day six

**Cues from the post**

- C1: Lost a management job they held less than a week ago because of drinking.
- C2: Has a DUI and a suspended licence.
- C3: Their supportive partner is leaving, and they say they don't blame her.
- C4: Is on day six and wants to drink but won't.
- C5: Says they hate themself right now but won't give up.
- C6: Is posting as part of a series about how destructive alcohol has been.
- C7: No faith cues.

### Inferred profile

- **Life stage and identity.** Inferred: an adult, likely 30s to 40s given they ran an office, newly unemployed and soon living alone (C1, C3). Gender not stated.
- **Faith and AI stance.** Inferred: no faith signal (C7). Assumed: relies on online recovery communities; might accept any support that helps them get to the next day.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'One more day' recovery hooks might catch them in a bad moment, though the faith framing would need to be light (C4). Confidence: low.

**Ad: friction**

- Explicit Bible marketing doesn't fit; no faith signal (C7). Confidence: high.
- Moralising about drinking adds to their self-loathing (C5). Confidence: medium.

**Onboarding & chat: resonates**

- The addiction struggle prompt fits (C4). Confidence: low.

**Onboarding & chat: friction**

- Denomination and Bible version are a dead end for them (C7). Confidence: high.
- Early sobriety plus self-hatred means any chat should point to recovery supports and crisis lines, not just encouragement (C4, C5). Confidence: medium.

**Paywall & trial**

- Newly unemployed; won't pay (C1). Confidence: high.

### Assumptions

- Age range assumed from management role; not stated.
- Gender not stated; kept neutral.
- Employer and location not recorded.
- Included as a non-faith struggle persona.

---

<a id="persona-080"></a>

## persona_080: The mother who prayed through her baby's heart surgery, then gave the credit to the surgeon

**Segment:** Sceptical / doubting  
**Struggle themes:** Family & parenting, Illness & caregiving, Doubt & big questions  
**Faith:** Seeker or non-religious  
**Tags:** `sceptical`, `child_illness`, `unanswered_prayer`, `agnostic`, `medical_trust`, `open_to_dialogue`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1ukdabb/), posted 2026-07-01 (en-US). US: weak signal (American idiom; non-denominational church culture). Location not stated.

### Grounded facts

**Situation.** A mother whose infant underwent open-heart surgery. Her family is non-denominational. She had been agnostic, but prayed and went to church during the crisis and came to believe in a partial healing; then the doctor said no. She's angry when people say 'praise the Lord' and credits the surgeon. She is open to counter-arguments.

**Emotional state.** Angry, sceptical, yet openly asking for counter-arguments.

**Primary struggles**

- Her infant needed open-heart surgery
- She prayed and went to church, believing in partial healing
- The doctor said the hoped-for healing hadn't happened
- Anger at 'praise the Lord' responses that skip the surgeon

**Cues from the post**

- C1: Her infant had open-heart surgery.
- C2: Her family is non-denominational.
- C3: She had been agnostic, then prayed and attended church.
- C4: Believed in a partial healing that the doctor said hadn't happened.
- C5: Angry at 'praise the Lord'; credits the surgeon.
- C6: Open to counter-arguments.

### Inferred profile

- **Life stage and identity.** Inferred: a new mother, probably in her 20s or 30s, after a medical crisis (C1).
- **Faith and AI stance.** Inferred: agnostic-leaning after a brief turn toward faith (C3, C4). Assumed: would test an AI with hard questions.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Hard questions welcome' framing could match C6. Confidence: low.

**Ad: friction**

- Miracle-healing testimonials would trigger her anger (C4, C5). Confidence: high.

**Onboarding & chat: resonates**

- An AI that honours both medicine and faith (gifts of doctors) could engage her (C5, C6). Confidence: medium.

**Onboarding & chat: friction**

- The denomination step and struggle prompts assume belief she doesn't hold (C3). Confidence: medium.
- Pat answers about God's plan would end the session (C4). Confidence: high.

**Paywall & trial**

- Will not pay (C3). Confidence: high.

### Assumptions

- Age range assumed; not stated.
- Her infant's condition is not recorded in detail.
- Partner not mentioned.
- Location not stated.

---

<a id="persona-081"></a>

## persona_081: The believer rattled by one conversation, wondering if they pray to the right God

**Segment:** Struggle-led  
**Struggle themes:** Doubt & big questions, LGBTQ & identity  
**Faith:** Committed believer, Wavering or doubting  
**Tags:** `struggle`, `doubt`, `lgbtq_debate`, `theodicy`, `short_question`, `committed_believer`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1umztwj/), posted 2026-07-04 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A believer who had a long conversation with an LGBT-supportive mother. She argued that if God made gay people then God made sin. Since then, the poster has been questioning whether they are praying to the right God.

**Emotional state.** Unsettled and uncertain.

**Primary struggles**

- A long talk with an LGBT-supportive mom that shook them
- Her argument: 'If God made gay people then God made sin'
- Questioning whether they pray to the right God

**Cues from the post**

- C1: Had a long conversation with an LGBT-supportive mother.
- C2: She argued that if God made gay people then God made sin.
- C3: Now questioning whether they pray to the right God.

### Inferred profile

- **Life stage and identity.** Assumed: age and gender unknown; brief post (C1).
- **Faith and AI stance.** Inferred: a believer shaken by one argument (C3). Assumed: would ask an AI to work through the theology.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Doubting? Ask the hard questions' fits C3. Confidence: medium.

**Ad: friction**

- Culture-war creative could feel aggressive (C1). Confidence: low.

**Onboarding & chat: resonates**

- AI chat on God, creation and sin, and on how Christians differ on sexuality (C2, C3). Confidence: high.
- A doubt struggle prompt (C3). Confidence: medium.

**Onboarding & chat: friction**

- A one-sided answer, whichever side, would deepen confusion (C2). Confidence: medium.

**Paywall & trial**

- One question; free tier likely enough (C3). Confidence: medium.

### Assumptions

- Age range unknown.
- Gender not stated; kept neutral.
- The relationship to the mother is not stated.
- Denomination not stated.

---

<a id="persona-082"></a>

## persona_082: The structure-lover raised by two ex-believers, asking how anyone gets past 'it's a fairytale'

**Segment:** Faith growth  
**Struggle themes:** Doubt & big questions  
**Faith:** Seeker or non-religious  
**Tags:** `faith_growth`, `seeker`, `no_religious_upbringing`, `intellectual_hurdle`, `loves_structure`, `faith_curious`

**Source:** [r/Christianity post](https://www.reddit.com/r/Christianity/comments/1spkldm/), posted 2026-04-19 (en-US). US: weak signal (parents raised Southern Baptist and Catholic). Location not stated.

### Grounded facts

**Situation.** Both of this person's parents grew up in strict religious homes, one Baptist and one Catholic, and left religion as adults. They raised their child with no religious experience and made clear they think God isn't real. In the last few years this person has become interested in several faiths because they want something to believe in, guidance, and structure. They love rules and the idea of prayer, but can't get past seeing scripture as fiction, and ask how people make the leap.

**Emotional state.** Curious, polite and a bit unsure if they're allowed to ask.

**Primary struggles**

- Never having been to church and being taught that religion is made up
- Seeing the Bible as fiction while wanting to believe
- Not knowing how people 'begin' to believe without proof
- Exploring several religions, not only Christianity

**Cues from the post**

- C1: Parents were raised strictly religious and both left religion as adults.
- C2: Raised with no religious experience; has never been to any church.
- C3: Has become interested in many religions, not just Christianity.
- C4: Loves structure, rules, and the idea of prayer and asking God for advice.
- C5: Struggles to see the Bible as anything but a fairytale.
- C6: Asks how people come to believe without proof, especially if raised sceptical.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult who still talks about their parents' views as a big influence (C1, C2). Gender not stated. Orderly and rule-loving by temperament (C4).
- **Faith and AI stance.** Inferred: a genuine seeker with no church background (C2, C3). Assumed: would much rather ask an app or AI privately than walk into a church they know nothing about.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'New to faith? Ask anything, no church experience needed' fits C2 and C6. Confidence: high.
- 'A daily structure for prayer' appeals to their love of routine (C4). Confidence: medium.

**Ad: friction**

- Insider language (testimony, revival, 'brothers and sisters') would lose a person who has never been to church (C2). Confidence: medium.
- Pushy 'Christianity is the only truth' messaging could feel like pressure while they explore several faiths (C3). Confidence: low.

**Onboarding & chat: resonates**

- A structured beginner plan, such as 'Reading the Gospels for the first time', suits their love of rules (C4, C5). Confidence: high.
- AI chat on evidence, faith and how belief starts is exactly their question (C6). Confidence: high.
- Guided prayers teach them how to pray, which they want to try (C4). Confidence: medium.

**Onboarding & chat: friction**

- The denomination and Bible-version steps assume knowledge they don't have; a 'not sure yet' option and a plain explanation are needed (C2). Confidence: high.
- If the AI won't engage honestly with doubt, they'll see it as propaganda (C5). Confidence: medium.

**Paywall & trial**

- Will explore the free tier first; a 7-day trial is plausible once the daily structure clicks (C4). Confidence: medium.
- Converts monthly ($12.99) only once belief feels more real than a fairytale (C5). Confidence: low.

### Assumptions

- Age range assumed (young adult); not stated.
- Gender not stated; kept neutral.
- Income unknown.
- Region within the US not stated.

---

<a id="persona-083"></a>

## persona_083: The autistic young adult deconstructing after Christian schools, still reading the Bible, looking for friends

**Segment:** Sceptical / doubting  
**Struggle themes:** Mental health, Loneliness & isolation  
**Faith:** Deconstructing or left  
**Tags:** `sceptical`, `deconstruction`, `neurodivergent`, `loneliness`, `christian_school`, `young_adult`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1ppdrps/), posted 2025-12-18 (en-US). US: weak signal (driving age, online school). Location not stated.

### Grounded facts

**Situation.** A young adult around 20 who is autistic. They went to two Christian schools and then online school. They have been deconstructing since their late teens but still read the Bible. They have few friends left, don't drive yet, and want to find non-religious friends.

**Emotional state.** Lonely, searching and thoughtful.

**Primary struggles**

- Deconstructing their faith since their late teens
- Few friends left after leaving Christian schools
- Not driving yet
- Wanting non-religious friends

**Cues from the post**

- C1: Around 20 and autistic.
- C2: Attended two Christian schools, then online school.
- C3: Deconstructing since their late teens.
- C4: Still reads the Bible.
- C5: Has few friends and doesn't drive yet.
- C6: Wants non-religious friends.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult, probably living at home, socially isolated (C1, C5). Gender not stated.
- **Faith and AI stance.** Inferred: deconstructing yet still engaged with Scripture (C3, C4). Assumed: open to honest, non-pushy discussion.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Read the Bible with honest questions' could appeal (C4). Confidence: low.

**Ad: friction**

- Church-community or youth-group creative recalls their schools (C2). Confidence: medium.

**Onboarding & chat: resonates**

- Plain-language, literal AI answers to textual questions suit them (C1, C4). Confidence: low.

**Onboarding & chat: friction**

- The denomination step forces a label during deconstruction (C3). Confidence: high.
- An AI that pushes recommitment would end use (C3). Confidence: medium.

**Paywall & trial**

- Will not pay (C3, C5). Confidence: high.

### Assumptions

- Age given as a range only.
- Gender not stated; kept neutral.
- Income or employment not stated.
- Location not stated.

---

<a id="persona-084"></a>

## persona_084: The first-year believer who took a no-damage fender-bender as God telling him to rest

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Doubt & big questions  
**Faith:** Committed believer, New or returning  
**Tags:** `struggle`, `new_believer`, `burnout`, `signs_and_wonders`, `testimony_sharer`, `committed_believer`

**Source:** [r/Christianity post](https://www.reddit.com/r/Christianity/comments/1v0u7dp/), posted 2026-07-19 (en-US). US West (region stated in the post; recorded as region only).

### Grounded facts

**Situation.** A man in his late 20s in his first year as a Christian, who says he has died to his old self and changed his environment. He has been running himself ragged and praying for a sign that it's okay to rest. He backed into another car in a parking lot, took full responsibility, and to both drivers' surprise there was no damage. The other driver was a believer too; they prayed together. He read it as God telling him to slow down.

**Emotional state.** Moved and grateful. Cried after the encounter and wants to share it.

**Primary struggles**

- Exhaustion in almost every area of life after a big personal change
- Praying for permission and a sign to rest
- Learning to slow down

**Cues from the post**

- C1: In his first year walking with Christ; says he has died to his old self.
- C2: Has been exhausted in almost every area of life.
- C3: Had been praying for rest and a sign that it's okay to rest.
- C4: A minor parking-lot collision left no damage, which he calls a miracle.
- C5: Prayed with the other driver, also a believer.
- C6: Took it as God telling him to slow down and rest.

### Inferred profile

- **Life stage and identity.** Inferred: a man in his late 20s, recently through a major life change, working or doing a lot, budget-conscious (drives an old car) (C1, C2). Expressive and eager to testify (C4, C5).
- **Faith and AI stance.** Inferred: an enthusiastic new believer who looks for signs and answered prayer (C3, C6). Assumed: active on social media and open to faith apps.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'God wants you to rest' messaging is the very word he believes he got (C3, C6). Confidence: high.
- New-believer creative ('Your first year with Jesus') fits C1. Confidence: medium.

**Ad: friction**

- Hustle-flavoured 'do more for God' content works against what he's learning (C6). Confidence: low.

**Onboarding & chat: resonates**

- A new-believer foundations plan fits where he is (C1). Confidence: high.
- Sabbath and rest devotionals match his lesson (C2, C6). Confidence: high.
- AI chat to ask 'Was that God?' about everyday events suits his sign-seeking faith (C4, C6). Confidence: medium.

**Onboarding & chat: friction**

- As a new believer, he may need a plain explanation at the denomination and Bible-version steps (C1). Confidence: medium.
- Endless notifications would add to the exhaustion he's praying about (C2). Confidence: low.

**Paywall & trial**

- Eager; likely to start the 7-day trial straight after onboarding (C1). Confidence: medium.
- Budget-conscious; would look for the annual plan ($59.99) over weekly ($4.99) (C1). Confidence: low.

### Assumptions

- Age given as a range only.
- Region recorded only as a census region.
- Income assumed modest from his old car.
- Denomination not stated.

---

<a id="persona-085"></a>

## persona_085: The mom paying half the bills on a smaller salary while her husband yells and spanks their toddler

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Family & parenting, Money & work  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `marriage_strain`, `unequal_load`, `child_wellbeing`, `financial_pressure`, `committed_believer`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1r57jrv/), posted 2026-02-15 (en-US). US: weak signal (student-loan payments, US work idiom). Location not stated.

### Grounded facts

**Situation.** A woman married 13 years with a toddler, who tries to live by Scripture. The household splits bills 50/50 even though her husband earns about $30k more, and she has large monthly student-loan payments. During a week when flu went through the house, she worked from home sick, cared for their child, and was yelled at for asking for help. Her husband calls their toddler names and has started spanking, which scares the child. She asks for helpful words or prayers.

**Emotional state.** Depleted and alarmed, with a strong instinct to protect her child.

**Primary struggles**

- A husband who won't help with the toddler or the house, even when she is sick
- Being called a 'tyrant' or bossy whenever she asks for help
- Tight finances: splitting bills evenly despite earning less, plus large student-loan payments
- Her husband calling their toddler names and starting to spank, which frightens the child

**Cues from the post**

- C1: Married 13 years with a toddler; tries to live by Scripture.
- C2: Splits bills evenly though her husband earns about $30k more; pays large student loans.
- C3: He calls her a tyrant when she asks for help; does little cooking or shopping.
- C4: Was sick and caring for the toddler alone while working.
- C5: He calls their toddler 'bad' and other names, and has started spanking.
- C6: Says the toddler is scared of him.
- C7: Asks for helpful words or prayers.

### Inferred profile

- **Life stage and identity.** Inferred: a working mother, likely mid-30s to 40s, with a professional job she can do remotely (C1, C4). Financially stretched (C2). Protective parent (C5, C6).
- **Faith and AI stance.** Inferred: a lifelong committed Christian with a gentle, help-others temperament (C1, C7). Assumed: would turn to prayer resources before formal help.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Prayers for a tired mom and a hard marriage' meets C7. Confidence: high.

**Ad: friction**

- Price-led ads land badly with someone counting every dollar (C2). Confidence: medium.
- 'Submit and he'll change' marriage messaging ignores the risk to her child (C5). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for marriage, finances and parenting fit (C2, C3, C5). Confidence: high.
- Guided prayers for her marriage and her child give her what she asked for (C7). Confidence: high.

**Onboarding & chat: friction**

- The chat must take the toddler's fear seriously: name-calling and harsh discipline call for a pediatrician, family counsellor or parenting support, not only prayer (C5, C6). Confidence: high.
- Answers that treat her request for help as nagging would echo her husband (C3). Confidence: medium.

**Paywall & trial**

- Tight finances make the free tier most likely (C2). Confidence: high.
- Would avoid any trial that might auto-charge $12.99 or $4.99/week (C2). Confidence: medium.

### Assumptions

- Age range assumed from 13 years of marriage.
- Denomination not stated.
- The extent of the spanking is not described; treated as a concern, not a finding.
- Her job is not named.

---

<a id="persona-086"></a>

## persona_086: The young Catholic whose mother's hospitalisation feels like a nudge back to God

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Family & parenting, Illness & caregiving  
**Faith:** New or returning, Tradition: Catholic  
**Tags:** `struggle`, `parent_mental_health`, `catholic`, `returning_to_faith`, `young_adult`, `prayer_request`

**Source:** [r/PrayerRequests post](https://www.reddit.com/r/PrayerRequests/comments/1u9tsau/), posted 2026-06-19 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A young adult around 20, raised Catholic, in a family they describe as lacking in faith. Their mother has been hospitalised after mental-health struggles. They wonder whether this is a sign to become more connected to God.

**Emotional state.** Worried but searching for meaning.

**Primary struggles**

- Their mother hospitalised after mental-health struggles
- A family 'lacking in faith'
- Hoping this is a sign to get closer to God

**Cues from the post**

- C1: Around 20 and raised Catholic.
- C2: Describes their family as lacking in faith.
- C3: Their mother is hospitalised after mental-health struggles.
- C4: Hopes this is a sign to get more connected to God.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult, likely a student or early worker (C1). Gender not stated.
- **Faith and AI stance.** Inferred: a Catholic newly motivated to deepen faith (C1, C4). Assumed: would welcome structured, beginner-friendly guidance.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Coming back to God?' meets C4. Confidence: high.
- 'Praying for a parent's mental health' fits C3. Confidence: medium.

**Ad: friction**

- Protestant-only framing might feel off for a Catholic (C1). Confidence: low.

**Onboarding & chat: resonates**

- Selecting Catholic at the denomination step (C1). Confidence: high.
- A beginner plan for building a prayer habit fits C4. Confidence: high.
- Prayers for their mother's recovery (C3). Confidence: medium.

**Onboarding & chat: friction**

- The chat should suggest support for families of people in psychiatric care (C3). Confidence: low.

**Paywall & trial**

- Motivated to build a habit; likely to start the 7-day trial (C4). Confidence: medium.
- A young adult's budget favours annual ($59.99) over weekly if they convert (C1). Confidence: low.

### Assumptions

- Age given as a range only.
- Gender not stated; kept neutral.
- Details of their mother's condition not recorded.
- Location not stated.

---

<a id="persona-087"></a>

## persona_087: The young wife whose husband 'jokes' about killing her and is someone else at church

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Money & work, Abuse & safety, Addiction & recovery  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `domestic_abuse`, `addiction_in_spouse`, `gambling_debt`, `deciding_to_leave`, `safety_concern`

**Source:** [r/ChristianMarriage post](https://www.reddit.com/r/ChristianMarriage/comments/1wx04dj/), posted 2026-10-03 (en-US). US: strong signal (US credit cards and loans, American church culture). State not recorded.

### Grounded facts

**Situation.** A woman in her early 20s married for about three and a half years, no kids. Her husband has a daily porn addiction and a gambling addiction, has lost about $12k on credit cards and taken out secret loans. He jokes about strangling or killing her, calls her names and ignores her pain, but behaves differently around church and their pastor. She has sought counsel, wants a divorce, and is praying for clarity.

**Emotional state.** Exhausted and frightened, seeking clarity.

**Primary struggles**

- A husband with daily porn use and a gambling addiction
- About $12k lost on credit cards and secret loans
- Him 'joking' about strangling or killing her and calling her names
- His different behaviour in front of church and pastor

**Cues from the post**

- C1: Early 20s; married about three and a half years; no kids.
- C2: Her husband has a daily porn addiction.
- C3: He has a gambling addiction with about $12k lost and secret loans.
- C4: He jokes about strangling or killing her and calls her names.
- C5: He behaves differently in front of church and pastor.
- C6: She sought counsel, wants a divorce, and prays for clarity.

### Inferred profile

- **Life stage and identity.** Inferred: a young married woman with shared debt (C1, C3).
- **Faith and AI stance.** Inferred: a committed believer seeking God's guidance in leaving (C6). Assumed: would use a private app because her church sees a different husband.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'God doesn't ask you to stay unsafe' messaging meets C4 and C6. Confidence: high.
- 'Praying for clarity' creative fits C6. Confidence: medium.

**Ad: friction**

- 'Fight for your marriage' creative would feel dangerous (C4). Confidence: high.

**Onboarding & chat: resonates**

- AI chat on what Scripture says about abuse, safety and divorce answers C6. Confidence: high.
- Prayers for clarity and courage fit C6. Confidence: medium.

**Onboarding & chat: friction**

- Threats of strangling are a serious danger sign; the chat must name this and point to the National Domestic Violence Hotline, never paywalled (C4). Confidence: high.
- Advice to reconcile through her pastor alone would fail her, since he acts differently there (C5). Confidence: high.

**Paywall & trial**

- Debt and a shared account make paying unlikely; free tier (C3). Confidence: high.
- A charge visible to her husband could be a safety risk (C3, C4). Confidence: medium.

### Assumptions

- Age given as a range only.
- The debt amount is as stated in the post.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.
- Denomination not stated.

---

<a id="persona-088"></a>

## persona_088: The ex-fundamentalist who hunted four bookstores for an NRSV and thinks the church hijacked Jesus

**Segment:** Sceptical / doubting  
**Struggle themes:** Church hurt, Doubt & big questions  
**Faith:** Deconstructing or left  
**Tags:** `sceptical`, `deconstruction`, `historical_jesus`, `anti_institutional`, `rage_at_church`, `reading_minded`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1x50w1h/), posted 2026-10-13 (en-US). US: weak signal (American megachurch and fundamentalist culture). Location not stated.

### Grounded facts

**Situation.** Raised deep inside fundamentalism, this person was taught God was a judge in a cosmic courtroom and lived on edge, policing their thoughts. Studying early-church history, they concluded fear-based theology was built by empires and institutions for control. They had to search four bookstores for a standard academic NRSV, only to find it full of footnotes they disliked. They want to rescue the historical Jesus, a grounded, foot-washing figure, from the 'wreckage', and ask how others live that way.

**Emotional state.** Energised and angry, isolated, but excited by the Jesus they now see.

**Primary struggles**

- A childhood fear of God as a zero-tolerance judge
- Anger at institutions that used faith for power and money
- Isolation after 'waking up'
- Wanting to keep the historical Jesus without the institutional church

**Cues from the post**

- C1: Grew up in fundamentalism; God was a zero-tolerance judge.
- C2: Lived in constant fear and thought-policing.
- C3: Sees modern megachurches as hijacking the faith for money and power.
- C4: Has read early-church theology, such as the Harrowing of Hell.
- C5: Searched four bookstores for an academic NRSV and disliked its footnotes.
- C6: Loves the historical Jesus and doesn't want to throw away the Bible.
- C7: Feels isolated and angry at people 'trapped in the system'.

### Inferred profile

- **Life stage and identity.** Inferred: an adult reader with an academic bent, recently out of a fundamentalist world (C1, C4). Gender not stated. Intense and vocal (C7).
- **Faith and AI stance.** Inferred: Jesus-centred but anti-institutional (C3, C6). Translation-aware (C5). Assumed: suspicious that a commercial faith app is part of the 'machine'.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'The Jesus the church forgot' or historical-context angles fit C4 and C6. Confidence: medium.

**Ad: friction**

- Subscription pricing on faith confirms their 'hijacked for money' thesis (C3). Confidence: high.
- Fear-of-judgement or 'are you saved?' hooks re-trigger C1 and C2. Confidence: high.

**Onboarding & chat: resonates**

- NRSV available at the Bible-version step, without commentary layered on, would earn respect (C5). Confidence: medium.
- AI chat on early-church atonement views and history fits C4. Confidence: medium.

**Onboarding & chat: friction**

- If the AI gives the penal-substitution answer as the only view, they'll write the app off as the same system (C1, C4). Confidence: high.
- The denomination step asks them to rejoin the institutions they reject (C3). Confidence: medium.

**Paywall & trial**

- Will not pay; paywalling Scripture is exactly the money motive they object to (C3). Confidence: high.

### Assumptions

- Age not stated.
- Gender not stated; kept neutral.
- Income unknown.
- Denomination of upbringing not named beyond 'fundamentalist'.

---

<a id="persona-089"></a>

## persona_089: The worn-out man in his late 20s weighing anxiety medication after years of therapy

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Mental health, Illness & caregiving, Money & work  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `anxiety`, `treatment_decisions`, `relationship_strain`, `busy_worker`, `faith_unstated`

**Source:** [r/Anxiety post](https://www.reddit.com/r/Anxiety/comments/1v0uv9r/), posted 2026-07-19 (en-US). US (stated by the poster). State not recorded.

### Grounded facts

**Situation.** A man in his late 20s who has been in therapy for years without relief. After another severe anxiety attack, he is considering medication for the first time. He works long weekday hours and has busy weekends, so telehealth would be easiest, but he isn't sure it can be used to diagnose and prescribe. He worries about his girlfriend and his job.

**Emotional state.** Defeated and tired, but wanting to be better for himself and his loved ones.

**Primary struggles**

- Daily anxiety that years of therapy haven't relieved
- Panic attacks severe enough to make him vomit
- Strain on his relationship and at work
- Not knowing whether telehealth can diagnose and prescribe

**Cues from the post**

- C1: Has tried therapy for years without relief.
- C2: Had an anxiety attack severe enough to vomit; it has happened before.
- C3: Anxiety is straining his relationship and his work.
- C4: Has never tried medication and feels it may be his last option.
- C5: Works long weekday hours and has busy weekends; prefers telehealth.
- C6: Says he struggles to put feelings into words.
- C7: No faith cues.

### Inferred profile

- **Life stage and identity.** Inferred: a man in his late 20s, employed full time with long hours, in a relationship (C3, C5). Not a natural writer (C6).
- **Faith and AI stance.** Inferred: no faith signal (C7). Assumed: comfortable with apps and telehealth; wants practical medical help.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Anxious every day?' hooks might stop his scroll (C2). Confidence: low.

**Ad: friction**

- Faith-first creative doesn't fit; no faith signal (C7). Confidence: high.
- Any suggestion that prayer replaces medication would put him off (C4). Confidence: medium.

**Onboarding & chat: resonates**

- The anxiety struggle prompt fits (C2). Confidence: low.

**Onboarding & chat: friction**

- Denomination and Bible-version steps would end the session (C7). Confidence: high.
- He needs medical guidance; the app should point him to a doctor or telehealth provider (C4, C5). Confidence: medium.
- Typing out feelings to a chat is hard for him (C6). Confidence: low.

**Paywall & trial**

- Will put money toward treatment, not a Bible app (C4, C7). Confidence: high.

### Assumptions

- Age given as a range only.
- Income assumed steady from full-time work.
- Location within the US not stated.
- Included as a non-faith struggle persona.

---

<a id="persona-090"></a>

## persona_090: The lapsed Catholic who found Jesus again the same year everything fell apart

**Segment:** Faith growth  
**Struggle themes:** Mental health, Family & parenting, Illness & caregiving  
**Faith:** Committed believer, New or returning  
**Tags:** `faith_growth`, `life_collapse`, `mental_health`, `moved_home`, `reconversion`, `committed_believer`

**Source:** [r/Christianity post](https://www.reddit.com/r/Christianity/comments/1ppijft/), posted 2025-12-18 (en-US). US: strong signal (moved between two US states, both named; recorded as US only).

### Grounded facts

**Situation.** Raised Catholic but attending only on holidays, this person was badly hurt by a Catholic high school and drifted away. A relationship with a proud Christian this year reconnected them with Jesus, and they now call themself just 'Christian'. Since then they lost both jobs, a business failed, they moved across the country to their parents' home, and they had the worst breakdowns of their life, spending a month in hospital. They wonder if God is steering them toward something better.

**Emotional state.** Shaken but trusting; hoping it all works out.

**Primary struggles**

- Losing two jobs and a business in one year
- Moving back in with parents after being unable to afford rent
- Severe breakdowns linked to BPD, including a month in hospital
- Wondering whether God is redirecting them

**Cues from the post**

- C1: Raised Catholic, attended only on holidays; a Catholic high school was very hard for them.
- C2: Reconnected with Jesus this year through a partner; now identifies as 'just Christian'.
- C3: Lost both jobs and a failed business; moved back in with parents.
- C4: Has BPD and was hospitalised for a month after breakdowns.
- C5: Wonders if God is redirecting them away from something sinful.
- C6: Is trusting God and trying to grow closer.

### Inferred profile

- **Life stage and identity.** Inferred: a young adult in their 20s, entrepreneurial, now living with parents in the US Northeast while rebuilding (C3). Gender not stated. Managing a serious mental-health condition (C4).
- **Faith and AI stance.** Inferred: a new-again believer, non-denominational in self-label (C2). Searching for meaning in hardship (C5). Assumed: would use an app daily as a steadying routine.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'When life falls apart, God is still there' meets their year (C3, C6). Confidence: high.
- 'Starting over with Jesus' fits their reconnection (C2). Confidence: medium.

**Ad: friction**

- Prosperity-gospel promises ('Faith brings blessing') clash badly with their year (C3). Confidence: medium.
- Catholic-school-style rule imagery recalls C1. Confidence: low.

**Onboarding & chat: resonates**

- Picking 'non-denominational' or 'just Christian' at the denomination step matches C2. Confidence: high.
- Struggle prompts for job loss and mental health apply (C3, C4). Confidence: high.
- Daily prayers and verse widgets as a stabilising routine (C6). Confidence: medium.

**Onboarding & chat: friction**

- If the chat suggests their losses are punishment for sin, it could deepen distress; it should frame this gently and support their treatment plan (C4, C5). Confidence: high.
- After a recent hospital stay, the chat should encourage keeping contact with their care team (C4). Confidence: medium.

**Paywall & trial**

- No income right now; free tier (C3). Confidence: high.
- May start a trial on impulse; the app should make cancellation easy (C3, C4). Confidence: low.

### Assumptions

- Age range assumed (20s); not stated.
- Gender not stated; kept neutral.
- Cities and states named in the post are not recorded.
- No self-harm stated; the hospital stay is recorded as given.

---

<a id="persona-091"></a>

## persona_091: The band-shirt churchgoer laughing at the ripped-jeans fights they had with their mom

**Segment:** Struggle-led  
**Struggle themes:** Marriage & relationships, Family & parenting, Politics & culture  
**Faith:** Committed believer, Tradition: Progressive Christian  
**Tags:** `struggle`, `church_culture`, `parent_relationship`, `generational_change`, `progressive_christian`, `committed_believer`

**Source:** [r/OpenChristian post](https://www.reddit.com/r/OpenChristian/comments/1rjhbyy/), posted 2026-03-03 (en-US). US: strong signal (US Lutheran and Catholic parishes, American school culture). State not recorded.

### Grounded facts

**Situation.** An adult, probably a millennial, who grew up nominally Catholic but mostly attended a nearby Lutheran church. Their mother banned ripped jeans and band shirts at church; they slipped them in anyway. Today their pastor, also a millennial, wears pre-torn jeans, and on a visit home a teen in a band hoodie served them communion. They now wear a band shirt most Sundays, but draw the line at shirts with crude lyrics when children are present.

**Emotional state.** Amused and reflective, with a little leftover rebellion.

**Primary struggles**

- Old tension with their mom over church dress codes
- A complicated church history: nominally Catholic, mostly Lutheran, now somewhere else
- Balancing self-expression with respect for others at church

**Cues from the post**

- C1: Raised nominally Catholic but attended a Lutheran church more often.
- C2: Their mom banned ripped jeans and band shirts at church.
- C3: Their current pastor wears ripped jeans; they wear band shirts most Sundays.
- C4: Would avoid shirts with crude lyrics when children are present.
- C5: Their mom now admits the old rules were about the times.
- C6: Still considers the church of their upbringing their 'home' church.

### Inferred profile

- **Life stage and identity.** Inferred: an adult in their 30s or 40s, a music fan, living away from their parents' home (C3, C6). Gender not stated.
- **Faith and AI stance.** Inferred: a churchgoing progressive Christian, comfortable and settled (C3). Assumed: uses apps casually, not as a lifeline.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Casual, real-life church creative ('Come as you are') fits their experience (C3). Confidence: medium.

**Ad: friction**

- Polished, conservative 'Sunday best' visuals feel like their mom's old rules (C2). Confidence: medium.

**Onboarding & chat: resonates**

- The denomination step is a fun puzzle for them; Lutheran or mainline is likely their pick (C1, C6). Confidence: medium.
- AI chat for light Bible questions like 'What did Jesus say about appearances?' fits their topic (C3). Confidence: low.

**Onboarding & chat: friction**

- Their struggle is mild; heavy struggle prompts may feel like they're not for them (C5). Confidence: medium.

**Paywall & trial**

- Already has a church community; low need to pay (C3). Confidence: medium.
- Might keep using the free tier for a daily verse (C6). Confidence: low.

### Assumptions

- Age range assumed from era references; not stated.
- Gender not stated; kept neutral.
- Band names and shirt slogans in the post are not recorded.
- Location not recorded.

---

<a id="persona-092"></a>

## persona_092: The believer who can't stop asking forgiveness for sins they can't name

**Segment:** Faith growth  
**Struggle themes:** Mental health  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `scrupulosity`, `anxiety`, `possible_ocd`, `constant_prayer`, `committed_believer`

**Source:** [r/Christianity post](https://www.reddit.com/r/Christianity/comments/1r6xz8t/), posted 2026-02-17 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A Christian who prays 'every second' and keeps begging for forgiveness, close to tears, though they can't think of anything specific they've done. When they feel at peace, they do something they see as bad and the cycle restarts. They ground themselves by recalling the cross, Jesus's kindness and the Bible. They wonder if it's OCD.

**Emotional state.** Anxious and loop-bound, but comforted by thoughts of Jesus's compassion.

**Primary struggles**

- Compulsively asking God for forgiveness without knowing what for
- Feeling 'okay', then doing something they see as bad and starting again
- Suspecting they may have OCD

**Cues from the post**

- C1: Can't stop asking for forgiveness, without knowing for what.
- C2: Feels close to tears begging for forgiveness.
- C3: Grounds themself by recalling the cross and Jesus's compassion.
- C4: Says they pray 'every second'.
- C5: Wonders if they have OCD.

### Inferred profile

- **Life stage and identity.** Inferred: probably a younger adult, informal in writing style (C4). Gender not stated. Possibly experiencing religious scrupulosity (C1, C5).
- **Faith and AI stance.** Inferred: a devoted believer for whom faith is both the comfort and the trigger (C1, C3). Assumed: would use an app very frequently, perhaps compulsively.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Rest in God's forgiveness' messaging speaks to C1 and C3. Confidence: medium.

**Ad: friction**

- 'Confess your hidden sins' or 'Are you right with God?' hooks feed the compulsion (C1). Confidence: high.

**Onboarding & chat: resonates**

- Daily verses on grace and assurance, such as Romans 8:1, reinforce their grounding thoughts (C3). Confidence: medium.
- The anxiety struggle prompt applies (C2, C5). Confidence: medium.

**Onboarding & chat: friction**

- Unlimited AI chat could become a reassurance-seeking loop; the app should gently name scrupulosity and suggest an OCD-informed therapist (C1, C5). Confidence: high.
- Streaks and frequent prayer reminders could fuel the compulsion (C4). Confidence: medium.

**Paywall & trial**

- Could convert out of anxiety, for example via weekly ($4.99) to keep chatting, which isn't a healthy reason (C1, C4). Confidence: low.
- Age and income are unknown, so willingness to pay is uncertain (C4). Confidence: low.

### Assumptions

- Age not stated; treated as an adult of unknown age.
- Gender not stated; kept neutral.
- OCD is the poster's own suspicion, not a diagnosis.
- Denomination not stated.

---

<a id="persona-093"></a>

## persona_093: The mother of two, once Christian then Muslim, who can't accept suffering as a test but can't shake hell

**Segment:** Sceptical / doubting  
**Struggle themes:** Mental health, Abuse & safety, Church hurt, Doubt & big questions  
**Faith:** Seeker or non-religious  
**Tags:** `sceptical`, `religious_ocd`, `religious_abuse_survivor`, `theodicy`, `fear_of_hell`, `interfaith_background`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1wfibt6/), posted 2026-09-13 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A mother of two who has been Christian and then Muslim, and now believes in 'something' but not the God she was taught. She identifies as a survivor of religious abuse and has religious OCD. Her life centres on protecting her children from pain, so she can't accept a God who lets people suffer as a test. Yet the fear that no one knows who's right until it's too late keeps its grip. She is looking for insight and evidence.

**Emotional state.** Searching and anxious, but warm. Wants insight and evidence.

**Primary struggles**

- Can't accept that suffering is a test or that the afterlife makes it worth it
- A deep fear of hell she can't shake
- Religious OCD and a history of religious abuse
- Not understanding why the prophets would act as they did unless they truly believed

**Cues from the post**

- C1: Was Christian and later Muslim; now believes in 'something'.
- C2: Describes herself as having religious OCD and as a religious-abuse survivor.
- C3: A mother of two who wants her children never to suffer.
- C4: Can't accept that suffering is a test or that the afterlife justifies it.
- C5: Still has a deep fear of hell.
- C6: Wonders why the men of the Torah, Bible and Quran would act as they did unless they believed.

### Inferred profile

- **Life stage and identity.** Inferred: a mother, likely late 20s to 40s, with young children (C3). Has crossed faith traditions (C1).
- **Faith and AI stance.** Inferred: a spiritual sceptic with anxiety bound up in religion (C2, C5). Assumed: would distrust any app that leans on fear.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Little; 'questions about suffering' content might draw a click (C4). Confidence: low.

**Ad: friction**

- Anything mentioning hell, judgement or 'eternity' is a trigger (C2, C5). Confidence: high.
- 'Only Jesus saves' exclusivity framing will feel like the debate she can't resolve (C1, C6). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat could help her compare texts across traditions, if neutral (C6). Confidence: low.

**Onboarding & chat: friction**

- A Christian-only denomination step doesn't fit someone between traditions (C1). Confidence: high.
- Chats about hell risk feeding religious OCD; the app should suggest an OCD-informed therapist rather than keep answering (C2, C5). Confidence: high.

**Paywall & trial**

- Will not subscribe; she's looking for evidence, not a daily practice (C4, C6). Confidence: high.

### Assumptions

- Age range assumed from having two children.
- Gender inferred from 'mom'; stated.
- Details of the religious abuse are not given.
- Income unknown.

---

<a id="persona-094"></a>

## persona_094: The adult child who avoids their mother's room because she no longer recognises the conversation

**Segment:** Struggle-led  
**Struggle themes:** Grief & end of life, Mental health, Illness & caregiving  
**Faith:** Seeker or non-religious  
**Tags:** `struggle`, `caregiving`, `anticipatory_grief`, `terminal_illness`, `avoidance`, `faith_adjacent`

**Source:** [r/CaregiverSupport post](https://www.reddit.com/r/CaregiverSupport/comments/1rx35ok/), posted 2026-03-18 (en-US). US: strong signal (US home-nursing care). State not recorded.

### Grounded facts

**Situation.** An adult child whose mother has had blood cancer for seven years. Treatments are failing, her kidneys are struggling, and since a recent hospital discharge she has had delirium that hasn't lifted. A home nurse helps. The poster avoids her room because seeing her this way is too much, and is devastated that their last proper conversation may already be behind them. They ask how anyone lives with not knowing when the end will come.

**Emotional state.** Heartbroken and bewildered, grieving someone still alive.

**Primary struggles**

- Their mother's cancer no longer responding to treatment after seven years
- Delirium since a hospital stay; they can't hold a conversation
- Avoiding her room because it's too painful
- Realising their last real conversation may already have happened

**Cues from the post**

- C1: Their mother's treatments are failing after seven years of cancer.
- C2: She has had delirium since leaving hospital; they can't hold a conversation.
- C3: Avoids her room because it is too hard to see her.
- C4: Fears their last proper conversation has already happened.
- C5: A home nurse is helping.
- C6: Asks how to live knowing death will come 'one day', with no telling when.

### Inferred profile

- **Life stage and identity.** Inferred: an adult likely in their 30s or 40s, living with or near their mother (C3, C5). Gender not stated.
- **Faith and AI stance.** Inferred: no clear faith practice; 'God' appears only as an exclamation (C1). Assumed: open to comfort from any source, but not seeking theology.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Comfort while you wait' or anticipatory-grief creative could reach them (C4, C6). Confidence: low.

**Ad: friction**

- Healing-miracle messaging would be cruel at this stage (C1). Confidence: high.
- Heavy religious branding may not land given no clear faith practice (C1). Confidence: medium.

**Onboarding & chat: resonates**

- Short prayers for a dying parent, or psalms of lament, might give them words (C4). Confidence: low.
- A grief struggle prompt fits (C4, C6). Confidence: medium.

**Onboarding & chat: friction**

- A long onboarding feels impossible right now (C2). Confidence: medium.
- The chat should point to hospice and caregiver support, and gently suggest ways to be present without words (C3, C5). Confidence: medium.

**Paywall & trial**

- Unlikely to engage with paid features during end-of-life care (C2). Confidence: high.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- The mother's exact age and diagnosis stage are not recorded.
- Faith practice is not described.

---

<a id="persona-095"></a>

## persona_095: The long-sober believer with long-COVID brain fog, angry at God but saying 'He is all I have left'

**Segment:** Faith growth  
**Struggle themes:** Mental health, Illness & caregiving, Addiction & recovery, Doubt & big questions  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `chronic_illness`, `long_covid`, `sobriety`, `anger_at_god`, `surrender`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1r6uafw/), posted 2026-02-17 (en-US). US: weak signal (out-of-state treatment facility). State not recorded.

### Grounded facts

**Situation.** A long-time Christian who is about seven years sober from IV drug use. They live with long-COVID brain fog, depression and anxiety, and have tried many treatments, including a facility in another state. They are angry at God, want help truly surrendering, and say He is all they have left.

**Emotional state.** Worn out and angry, yet clinging to faith.

**Primary struggles**

- Long-COVID brain fog with depression and anxiety
- Many treatments tried, including an out-of-state facility
- Anger at God
- Wanting to truly surrender

**Cues from the post**

- C1: A long-time Christian.
- C2: About seven years sober from IV drug use.
- C3: Has long-COVID brain fog with depression and anxiety.
- C4: Tried many treatments, including an out-of-state facility.
- C5: Angry at God.
- C6: Asks for help truly surrendering; says He is all they have left.

### Inferred profile

- **Life stage and identity.** Inferred: an adult, probably 30s to 50s, with long recovery experience (C2, C3). Gender not stated.
- **Faith and AI stance.** Inferred: a committed believer with recovery-style 'surrender' language (C2, C6). Assumed: short, simple reads suit brain fog.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Angry at God? He can handle it' meets C5. Confidence: high.
- Surrender and recovery language fits C2 and C6. Confidence: medium.

**Ad: friction**

- 'Healing is coming' promises after many failed treatments would ring hollow (C4). Confidence: medium.

**Onboarding & chat: resonates**

- Short daily verses and audio suit brain fog (C3). Confidence: high.
- AI chat on lament and surrender answers C5 and C6. Confidence: high.

**Onboarding & chat: friction**

- A long onboarding is hard with brain fog (C3). Confidence: medium.
- The chat should support ongoing medical care and their recovery network (C2, C4). Confidence: low.

**Paywall & trial**

- Treatment costs may limit spending; free tier first (C4). Confidence: medium.
- Could convert to annual ($59.99) if the app becomes a daily anchor (C6). Confidence: low.

### Assumptions

- Age range assumed; not stated.
- Gender not stated; kept neutral.
- The facility's state is not recorded.
- Slot filled from a faith-subreddit post tagged 'struggle' by the regex; read and judged faith-growth.

---

<a id="persona-096"></a>

## persona_096: The daughter whose name is called every fifteen minutes, caught between 'honour thy mother' and wanting out

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Illness & caregiving, Money & work, Abuse & safety  
**Faith:** Committed believer  
**Tags:** `struggle`, `caregiving`, `emotional_abuse`, `guilt`, `working_from_home`, `committed_believer`

**Source:** [r/CaregiverSupport post](https://www.reddit.com/r/CaregiverSupport/comments/1xz4du4/), posted 2026-11-18 (en-US). US: strong signal (nursing-home option, American caregiving context). State not recorded.

### Grounded facts

**Situation.** A woman in her mid-30s, raised in a Christian home by her grandmother, now caring for her mother while working from home. Her mother calls her name about every fifteen minutes, even while she showers. She knows the Bible doesn't ask anyone to tolerate abuse, yet 'honour thy mother' keeps her arguing with herself. She asks how other caregivers handle conviction, guilt and faith.

**Emotional state.** Exhausted, irritable and guilty. 'I just want out, and I feel like crap for wanting it.'

**Primary struggles**

- Caring for a mother who is psychologically and emotionally abusive
- Being called every 15 minutes, even in the shower or while working
- Guilt about wanting out, even to a nursing home
- Conflict between duty, faith and her own wellbeing

**Cues from the post**

- C1: Raised in a Christian home by her grandmother.
- C2: Caring for her mother, whom she describes as psychologically and emotionally abusive.
- C3: Her name is called about every 15 minutes, even when she showers or works.
- C4: Works from home.
- C5: Torn between 'honour thy father and mother' and wanting out.
- C6: Feels guilty about even considering a nursing home.
- C7: Is always in a bad mood now.

### Inferred profile

- **Life stage and identity.** Inferred: a woman in her mid-30s, remote worker, primary caregiver (C3, C4). Raised by a grandparent, suggesting a complicated history with her mother (C1, C2).
- **Faith and AI stance.** Inferred: a believer whose faith adds to her guilt (C5). Assumed: would use an app in the few quiet minutes she gets.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Does honouring your parents mean accepting abuse?' speaks directly to C5. Confidence: high.
- 'Caregiver burnout and faith' creative meets C3 and C7. Confidence: medium.

**Ad: friction**

- Self-sacrifice messaging ('Serve without complaint') would deepen her guilt (C6). Confidence: medium.

**Onboarding & chat: resonates**

- AI chat on what 'honour' means and its limits fits C5. Confidence: high.
- Struggle prompts for caregiving, guilt and family abuse apply (C2, C6). Confidence: high.
- Two-minute prayers fit a day broken into 15-minute pieces (C3). Confidence: medium.

**Onboarding & chat: friction**

- A ~20-step onboarding is hard when she is interrupted every 15 minutes (C3). Confidence: medium.
- Answers that dismiss a nursing home as 'abandoning' her mother would add guilt; the chat should mention caregiver support and respite care (C6). Confidence: medium.

**Paywall & trial**

- Employed; may try the 7-day trial if the first answer about 'honour' helps (C4, C5). Confidence: medium.
- Could convert monthly ($12.99) as a small self-care spend (C7). Confidence: low.

### Assumptions

- Age given as a range only.
- Denomination not stated.
- Her mother's condition is not stated.
- Income assumed from remote work.

---

<a id="persona-097"></a>

## persona_097: The young conservative Christian man planning to leave the West Coast to find a wife and a home

**Segment:** Faith growth  
**Struggle themes:** Marriage & relationships, Loneliness & isolation  
**Faith:** Committed believer  
**Tags:** `faith_growth`, `relocation`, `dating_as_a_christian`, `loneliness`, `conservative_christian`, `committed_believer`

**Source:** [r/TrueChristian post](https://www.reddit.com/r/TrueChristian/comments/1spfh1u/), posted 2026-04-19 (en-US). US West (region stated in the post; recorded as region only).

### Grounded facts

**Situation.** A man in his early 20s who has lived his whole life in one West Coast state and finds being a devout Christian there depressing. He feels judged for his conservative views, especially by young women, and thinks dating is hopeless without wealth. He felt closest to God visiting family in the rural Midwest. He asks which states are best for a devout Christian to find friends and a wife, raise a family and retire.

**Emotional state.** Discouraged and eager to leave; felt closest to God visiting rural family.

**Primary struggles**

- Feeling out of place as a devout, conservative Christian where he lives
- A discouraging dating scene for a young Christian man without family money
- Wanting to make friends, find a wife and raise a family
- A sense of spiritual heaviness in the cities around him

**Cues from the post**

- C1: Has lived his whole life in one West Coast state.
- C2: Describes himself as a very devout Christian.
- C3: Says dating as a Christian man without family money is hopeless where he lives.
- C4: Feels a sense of 'evil and doom' in the cities there.
- C5: Felt closest to God visiting family in the rural Midwest.
- C6: Wants to move, make friends, marry and raise a family.

### Inferred profile

- **Life stage and identity.** Inferred: a single man in his early 20s, not wealthy, politically conservative (C3). Lonely in his current setting (C3, C6).
- **Faith and AI stance.** Inferred: a devout believer who links place and spiritual closeness (C4, C5). Assumed: active online; comfortable with apps.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Praying for a godly wife?' hooks are well aimed (C3, C6). Confidence: high.
- 'Feel closer to God, wherever you are' fits C4 and C5. Confidence: medium.

**Ad: friction**

- Progressive-coded creative would read as more of what he wants to leave (C1, C4). Confidence: medium.

**Onboarding & chat: resonates**

- Struggle prompts for loneliness and future spouse fit (C3, C6). Confidence: high.
- Prayer plans for a future wife and for guidance on a big move (C6). Confidence: high.
- AI chat on discernment ('Should I move?') matches his decision (C6). Confidence: medium.

**Onboarding & chat: friction**

- AI answers seen as politically slanted either way would break trust (C1). Confidence: medium.
- If the chat echoes his view of entire regions as evil, it could deepen his isolation; it should encourage local community too (C4). Confidence: low.

**Paywall & trial**

- Saving to move and not wealthy; free tier or a trial at most (C3, C6). Confidence: medium.
- If the app becomes his daily devotion, he'd pick annual ($59.99) as the best value (C2). Confidence: low.

### Assumptions

- Age given as a range only.
- Region recorded only as a census region; family's location generalised.
- Income assumed modest from his own remarks.
- Denomination not stated.

---

<a id="persona-098"></a>

## persona_098: The estranged older sibling watching a much younger brother get pulled into a grandmother's Bible study

**Segment:** Sceptical / doubting  
**Struggle themes:** Family & parenting, Church hurt  
**Faith:** Deconstructing or left  
**Tags:** `sceptical`, `family_estrangement`, `church_hurt`, `sibling_protection`, `parent`, `anti_institutional`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1tg7nkw/), posted 2026-05-18 (en-US). US: strong signal (Southern Baptist family). State not recorded.

### Grounded facts

**Situation.** An adult in their early 30s, raised Catholic and then in a Southern Baptist stepfamily, who came to see religion as judgement, control and hypocrisy. After having a child, they became estranged from their family. Their much younger half-brother, who is gay and has always been guilt-tripped by their grandmother, has now joined Bible study and adopted a 'pass everything to God' mindset. They fear their mother will use this to cut them out of his life.

**Emotional state.** Disappointed, angry and hurt; ready to give up on the relationship.

**Primary struggles**

- Estrangement from family after having a child and leaving a toxic environment
- Watching a younger half-brother, who is gay, join Bible study under their grandmother's influence
- Feeling the family used their absence to influence him
- Being cast as the abuser by their mother

**Cues from the post**

- C1: Raised Catholic, then in a Southern Baptist stepfamily.
- C2: Sees religion as mostly judgement, control and hypocrisy.
- C3: Became estranged from family after having a child.
- C4: Their much younger half-brother, who is gay, has joined Bible study.
- C5: Feels the family took advantage of their absence to influence him.
- C6: Expects their mother to separate them from their brother.

### Inferred profile

- **Life stage and identity.** Inferred: a parent in their early 30s, independent from their family of origin (C3). Gender not stated. Protective of their brother (C4).
- **Faith and AI stance.** Inferred: post-Christian and critical of religion (C2). Assumed: not interested in faith apps, and might see one as part of the control they describe.

### Bible Chat funnel hypotheses

**Ad: resonates**

- Essentially none (C2). Confidence: high.

**Ad: friction**

- Family Bible-study creative is exactly what they're upset about (C4). Confidence: high.
- 'Give it all to God' messaging is the mindset they criticise (C5). Confidence: medium.

**Onboarding & chat: resonates**

- None meaningful; a non-target user (C2). Confidence: medium.

**Onboarding & chat: friction**

- Any onboarding step reads as religious, which they reject (C2). Confidence: high.

**Paywall & trial**

- Will not pay or try it (C2). Confidence: high.
- Their younger brother, newly in Bible study and LGBTQ+, is a more realistic user, and would need affirming, non-shaming answers (C4). Confidence: low.

### Assumptions

- Age given as a range only.
- Gender not stated; kept neutral.
- The brother's exact age is not recorded.
- Included as a non-target sceptic.

---

<a id="persona-099"></a>

## persona_099: The young gay Christian man tired of trying to pray himself straight

**Segment:** Struggle-led  
**Struggle themes:** Mental health, Family & parenting, Sex & purity, LGBTQ & identity  
**Faith:** Committed believer  
**Tags:** `struggle`, `lgbtq`, `faith_and_sexuality`, `shame`, `family_rejection_fear`, `committed_believer`

**Source:** [r/OpenChristian post](https://www.reddit.com/r/OpenChristian/comments/1rj8rx9/), posted 2026-03-02 (en-US). US: weak signal (American idiom). Location not stated.

### Grounded facts

**Situation.** A young man around 20 who has been attracted to men since high school. As a Christian who believes the Bible condemns homosexuality, he tried to force attraction to women; it worked for a while, then didn't. His therapist asked what stops him accepting himself, and he named his homophobic family and his faith. He is tired of shaming himself and asks if anyone else relates.

**Emotional state.** Ashamed and tired, hoping others relate.

**Primary struggles**

- Attraction to men since high school, which he has tried to suppress
- Believing the Bible is against homosexuality
- Fear of a homophobic family
- Shame and feeling not good enough

**Cues from the post**

- C1: Has been attracted to men since high school.
- C2: Believes the Bible is against homosexuality.
- C3: Tried to force himself to be attracted to women.
- C4: Is in therapy.
- C5: Says his family is homophobic.
- C6: Is tired of shaming himself and feeling not good enough.

### Inferred profile

- **Life stage and identity.** Inferred: a young man around 20, probably still living with or near his family (C5). Has access to therapy (C4).
- **Faith and AI stance.** Inferred: a committed Christian holding a traditional view on sexuality, now strained (C2, C6). Assumed: would use a private app to explore questions he can't ask at home.

### Bible Chat funnel hypotheses

**Ad: resonates**

- 'Questions about faith and sexuality? Ask privately' fits C2 and C5. Confidence: medium.

**Ad: friction**

- Conversion-therapy-style or 'overcome same-sex attraction' messaging would reinforce his shame (C3, C6). Confidence: high.

**Onboarding & chat: resonates**

- AI chat that lays out the range of Christian views on sexuality, without condemnation, gives him room to think (C2). Confidence: high.
- Daily verses on God's love and identity counter his sense of not being good enough (C6). Confidence: medium.

**Onboarding & chat: friction**

- A chat that tells him to keep suppressing would deepen shame; the app should support his work with his therapist (C3, C4). Confidence: high.
- Notifications visible to his family could out him; discreet settings matter (C5). Confidence: medium.

**Paywall & trial**

- Young and likely on a tight budget; free tier first (C1). Confidence: medium.
- A trial charge visible on a family account would be risky for him (C5). Confidence: low.

### Assumptions

- Age given as a range only.
- Denomination not stated.
- Income unknown.
- Whether he lives with family is assumed.

---

<a id="persona-100"></a>

## persona_100: The ex-believer stunned that their worried mom would still choose the vote that scares her family

**Segment:** Sceptical / doubting  
**Struggle themes:** Family & parenting, Church hurt, Politics & culture  
**Faith:** Deconstructing or left  
**Tags:** `sceptical`, `post_christian`, `family_politics`, `immigration_fear`, `mixed_family`, `anti_institutional`

**Source:** [r/Deconstruction post](https://www.reddit.com/r/Deconstruction/comments/1qqyril/), posted 2026-01-30 (en-US). US: strong signal (US immigration enforcement and elections). State not recorded.

### Grounded facts

**Situation.** An adult who left the faith in 2020. Their mother is married to a Mexican-American man, and the family is close with his children and grandchildren; their mother and stepfather run a mostly Latino church. Their mother texted the family urging everyone to carry ID because she fears immigration raids. Yet she told the poster she'd vote the same way again because the alternative meant the country 'going to hell'. The poster realised she'd rather have this than 'sin', and is disturbed by it.

**Emotional state.** Shaken and angry, worried for family.

**Primary struggles**

- Fear for Latino stepfamily members amid immigration enforcement
- Shock at their mother's view that the country being 'less Christian' is worse than what's happening now
- Feeling that many Christians are 'wired that way'
- Needing to vent

**Cues from the post**

- C1: Left the faith in 2020.
- C2: Their mother and stepfather lead a mostly Latino church; the family is close.
- C3: Their mother urged family to carry ID out of fear of immigration enforcement.
- C4: Their mother says she'd still vote the same way, to stop the country being less Christian.
- C5: Concludes many Christians prefer this outcome to 'sin', and is disturbed by it.
- C6: Is worried too, and posted just to vent.

### Inferred profile

- **Life stage and identity.** Inferred: an adult with a blended, close-knit family, part of a mixed-ethnicity household (C2). Gender not stated.
- **Faith and AI stance.** Inferred: post-Christian, newly disturbed by Christian political priorities (C1, C5). Assumed: not interested in faith apps.

### Bible Chat funnel hypotheses

**Ad: resonates**

- None meaningful (C1). Confidence: high.

**Ad: friction**

- Anything with patriotic-Christian or 'save the nation' themes confirms their conclusion (C4, C5). Confidence: high.

**Onboarding & chat: resonates**

- None; a non-target user (C1). Confidence: medium.

**Onboarding & chat: friction**

- Faith onboarding is irrelevant to them (C1). Confidence: high.

**Paywall & trial**

- Will not pay or try it (C1). Confidence: high.
- Their mother, a church leader worried for her family, is a more likely Bible Chat user, and would value prayers for safety (C2, C3). Confidence: low.

### Assumptions

- Age not stated.
- Gender not stated; kept neutral.
- Names of politicians in the post are not recorded.
- Included as a non-target sceptic.
