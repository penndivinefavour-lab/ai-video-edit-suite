# ==============================================================================
# Template 01: YouTube Tutorial & Screen-Recording Demo
# Best for: SaaS tutorials, app walkthroughs, workflow guides, "How I Built X"
# Copy to: videos/<your_video>/shots.py and replace "at" phrases with your exact transcript words.
# ==============================================================================

GIFS = {
    "mindblown": ("gifs/mindblown.mp4", 960, 720, 2.5),
}
REPOS = []
HUBLABEL = ""
FILES = {
    "config": (
        "hyperframes.json",
        [
            "{",
            '  "fps": 60,',
            '  "width": 1920,',
            '  "height": 1080',
            "}",
        ],
    )
}

SHOTS = [
    # 1. Hook — Result first, big punch words + strike-through old misconception
    dict(
        at="most people waste hours",
        kind="strike2",
        old="keyframing by hand",
        new="editing videos in code",
        strike_at="hand",
        new_at="code",
        sfx="whoosh",
    ),
    # 2. Real screen recording with an animated bounding box marker landing on cue word
    dict(
        at="so I opened the studio",
        kind="screen",
        src="screens/studio_demo.mp4",
        label="hyperframes.studio",
        mstart=0.0,
        mark=(140, 220, 640, 96),
        mark_at="timeline",
        sfx="pop",
    ),
    # 3. Step 1 Chapter Card
    dict(
        at="step one is setting up",
        kind="chapter",
        no="01",
        name="SETUP",
        sub="install and configure once",
        sfx="whoosh",
    ),
    # 4. Architecture Flow Diagram (icons appear on each spoken word)
    dict(
        at="your voiceover goes into whisper",
        kind="flow",
        items=[
            ("file", "voice.mp3", "voiceover"),
            ("terminal", "transcribe.py", "whisper"),
            ("check", "words_tight.json", "timed"),
        ],
        sfx="pop",
    ),
    # 5. Highlighting a real config file line when spoken
    dict(
        at="inside the config file",
        kind="file",
        file="config",
        marks=[(1, "sixty")],
    ),
    # 6. Before vs After split screen
    dict(
        at="look at the difference",
        kind="split",
        fit=True,
        left=dict(src="screens/before.mp4", tag="raw take"),
        right=dict(src="screens/after.mp4", tag="tightened + edited"),
        sfx="whoosh",
    ),
    # 7. Reaction GIF / Meme beat
    dict(
        at="and it rendered in seconds",
        kind="gif",
        g="mindblown",
        cap="rendered in seconds",
        gold={"seconds"},
    ),
]
