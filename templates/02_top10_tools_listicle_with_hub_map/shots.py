# ==============================================================================
# Template 02: Top-N Tools / Repositories Listicle with Interactive Hub Map
# Best for: "10 Open-Source AI Tools", "7 GitHub Repos You Need", "5 Free Apps"
# Uses `hub` (full map overview) + `card` (topic focus card) + screen/diagram beats.
# ==============================================================================

GIFS = {}

# Define all list items once in REPOS: (number, TITLE, one-line subtitle)
REPOS = [
    ("01", "HYPERFRAMES", "HTML to deterministic MP4"),
    ("02", "YTB-EDIT-KIT", "voiceover-synced code edits"),
    ("03", "FASTER-WHISPER", "local word-level timestamps"),
    ("04", "EARSHOT", "audio ears for coding agents"),
    ("05", "EXCALIDRAW", "sketch diagrams before code"),
]
HUBLABEL = "tools"
FILES = {}

SHOTS = [
    # Hook: Big punch numbers
    dict(
        at="here are five open source tools",
        kind="words",
        lines=[["5", "OPEN-SOURCE"], ["AI", "TOOLS"]],
        gold={"5", "TOOLS"},
        size=210,
        sfx="whoosh",
    ),
    # Full Hub Map Intro showing all 5 items
    dict(
        at="every single one is free",
        kind="hub",
        mode="intro",
        sfx="pop",
    ),
    # Item 1 Card + Screen Demo
    dict(
        at="number one is hyperframes",
        kind="card",
        n=0,
        sfx="whoosh",
    ),
    dict(
        at="it turns plain html into video",
        kind="screen",
        src="screens/tool_01.mp4",
        label="github.com/heygen-com/hyperframes",
        mstart=1.0,
        mark=(200, 180, 720, 110),
        mark_at="html",
    ),
    # Item 2 Card + Chips
    dict(
        at="number two is the edit kit",
        kind="card",
        n=1,
        sfx="whoosh",
    ),
    dict(
        at="no timeline dragging no manual keyframes",
        kind="chips",
        items=[
            ("no timeline dragging", "red", "dragging"),
            ("no manual keyframes", "red", "keyframes"),
            ("100% synced to voice", "green", "voice"),
        ],
        sfx="pop",
    ),
]
