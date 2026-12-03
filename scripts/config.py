"""Shared paths and constants. Import from here; never re-type these values elsewhere."""
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"            # gitignored, never committed
FILTERED_DIR = DATA_DIR / "filtered"  # committed, PII-free
CANDIDATES_PATH = FILTERED_DIR / "candidates.json"
# Live/deleted status per candidate post, written by check_live.py (PII-free).
SOURCE_STATUS_PATH = FILTERED_DIR / "source_status.json"
DOCS_DIR = ROOT / "docs"
COLLECTION_REPORT_PATH = DOCS_DIR / "collection_report.md"
SELECTED_PATH = FILTERED_DIR / "selected_100.json"
OUTPUT_DIR = ROOT / "output"
PERSONAS_PATH = OUTPUT_DIR / "personas.json"

# Study window (DECISIONS.md D2): start inclusive, end exclusive, UTC.
WINDOW_START = datetime(2025, 12, 3, tzinfo=timezone.utc)
WINDOW_END = datetime(2026, 12, 4, tzinfo=timezone.utc)

STRUGGLE_SUBS = [
    "GriefSupport", "Marriage", "relationship_advice", "Anxiety", "lonely",
    "stopdrinking", "CaregiverSupport", "Divorce", "stress", "TrueOffMyChest",
]
FAITH_SUBS = [
    "Christianity", "TrueChristian", "ChristianMarriage", "PrayerRequests",
    "Deconstruction", "OpenChristian",
]
SUBREDDITS = STRUGGLE_SUBS + FAITH_SUBS

# Generic research user agent: no usernames, emails, or personal details (CLAUDE.md).
USER_AGENT = "script:bible-chat-persona-research:v0.1 (non-commercial persona research)"

# Only these post fields are ever kept. Author/flair/identity fields are never written.
KEEP_FIELDS = (
    "id", "created_utc", "subreddit", "title", "selftext",
    "over_18", "url", "link_flair_text",
)

TARGET_CANDIDATES = 150
# Segment shares for the candidate pool (DECISIONS.md D4).
SEGMENT_SHARES = {"struggle": 0.40, "faith_growth": 0.35, "sceptical": 0.25}
MAX_PER_SUBREDDIT = 24

MIN_WORDS = 80
MAX_WORDS = 2500
