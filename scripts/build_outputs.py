"""Build reviewer-friendly views of output/personas.json.

Writes:
- output/index.html: one self-contained page (data embedded, no network or server needed)
  with live search, filters by segment, struggle theme, faith stance and subreddit, and
  clickable Reddit source links.
- output/personas.md: a Markdown reference of every persona.

The free-form `category_tags` are grouped into a few struggle themes and faith stances
(rules below) so they can be filtered; the original tags stay visible and clickable.
Run validate_personas.py first: this script only formats, it does not check.

Usage (from the repo root or scripts/):
    python scripts/build_outputs.py          # write both files, print a dataset summary
"""
import html
import json
import sys
from collections import Counter

from config import OUTPUT_DIR, PERSONAS_PATH
from io_utils import read_json

INDEX_PATH = OUTPUT_DIR / "index.html"
MARKDOWN_PATH = OUTPUT_DIR / "personas.md"

SEGMENT_LABELS = {"struggle": "Struggle-led", "faith_growth": "Faith growth",
                  "sceptical": "Sceptical / doubting"}

# Theme → tag substrings ("=tag" matches that tag exactly). A persona gets every theme
# any of its tags matches.
STRUGGLE_THEMES = {
    "Marriage & relationships": ["marriage", "newlywed", "dating", "divorce", "infidelity",
                                 "spouse", "engage", "relationship", "heartbreak", "in_law",
                                 "singleness", "reconciliation", "betrayal", "broken_trust",
                                 "mutual_harm", "deciding_to_leave", "bad_company",
                                 "gender_roles", "biblical_wife", "co_parenting"],
    "Grief & end of life": ["grief", "end_of_life", "terminal_illness", "fear_of_death"],
    "Mental health": ["anxiety", "depression", "ocd", "scrupulosity", "bipolar", "panic",
                      "mental_health", "insomnia", "burnout", "perfectionism", "adhd",
                      "neurodivergen", "therapy", "medication", "shame", "guilt", "anger",
                      "resentment", "avoidance", "comparison", "loss_of_purpose",
                      "eating_disorder",
                      "life_collapse"],
    "Loneliness & isolation": ["loneliness", "isolation", "friendship", "community_seeking"],
    "Family & parenting": ["family", "parent", "sibling", "child", "forced_religion",
                           "leaving_home", "moved_home", "expectant_father", "stay_at_home",
                           "special_needs"],
    "Illness & caregiving": ["illness", "caregiv", "cancer", "chronic", "long_covid",
                             "disability", "health", "treatment", "medical"],
    "Money & work": ["financial", "debt", "job_loss", "career", "cost_of_living", "economic",
                     "housing", "gambling", "busy_worker", "working_from_home",
                     "church_employee", "young_professional", "generosity", "insurance"],
    "Sex & purity": ["sexual", "lust", "porn", "purity"],
    "Abuse & safety": ["abuse", "coerci", "controlling", "safety", "fear_for_safety"],
    "Addiction & recovery": ["addiction", "sobriety", "substance", "=recovery", "dui",
                             "gambling"],
    "Church hurt": ["church_hurt", "church_burnout", "rage_at_church", "church_exclusion",
                    "church_politics", "misogyny", "religious_trauma", "religious_abuse",
                    "spiritual_abuse", "anti_institutional", "performative", "pretending",
                    "church_reputation", "anger_at_christians", "legalism"],
    "Doubt & big questions": ["doubt", "theodicy", "unanswered_prayer", "fear_of_hell",
                              "rapture", "anger_at_god", "angry_at_god", "assurance",
                              "dryness", "lukewarm", "intellectual", "philosophical",
                              "historical_jesus", "scripture_question", "dreams", "signs",
                              "discernment", "pluralism"],
    "LGBTQ & identity": ["lgbtq", "sexuality_and_faith", "faith_and_sexuality"],
    "Politics & culture": ["politic", "immigration", "social_justice", "social_media",
                           "faith_and_culture", "generational", "racism"],
}

# Stance → tag substrings. Traditions are listed separately in the same filter.
FAITH_STANCES = {
    "Committed believer": ["committed_believer", "conservative_christian", "inclusive_believer",
                           "biblically_literate", "theologically_literate",
                           "spiritual_leadership", "church_leadership", "church_member",
                           "intercession", "constant_prayer", "testimony_sharer",
                           "progressive_christian"],
    "New or returning": ["new_believer", "returning", "reconversion", "renewed_faith",
                         "spiritual_return", "new_commitment"],
    "Wavering or doubting": ["faith_wavering", "doubt", "inconsistent_faith", "lukewarm",
                             "spiritual_dryness", "faith_reframing"],
    "Deconstructing or left": ["deconstruct", "post_christian", "post_faith",
                               "disaffiliation", "faith_loss", "former_", "lapsed"],
    "Seeker or non-religious": ["faith_adjacent", "faith_unstated", "agnostic", "non_religious",
                                "non_christian", "non_target", "seeker", "faith_curious",
                                "spiritual_seeking", "no_religious_upbringing",
                                "non_coercive"],
}
# Fallback when no tag gives a stance: phrases in inferred_profile.faith_and_ai_stance,
# checked in order. Personas matching none stay "Not stated".
FAITH_TEXT_FALLBACK = [
    ("post-christian", "Deconstructing or left"),
    ("anger at god", "Wavering or doubting"),
    ("sceptic", "Seeker or non-religious"),
    ("committed", "Committed believer"),
    ("believer", "Believer, practice unclear"),
    ("pray", "Believer, practice unclear"),
]
TRADITIONS = {
    "Catholic": ["catholic"], "Baptist": ["baptist"], "Latter-day Saint": ["latter_day_saint"],
    "Lutheran": ["lutheran"], "Charismatic / Pentecostal": ["charismatic", "pentecostal"],
    "Progressive Christian": ["progressive_christian"],
}


def match(tags: list, groups: dict) -> list:
    def hit(key: str, tag: str) -> bool:
        return tag == key[1:] if key.startswith("=") else key in tag
    return [name for name, keys in groups.items()
            if any(hit(k, tag) for tag in tags for k in keys)]


def faith_stance(p: dict) -> list:
    stances = match(p["category_tags"][1:], FAITH_STANCES)
    if stances:
        return stances
    text = p["inferred_profile"]["faith_and_ai_stance"].lower()
    return [next((label for phrase, label in FAITH_TEXT_FALLBACK if phrase in text), "Not stated")]


def enrich(personas: list) -> list:
    rows = []
    for p in personas:
        tags = p["category_tags"]
        rows.append({
            **p,
            "segment": tags[0],
            "themes": match(tags[1:], STRUGGLE_THEMES) or ["Other"],
            "faith": faith_stance(p) + [f"Tradition: {t}" for t in match(tags[1:], TRADITIONS)],
        })
    return rows


def hypotheses(p: dict) -> list:
    f = p["bible_chat_funnel_hypotheses"]
    return [
        ("Ad: resonates", f["ad_reaction"]["resonates_with"]),
        ("Ad: friction", f["ad_reaction"]["friction_or_rejection"]),
        ("Onboarding & chat: resonates", f["onboarding_and_chat_reaction"]["resonates_with"]),
        ("Onboarding & chat: friction", f["onboarding_and_chat_reaction"]["friction_or_rejection"]),
        ("Paywall & trial", f["paywall_and_trial_reaction"]["likely_behavior"]),
    ]


# --------------------------------------------------------------------------- Markdown

def md_escape(text: str) -> str:
    return text.replace("|", "\\|")


def build_markdown(rows: list) -> str:
    seg = Counter(r["segment"] for r in rows)
    out = [
        "# Bible Chat personas: reference",
        "",
        f"{len(rows)} US English personas, each grounded in one Reddit post from the study "
        "window (2025-12-03 to 2026-12-03 UTC). Generated from `output/personas.json` by "
        "`scripts/build_outputs.py`; do not edit by hand.",
        "",
        "Each persona keeps three layers apart: **grounded facts** (from the post only, cues "
        "`C1…`), the **inferred profile and assumptions**, and **funnel hypotheses** (each "
        "cites cues and a confidence).",
        "",
        "Segments: " + ", ".join(f"{SEGMENT_LABELS[k]} {seg[k]}" for k in SEGMENT_LABELS) + ".",
        "",
        "## Index",
        "",
        "| ID | Title | Segment | Subreddit | Posted (UTC) |",
        "|---|---|---|---|---|",
    ]
    for r in rows:
        sp = r["source_proof"]
        out.append(f"| [{r['persona_id']}](#{r['persona_id'].replace('_', '-')}) | "
                   f"{md_escape(r['title'])} | {SEGMENT_LABELS[r['segment']]} | "
                   f"{sp['subreddit']} | {sp['posted_date_utc']} |")
    for r in rows:
        sp, gf, ip = r["source_proof"], r["grounded_facts"], r["inferred_profile"]
        out += [
            "",
            "---",
            "",
            f'<a id="{r["persona_id"].replace("_", "-")}"></a>',
            "",
            f"## {r['persona_id']}: {r['title']}",
            "",
            f"**Segment:** {SEGMENT_LABELS[r['segment']]}  ",
            f"**Struggle themes:** {', '.join(r['themes'])}  ",
            f"**Faith:** {', '.join(r['faith'])}  ",
            f"**Tags:** {', '.join('`' + t + '`' for t in r['category_tags'])}",
            "",
            f"**Source:** [{sp['subreddit']} post]({sp['url']}), posted {sp['posted_date_utc']} "
            f"({sp['language']}). {sp['region_context']}",
            "",
            "### Grounded facts",
            "",
            f"**Situation.** {gf['situation_summary']}",
            "",
            f"**Emotional state.** {gf['emotional_state']}",
            "",
            "**Primary struggles**",
            "",
            *[f"- {s}" for s in gf["primary_struggles"]],
            "",
            "**Cues from the post**",
            "",
            *[f"- {c}" for c in gf["key_cues_from_post"]],
            "",
            "### Inferred profile",
            "",
            f"- **Life stage and identity.** {ip['life_stage_and_identity']}",
            f"- **Faith and AI stance.** {ip['faith_and_ai_stance']}",
            "",
            "### Bible Chat funnel hypotheses",
        ]
        for label, items in hypotheses(r):
            out += ["", f"**{label}**", "", *[f"- {h}" for h in items]]
        out += ["", "### Assumptions", "", *[f"- {a}" for a in r["assumptions"]]]
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- HTML

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bible Chat personas</title>
<style>
  :root {
    --bg: #f7f7f5; --panel: #ffffff; --ink: #1d1d1b; --muted: #6b6b66; --line: #e3e2dd;
    --accent: #2f5d8a; --chip: #eef1f5; --chip-on: #2f5d8a;
    --struggle: #b4543a; --faith_growth: #3b7d4f; --sceptical: #6d5a9c;
  }
  @media (prefers-color-scheme: dark) {
    :root { --bg: #161615; --panel: #1f1f1d; --ink: #ecebe7; --muted: #a09f99; --line: #33332f;
            --accent: #7fb0e0; --chip: #2a2c30; --chip-on: #4f86bb; }
  }
  * { box-sizing: border-box; }
  body { margin: 0; font: 15px/1.5 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
         background: var(--bg); color: var(--ink); }
  header { padding: 20px 28px 12px; border-bottom: 1px solid var(--line); background: var(--panel); }
  header h1 { margin: 0 0 4px; font-size: 20px; }
  header p { margin: 0; color: var(--muted); font-size: 13px; }
  .layout { display: grid; grid-template-columns: 290px 1fr; min-height: calc(100vh - 80px); }
  aside { padding: 18px 20px; border-right: 1px solid var(--line); background: var(--panel);
          position: sticky; top: 0; align-self: start; max-height: 100vh; overflow: auto; }
  main { padding: 18px 28px 40px; }
  input[type=search] { width: 100%; padding: 9px 11px; font: inherit; border-radius: 8px;
                       border: 1px solid var(--line); background: var(--bg); color: var(--ink); }
  h2.group { font-size: 12px; text-transform: uppercase; letter-spacing: .06em; color: var(--muted);
             margin: 18px 0 8px; }
  .chips { display: flex; flex-wrap: wrap; gap: 6px; }
  button.chip { font: inherit; font-size: 12.5px; padding: 3px 9px; border-radius: 999px;
                border: 1px solid var(--line); background: var(--chip); color: var(--ink); cursor: pointer; }
  button.chip[aria-pressed=true] { background: var(--chip-on); border-color: var(--chip-on); color: #fff; }
  button.chip .n { color: var(--muted); margin-left: 4px; font-size: 11px; }
  button.chip[aria-pressed=true] .n { color: #e6eef7; }
  .bar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;
         color: var(--muted); font-size: 13px; }
  button.link { font: inherit; font-size: 13px; background: none; border: 0; color: var(--accent);
                cursor: pointer; padding: 0; }
  .card { background: var(--panel); border: 1px solid var(--line); border-radius: 10px;
          margin-bottom: 10px; }
  .card > summary { list-style: none; cursor: pointer; padding: 12px 16px; }
  .card > summary::-webkit-details-marker { display: none; }
  .head { display: flex; gap: 10px; align-items: baseline; flex-wrap: wrap; }
  .pid { font: 12px ui-monospace, Consolas, monospace; color: var(--muted); }
  .title { font-weight: 600; }
  .meta { margin-top: 4px; font-size: 13px; color: var(--muted); display: flex; gap: 12px; flex-wrap: wrap; }
  .seg { font-size: 11.5px; font-weight: 600; padding: 1px 8px; border-radius: 999px; color: #fff; }
  .seg.struggle { background: var(--struggle); } .seg.faith_growth { background: var(--faith_growth); }
  .seg.sceptical { background: var(--sceptical); }
  a { color: var(--accent); }
  .body { padding: 2px 16px 16px; border-top: 1px solid var(--line); }
  .body h3 { font-size: 13px; text-transform: uppercase; letter-spacing: .05em; color: var(--muted);
             margin: 16px 0 6px; }
  .body h4 { font-size: 13.5px; margin: 10px 0 4px; }
  .body ul { margin: 4px 0; padding-left: 20px; }
  .body p { margin: 4px 0; }
  .tags { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 8px; }
  .tags button.chip { font-size: 11.5px; padding: 1px 7px; }
  .conf { font-size: 11px; font-weight: 600; padding: 0 6px; border-radius: 4px; margin-left: 4px;
          background: var(--chip); color: var(--muted); white-space: nowrap; }
  .empty { padding: 40px; text-align: center; color: var(--muted); }
  mark { background: #ffe58a; color: inherit; }
  @media (max-width: 820px) { .layout { grid-template-columns: 1fr; }
    aside { position: static; max-height: none; border-right: 0; border-bottom: 1px solid var(--line); } }
</style>
</head>
<body>
<header>
  <h1>Bible Chat personas</h1>
  <p>__N__ US English personas, each grounded in one Reddit post (2025-12-03 to 2026-12-03 UTC).
     Facts come from the post only; inferences and funnel hypotheses cite cue ids (C1…).
     Generated from output/personas.json.</p>
</header>
<div class="layout">
  <aside>
    <input type="search" id="q" placeholder="Search titles, cues, hypotheses…" aria-label="Search personas">
    <h2 class="group">Segment</h2><div class="chips" id="f-segment"></div>
    <h2 class="group">Struggle theme</h2><div class="chips" id="f-themes"></div>
    <h2 class="group">Faith</h2><div class="chips" id="f-faith"></div>
    <h2 class="group">Subreddit</h2><div class="chips" id="f-subreddit"></div>
    <h2 class="group">Tag</h2><div class="chips" id="f-tag"></div>
  </aside>
  <main>
    <div class="bar"><span id="count"></span>
      <span><button class="link" id="expand">Expand all</button> ·
            <button class="link" id="clear">Clear filters</button></span></div>
    <div id="list"></div>
  </main>
</div>
<script type="application/json" id="data">__DATA__</script>
<script>
(function () {
  const DATA = JSON.parse(document.getElementById("data").textContent);
  const SEG = __SEGMENTS__;
  const state = { q: "", segment: new Set(), themes: new Set(), faith: new Set(),
                  subreddit: new Set(), tag: new Set() };
  const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const values = {
    segment: p => [p.segment], themes: p => p.themes, faith: p => p.faith,
    subreddit: p => [p.source_proof.subreddit], tag: p => p.category_tags.slice(1),
  };
  DATA.forEach(p => { p._text = JSON.stringify(p).toLowerCase(); });

  function counts(key) {
    const c = new Map();
    DATA.forEach(p => values[key](p).forEach(v => c.set(v, (c.get(v) || 0) + 1)));
    return [...c.entries()].sort((a, b) => b[1] - a[1] || String(a[0]).localeCompare(b[0]));
  }
  function chips(key, label) {
    const box = document.getElementById("f-" + key);
    box.innerHTML = counts(key).map(([v, n]) =>
      `<button class="chip" data-key="${key}" data-v="${esc(v)}" aria-pressed="false">${esc(label ? label(v) : v)}<span class="n">${n}</span></button>`).join("");
  }
  chips("segment", v => SEG[v]); chips("themes"); chips("faith");
  chips("subreddit"); chips("tag");

  function matches(p) {
    for (const key of ["segment", "themes", "faith", "subreddit", "tag"]) {
      const want = state[key];
      if (want.size && !values[key](p).some(v => want.has(v))) return false;
    }
    if (!state.q) return true;
    return state.q.split(/\\s+/).every(w => p._text.includes(w));
  }
  function hl(s) {
    let out = esc(s);
    if (!state.q) return out;
    state.q.split(/\\s+/).filter(w => w.length > 1).forEach(w => {
      const re = new RegExp("(" + w.replace(/[.*+?^${}()|[\\]\\\\]/g, "\\\\$&") + ")", "gi");
      out = out.replace(/(^|>)([^<]*)/g, (m, a, txt) => a + txt.replace(re, "<mark>$1</mark>"));
    });
    return out;
  }
  function list(items) { return "<ul>" + items.map(i => "<li>" + hyp(i) + "</li>").join("") + "</ul>"; }
  function hyp(s) {
    const m = s.match(/^(.*)Confidence: (low|medium|high)\\.$/);
    return m ? hl(m[1].trim()) + `<span class="conf">${m[2]}</span>` : hl(s);
  }
  function card(p) {
    const sp = p.source_proof, gf = p.grounded_facts, ip = p.inferred_profile, f = p.bible_chat_funnel_hypotheses;
    return `<details class="card" data-id="${p.persona_id}"><summary>
      <div class="head"><span class="pid">${p.persona_id}</span><span class="seg ${p.segment}">${SEG[p.segment]}</span>
        <span class="title">${hl(p.title)}</span></div>
      <div class="meta"><a href="${esc(sp.url)}" target="_blank" rel="noopener noreferrer">${esc(sp.subreddit)} source ↗</a>
        <span>${esc(sp.posted_date_utc)}</span><span>${esc(p.themes.join(" · "))}</span><span>${esc(p.faith.join(" · "))}</span></div>
    </summary><div class="body">
      <h3>Source</h3><p><a href="${esc(sp.url)}" target="_blank" rel="noopener noreferrer">${esc(sp.url)}</a></p>
      <p>${esc(sp.subreddit)} · posted ${esc(sp.posted_date_utc)} UTC · ${esc(sp.language)} · ${hl(sp.region_context)}</p>
      <div class="tags">${p.category_tags.map(t => `<button class="chip" data-key="tag" data-v="${esc(t)}" aria-pressed="${state.tag.has(t)}">${esc(t)}</button>`).join("")}</div>
      <h3>Grounded facts</h3>
      <p>${hl(gf.situation_summary)}</p>
      <p><strong>Emotional state:</strong> ${hl(gf.emotional_state)}</p>
      <h4>Primary struggles</h4>${list(gf.primary_struggles)}
      <h4>Cues from the post</h4>${list(gf.key_cues_from_post)}
      <h3>Inferred profile</h3>
      <p><strong>Life stage and identity:</strong> ${hl(ip.life_stage_and_identity)}</p>
      <p><strong>Faith and AI stance:</strong> ${hl(ip.faith_and_ai_stance)}</p>
      <h3>Bible Chat funnel hypotheses</h3>
      <h4>Ad: resonates</h4>${list(f.ad_reaction.resonates_with)}
      <h4>Ad: friction</h4>${list(f.ad_reaction.friction_or_rejection)}
      <h4>Onboarding &amp; chat: resonates</h4>${list(f.onboarding_and_chat_reaction.resonates_with)}
      <h4>Onboarding &amp; chat: friction</h4>${list(f.onboarding_and_chat_reaction.friction_or_rejection)}
      <h4>Paywall &amp; trial</h4>${list(f.paywall_and_trial_reaction.likely_behavior)}
      <h3>Assumptions</h3>${list(p.assumptions)}
    </div></details>`;
  }
  function render() {
    const open = new Set([...document.querySelectorAll("details.card[open]")].map(d => d.dataset.id));
    const shown = DATA.filter(matches);
    document.getElementById("count").textContent = `Showing ${shown.length} of ${DATA.length} personas`;
    document.getElementById("list").innerHTML = shown.length ? shown.map(card).join("")
      : '<div class="empty">No personas match. Try fewer filters.</div>';
    open.forEach(id => { const d = document.querySelector(`details.card[data-id="${id}"]`); if (d) d.open = true; });
    document.querySelectorAll("aside button.chip").forEach(b =>
      b.setAttribute("aria-pressed", state[b.dataset.key].has(b.dataset.v)));
  }
  document.addEventListener("click", e => {
    const b = e.target.closest("button.chip");
    if (!b) return;
    e.preventDefault();
    const set = state[b.dataset.key];
    set.has(b.dataset.v) ? set.delete(b.dataset.v) : set.add(b.dataset.v);
    render();
  });
  document.getElementById("q").addEventListener("input", e => {
    state.q = e.target.value.trim().toLowerCase(); render();
  });
  document.getElementById("clear").addEventListener("click", () => {
    Object.values(state).forEach(v => v instanceof Set && v.clear());
    state.q = ""; document.getElementById("q").value = ""; render();
  });
  document.getElementById("expand").addEventListener("click", e => {
    const cards = document.querySelectorAll("details.card");
    const openAll = [...cards].some(d => !d.open);
    cards.forEach(d => { d.open = openAll; });
    e.target.textContent = openAll ? "Collapse all" : "Expand all";
  });
  render();
})();
</script>
</body>
</html>
"""


def build_html(rows: list) -> str:
    data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
    return (PAGE.replace("__N__", str(len(rows)))
                .replace("__SEGMENTS__", json.dumps(SEGMENT_LABELS))
                .replace("__DATA__", data))


def summary(rows: list) -> None:
    print("segments:", dict(Counter(r["segment"] for r in rows)))
    for key in ("themes", "faith"):
        c = Counter(v for r in rows for v in r[key])
        print(f"{key}:", dict(c.most_common()))
    print("subreddits:", dict(Counter(r["source_proof"]["subreddit"] for r in rows).most_common()))


def main() -> int:
    rows = enrich(read_json(PERSONAS_PATH))
    INDEX_PATH.write_text(build_html(rows), encoding="utf-8")
    MARKDOWN_PATH.write_text(build_markdown(rows), encoding="utf-8")
    print(f"wrote {INDEX_PATH.name} and {MARKDOWN_PATH.name} ({len(rows)} personas)")
    summary(rows)
    unthemed = [r["persona_id"] for r in rows if r["themes"] == ["Other"]]
    no_faith = [r["persona_id"] for r in rows if r["faith"][0] == "Not stated"]
    if unthemed or no_faith:
        print("no struggle theme:", unthemed, "| no faith stance:", no_faith)
    return 0


if __name__ == "__main__":
    sys.exit(main())
