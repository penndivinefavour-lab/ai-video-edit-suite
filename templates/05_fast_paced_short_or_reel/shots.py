# ==============================================================================
# Template 05: High-Retention Short / Reel / TikTok (15-35 seconds)
# Best for: Fast tool reels, before/after hooks, 1.5-2.0s average shot length
# Note: Keep every beat under 2.5 seconds so visual momentum never drops.
# ==============================================================================

GIFS = {
    "wait": ("gifs/wait.mp4", 720, 720, 2.0),
}
REPOS = []
HUBLABEL = ""
FILES = {}

SHOTS = [
    # 0:00 - 0:02: Instant Hook
    dict(
        at="stop editing your videos by hand",
        kind="words",
        lines=[["STOP", "EDITING"], ["BY", "HAND"]],
        gold={"STOP", "HAND"},
        size=220,
        sfx="whoosh",
    ),
    # 0:02 - 0:05: Old vs New flip
    dict(
        at="instead of dragging clips on a timeline",
        kind="strike2",
        old="dragging clips for 6 hours",
        new="1 voiceover + 1 command",
        strike_at="dragging",
        new_at="command",
        sfx="pop",
    ),
    # 0:05 - 0:09: Real app screen with instant marker
    dict(
        at="drop your voiceover into this open source kit",
        kind="screen",
        src="screens/reel_demo.mp4",
        label="github.com/penndivinefavour-lab/ai-video-edit-suite",
        mstart=0.0,
        mark=(160, 240, 680, 95),
        mark_at="voiceover",
        sfx="whoosh",
    ),
    # 0:09 - 0:13: Terminal auto-timing every word
    dict(
        at="whisper times every single word automatically",
        kind="term",
        title="Terminal",
        lines=[
            ("cmd", "python tools/transcribe.py voice.mp3 && python tools/tighten.py", None),
            ("ok", "Tightened 42 pauses -> -14 LUFS ready", "automatically"),
        ],
        sfx="typing",
    ),
    # 0:13 - 0:17: Payoff split comparison
    dict(
        at="and renders a studio grade edit in your own brand",
        kind="split",
        fit=True,
        left=dict(src="screens/raw_voice.mp4", tag="voice.mp3"),
        right=dict(src="screens/final_render.mp4", tag="rendered MP4"),
        sfx="ding",
    ),
]
