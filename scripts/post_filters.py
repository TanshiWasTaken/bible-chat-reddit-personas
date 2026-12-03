"""Filter stages and tagging for candidate posts. Pure functions, stdlib only.

Each stage returns True to keep. Stages run in FILTER_STAGES order so drop-off
counts are attributable to the first failing stage.
"""
import re
from datetime import datetime, timezone

from config import FAITH_SUBS, MAX_WORDS, MIN_WORDS, WINDOW_END, WINDOW_START

FAITH_SUB_NAMES = set(FAITH_SUBS)

WORD_RE = re.compile(r"[A-Za-z']+")

# --- English -----------------------------------------------------------------
EN_STOPWORDS = set(
    "the a an and or but if of to in on at for with from by is are was were be been "
    "it this that these those i me my you your he she they we our not no so just "
    "have has had do does did can could would should will what when how why all".split()
)

# --- First person / problem -------------------------------------------------
FIRST_PERSON = {"i", "i'm", "im", "i've", "ive", "i'd", "i'll", "me", "my", "myself", "mine"}
PROBLEM_TERMS = re.compile(
    r"\b(struggl\w*|can'?t|cannot|help|hurt\w*|scared|afraid|anxi\w*|panic\w*|depress\w*|"
    r"lonel\w*|alone|lost|grie\w*|died|death|passed away|cry\w*|crying|tired|exhausted|"
    r"overwhelm\w*|stress\w*|fight\w*|cheat\w*|divorc\w*|separat\w*|relapse\w*|sober\w*|"
    r"drink\w*|addict\w*|doubt\w*|guilt\w*|shame\w*|angry|anger|hopeless|worr\w*|"
    r"don'?t know what to do|advice|broken|fail\w*|sick|diagnos\w*|caregiv\w*|burn\w*out)\b",
    re.IGNORECASE,
)

# --- US signal ---------------------------------------------------------------
US_STATES = (
    "alabama|alaska|arizona|arkansas|california|colorado|connecticut|delaware|florida|"
    "georgia|hawaii|idaho|illinois|indiana|iowa|kansas|kentucky|louisiana|maine|maryland|"
    "massachusetts|michigan|minnesota|mississippi|missouri|montana|nebraska|nevada|"
    "new hampshire|new jersey|new mexico|new york|north carolina|north dakota|ohio|"
    "oklahoma|oregon|pennsylvania|rhode island|south carolina|south dakota|tennessee|"
    "texas|utah|vermont|virginia|washington state|west virginia|wisconsin|wyoming"
)
US_CUES = [
    re.compile(r"\$\s?\d"),
    re.compile(r"\b(" + US_STATES + r")\b", re.IGNORECASE),
    re.compile(r"\b(medicaid|medicare|fmla|401\s?k|copay|social security|ssi|ssdi|"
               r"food stamps|snap benefits|hoa|dmv|irs|thanksgiving|fourth of july|"
               r"4th of july|memorial day|labor day|super bowl|walmart|target run|"
               r"costco|cvs|walgreens|health insurance|deductible|pto|gpa|"
               r"middle school|high school|freshman|sophomore|junior year|senior year|"
               r"college tuition|community college|the states|in america|american)\b",
               re.IGNORECASE),
    re.compile(r"\b(miles|fahrenheit|°f|zip code|apartment|mom|moms|mommy)\b", re.IGNORECASE),
    re.compile(r"\b(color|favorite|realize[ds]?|apologize[ds]?|honor|neighbor\w*|traveled)\b",
               re.IGNORECASE),
]
NON_US_CUES = re.compile(
    r"(£|€|₹|\brupees?\b|\blakh\b|\bcrore\b|\bnhs\b|\bmum\b|\bmummy\b|\buni\b|\ba&e\b|"
    r"\bcolour\w*|\bfavourite\w*|\brealis(e|ed|ing)\b|\bapologis(e|ed|ing)\b|\bcentre\b|"
    r"\bneighbour\w*|\bhonour\w*|\bcouncil tax\b|\bgcse|\ba[- ]levels?\b|\bcentrelink\b|"
    r"\bprovince\b|\bontario\b|\bquebec\b|\bbritish columbia\b|\balberta\b|\bthe uk\b|"
    r"\bin england\b|\bscotland\b|\bireland\b|\baustralia\b|\bnew zealand\b|\bindia\b|"
    r"\bphilippines\b|\bnigeria\b|\bkenya\b|\bsouth africa\b|\bpakistan\b|\bcanada\b|"
    r"\bcanadian\b|\bkms?\b|\bkilometres?\b|\bmetres?\b|\bcelsius\b|°c\b|"
    r"\bpoland\b|\bpolish\b|\bbrazil\w*|\bportugal\b|\bgermany\b|\bnetherlands\b|\bdutch\b|"
    r"\bdenmark\b|\bdanish\b|\bsweden\b|\bnorway\b|\bfinland\b|\bthailand\b|\bmalaysia\b|"
    r"\bsingapore\b|\bindonesia\b|\bvietnam\b|\bclass 1[0-2]th\b|\b1[0-2]th class\b|"
    r"\b(using|use) (an? )?(ai|app|google|translator) to translate|\bgoogle translate\b|"
    r"\bdon't speak english\b|\benglish is(n't| not) my (first|native|main) language\b|"
    r"\benglish is my (second|third|2nd) language\b|\bnot a native english\b|\bwhilst\b|\blearnt\b|\bspelt\b|\bmaths\b|"
    r"\b(usa|us) trip\b|\b(trip|travel\w*|flew|flying|visit\w*) (to|from) the (us|usa|states)\b)",
    re.IGNORECASE,
)

# --- Minors (excluded: not the target market, and higher privacy risk) ------
MINOR_RE = re.compile(
    r"(\b(i'?m|i am|im)\s+((currently|only|just|now|turning)\s+)?(a\s+)?(1[0-7]|[89])\s?[mf]?\b"
    r"(?!\s*(%|percent|days?|weeks?|months?|hours?|minutes?|k\b|years? (sober|clean|married)))"
    r"|[\(\[]\s*(1[0-7])\s*[mfMF]\s*[\)\]]|[\(\[]\s*[mfMF]\s*(1[0-7])\s*[\)\]]"
    r"|\b(1[0-7])\s*(y/?o|yo|years? old)\b(?=[^.]{0,20}\b(i|me|my)\b)"
    r"|\bi'?m in (middle|high) school\b|\bi'?m a (freshman|sophomore|junior|senior) in (hs|high school)\b"
    r"|\bi'?m in (6th|7th|8th|9th|10th|11th|12th) grade\b)",
    re.IGNORECASE,
)

# --- Segment tagging ---------------------------------------------------------
SCEPTIC_RE = re.compile(
    # Doubt only counts when it is about faith ("benefit of the doubt" is not scepticism).
    r"\b(deconstruct\w*|doubt\w* (about |in )?(god|my faith|the faith|christianity|the bible|religion|jesus)|"
    r"(faith|religious|spiritual) doubts?|doubting (my )?(faith|god|salvation)|losing (my )?faith|lost (my )?faith|leaving (the )?(church|faith)|"
    r"left the church|church hurt|religious trauma|purity culture|atheis\w*|agnostic|"
    r"don'?t believe|not sure (if )?i believe|is god real|eternal (torment|punishment)|unanswered prayer|"
    r"why would god|god is silent|spiritual abuse|hypocri\w*|problem of evil|"
    r"(can't|cannot|don't) believe in god|believe in god anymore|questioning (my )?faith)",
    re.IGNORECASE,
)
GROWTH_RE = re.compile(
    r"\b(read(ing)? the bible|bible reading|devotion\w*|quiet time|prayer life|pray more|"
    r"how (do|should) i pray|closer to god|grow(ing)? (in|my) faith|new (believer|christian)|"
    r"just got saved|baptis\w*|scripture|verse|study the bible|walk with (god|christ)|"
    r"spiritual discipline\w*|consisten\w* (in|with) (my )?(prayer|praying|bible|faith|church|reading)|"
    r"spiritual (dry|growth)|lukewarm|relationship with god)\b",
    re.IGNORECASE,
)
FAITH_RE = re.compile(
    r"\b(god|jesus|christ|church|pray\w*|bible|faith|lord|scripture|christian|holy spirit|pastor)\b",
    re.IGNORECASE,
)

THEMES = {
    "grief": r"\b(grie\w*|died|passed away|passed|death|funeral|loss of|lost my (mom|dad|mother|father|"
             r"husband|wife|son|daughter|baby|brother|sister|best friend))\b",
    "marriage": r"\b(husband|wife|marriage|married|spouse)\b",
    "divorce_separation": r"\b(divorc\w*|separat\w*|custody)\b",
    "dating_relationship": r"\b(boyfriend|girlfriend|dating|breakup|broke up|partner)\b",
    "anxiety": r"\b(anxi\w*|panic\w*|worr\w*|ocd)\b",
    "depression": r"\b(depress\w*|hopeless|numb|empty inside)\b",
    "loneliness": r"\b(lonel\w*|no friends|isolat\w*|alone)\b",
    "addiction": r"\b(drink\w*|alcohol\w*|sober\w*|relapse\w*|addict\w*|porn)\b",
    "caregiving": r"\b(caregiv\w*|dementia|alzheimer\w*|hospice|taking care of (my )?(mom|dad|parent))\b",
    "money_work": r"\b(job|laid off|fired|rent|bills|debt|money|paycheck)\b",
    "health": r"\b(diagnos\w*|cancer|chronic|surgery|illness|hospital)\b",
    "family_conflict": r"\b(in-laws?|estranged|toxic (family|parents|mom|dad|mother|father)|"
                       r"family (drama|conflict|issues)|(my|our) (mom|dad|mother|father|parents|family|"
                       r"sister|brother|siblings?) (won't|doesn't|don't|refuses?|never|always|yell\w*|"
                       r"blames?|judg\w*|disapprov\w*|kicked))\b",
    "doubt_deconstruction": SCEPTIC_RE.pattern,
    "spiritual_growth": GROWTH_RE.pattern,
}
THEME_RES = {name: re.compile(pat, re.IGNORECASE) for name, pat in THEMES.items()}


# --- Helpers -----------------------------------------------------------------
QUOTE_MAP = str.maketrans({"’": "'", "‘": "'", "ʼ": "'", "“": '"', "”": '"'})


def normalize(text: str) -> str:
    """Straighten curly quotes so I’m and I'm match the same patterns."""
    return (text or "").translate(QUOTE_MAP)


def words(text: str) -> list:
    return [w.lower() for w in WORD_RE.findall(normalize(text))]


def full_text(post: dict) -> str:
    return normalize(f"{post.get('title') or ''}\n{post.get('selftext') or ''}")


# --- Stages ------------------------------------------------------------------
def in_window(post: dict) -> bool:
    ts = post.get("created_utc")
    if ts is None:
        return False
    dt = datetime.fromtimestamp(float(ts), tz=timezone.utc)
    return WINDOW_START <= dt < WINDOW_END


def is_text_post(post: dict) -> bool:
    """Self post with a body: its url points back at its own comments page."""
    body = (post.get("selftext") or "").strip()
    url = post.get("url") or ""
    return bool(body) and f"/comments/{post.get('id')}" in url


def not_removed(post: dict) -> bool:
    body = (post.get("selftext") or "").strip().lower()
    title = (post.get("title") or "").strip().lower()
    return not (body in {"[removed]", "[deleted]"}
                or title in {"[deleted by user]", "[removed by reddit]"})


def not_nsfw(post: dict) -> bool:
    return not post.get("over_18")


def length_ok(post: dict) -> bool:
    n = len(words(post.get("selftext")))
    return MIN_WORDS <= n <= MAX_WORDS


def is_english(post: dict) -> bool:
    text = full_text(post)
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return False
    non_ascii = sum(1 for c in letters if ord(c) > 127) / len(letters)
    toks = words(text)
    stop_ratio = sum(1 for t in toks if t in EN_STOPWORDS) / max(len(toks), 1)
    return non_ascii < 0.05 and stop_ratio >= 0.25


def is_first_person_problem(post: dict) -> bool:
    toks = words(post.get("selftext"))
    fp = sum(1 for t in toks if t in FIRST_PERSON)
    problem_hits = len(PROBLEM_TERMS.findall(full_text(post)))
    return fp >= 5 and fp / max(len(toks), 1) >= 0.03 and problem_hits >= 2


def not_minor(post: dict) -> bool:
    return not MINOR_RE.search(full_text(post))


def us_signal(post: dict) -> str:
    """'non_us' | 'none' | 'weak' | 'strong'. Location itself is never stored."""
    text = full_text(post)
    if NON_US_CUES.search(text):
        return "non_us"
    hits = sum(1 for rx in US_CUES if rx.search(text))
    if hits >= 2:
        return "strong"
    return "weak" if hits == 1 else "none"


def is_us(post: dict) -> bool:
    return us_signal(post) in {"strong", "weak"}


FILTER_STAGES = [
    ("outside_window", in_window),
    ("link_or_empty", is_text_post),
    ("removed_or_deleted", not_removed),
    ("nsfw", not_nsfw),
    ("length_out_of_range", length_ok),
    ("not_english", is_english),
    ("not_first_person_problem", is_first_person_problem),
    ("minor_author", not_minor),
    ("non_us_or_no_us_signal", is_us),
]


# --- Tagging -----------------------------------------------------------------
def segment(post: dict) -> str:
    text = full_text(post)
    sub = post.get("subreddit", "")
    # "doubt" alone is often about a partner or oneself, so faith language is required too.
    if sub == "Deconstruction" or (len(SCEPTIC_RE.findall(text)) >= 2 and faith_signal(post)):
        return "sceptical"
    growth_hits = len(GROWTH_RE.findall(text))
    if growth_hits >= 2 or (growth_hits >= 1 and sub in FAITH_SUB_NAMES):
        return "faith_growth"
    return "struggle"


def themes(post: dict) -> list:
    text = full_text(post)
    return sorted(name for name, rx in THEME_RES.items() if rx.search(text))


def faith_signal(post: dict) -> bool:
    return len(FAITH_RE.findall(full_text(post))) >= 2
