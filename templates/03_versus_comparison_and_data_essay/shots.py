# ==============================================================================
# Template 03: Versus Comparison, Benchmarks & Data Essay
# Best for: "X vs Y", deep-dive essays, benchmark comparisons, architecture breakdowns
# Uses `pick2`, `bars2`, `gauge`, `meter`, `tries`, `nodes`, and `ytwall`.
# ==============================================================================

GIFS = {}
REPOS = []
HUBLABEL = ""
FILES = {}

SHOTS = [
    # 1. Versus cards (pick2)
    dict(
        at="compare a beginner with an experienced dev",
        kind="pick2",
        left=("BEGINNER", "pastes 20 giant prompts", "beginner"),
        right=("EXPERIENCED", "builds reusable skills", "experienced"),
        sfx="whoosh",
    ),
    # 2. Real numeric bar chart comparison (bars2)
    dict(
        at="one skill uses a fraction of the tokens",
        kind="bars2",
        title="context tokens used",
        a=("1 skill file", 1),
        b=("10 pasted prompts", 9),
        b_at="pasted",
        sfx="pop",
    ),
    # 3. Token / resource meter vanishing
    dict(
        at="otherwise your context window vanishes",
        kind="meter",
        mode="vanish",
        label="context window",
    ),
    # 4. Five failed attempts before finding what works (tries)
    dict(
        at="so I tested five different setups until the last one worked",
        kind="tries",
        ok_at="worked",
        win_label="modular skill router",
        win_at="worked",
        sfx="ding",
    ),
    # 5. Radial Node Diagram (center concept + connected points around it)
    dict(
        at="three things actually move the needle",
        kind="nodes",
        items=[
            ("word-level timing", 960, 190, "timing"),
            ("brand design tokens", 1480, 830, "brand"),
            ("automated self-check", 440, 830, "check"),
        ],
        sfx="pop",
    ),
    # 6. Needle Gauge swinging into accent color
    dict(
        at="that is what moves the needle",
        kind="gauge",
        label="retention impact",
        accent_word="needle",
        at_word="needle",
        sfx="whoosh",
    ),
]
