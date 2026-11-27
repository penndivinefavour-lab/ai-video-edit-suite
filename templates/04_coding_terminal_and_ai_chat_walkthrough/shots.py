# ==============================================================================
# Template 04: Coding Terminal & AI Chat Walkthrough
# Best for: Claude Code / Codex / Antigravity tutorials, CLI demos, devlogs
# Uses re-created `chat`, `term`, `prompts`, `sketch`, and `file` shot kinds.
# ==============================================================================

GIFS = {}
REPOS = []
HUBLABEL = ""
FILES = {
    "design": (
        "brand/design.json",
        [
            "{",
            '  "background": "#111111",',
            '  "accent": "#F2C200",',
            '  "font_title": "Montserrat"',
            "}",
        ],
    )
}

SHOTS = [
    # 1. Pile of saved prompt cards
    dict(
        at="I used to keep twenty different prompt files",
        kind="prompts",
        label="saved prompt",
        n=20,
        sfx="whoosh",
    ),
    # 2. Re-created AI Coding Agent Chat Window
    dict(
        at="now I just tell the agent build my design system",
        kind="chat",
        title="claude-code — ai-video-edit-suite",
        lines=[
            ("you", "build my design system and edit this video", None),
            ("claude", "Reading brand/about_me/... Let's lock your colors and fonts first.", "lock"),
            ("tool", "write_to_file(brand/design.json)", "lock"),
            ("ok", "Saved brand/design.md and brand/design.json", "lock"),
        ],
        sfx="typing",
    ),
    # 3. Highlighted file window
    dict(
        at="it writes your exact accent color into design json",
        kind="file",
        file="design",
        marks=[(2, "accent")],
        sfx="pop",
    ),
    # 4. Re-created Terminal executing build & render commands
    dict(
        at="then one command builds the storyboard and renders the video",
        kind="term",
        title="Terminal — bash",
        lines=[
            ("cmd", "python tools/edit_kit/build.py videos/my_edit", None),
            ("out", "Built 24 shots synced to 412 words", "builds"),
            ("cmd", "npx hyperframes render videos/my_edit/project -o out.mp4", "renders"),
            ("ok", "Rendered out.mp4 (1920x1080 @ 60fps, -14.0 LUFS)", "renders"),
        ],
        sfx="typing",
    ),
]
