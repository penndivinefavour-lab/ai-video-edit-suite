#!/usr/bin/env python3
"""
Diagnostic verification script for the AI Video Edit Suite.
Checks Python version, FFmpeg, Node.js, Python libraries (faster-whisper, numpy, Pillow),
bundled skills (.agents/skills & .claude/skills), global skill links, and ytb-edit-kit tools.
"""
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent

EXPECTED_SKILLS = [
    # YTB-Edit-Kit (4)
    "about-me",
    "design-system",
    "script-and-audio",
    "edit",
    # HyperFrames (9)
    "hyperframes",
    "hyperframes-cli",
    "hyperframes-registry",
    "media-use",
    "reverse-any-video",
    "style-sampling",
    "figma",
    "slideshow",
    "remotion-to-hyperframes",
    # Matt Pocock Engineering & Productivity Skills (7)
    "grill-me",
    "grilling",
    "writing-for-agents",
    "handoff",
    "prototype",
    "research",
    "diagnosing-bugs",
]

EXPECTED_TOOLS = [
    "tools/transcribe.py",
    "tools/tighten.py",
    "tools/captions.py",
    "tools/gif2mp4.py",
    "tools/edit_kit/new_video.py",
    "tools/edit_kit/build.py",
    "tools/edit_kit/storyboard.py",
    "tools/edit_kit/final_check.py",
    "tools/edit_kit/KINDS.md",
]


def check_cmd(name: str, args: list[str]) -> tuple[bool, str]:
    exe = shutil.which(name)
    if not exe:
        return False, f"{name} not found on PATH"
    try:
        res = subprocess.run([exe, *args], capture_output=True, text=True, timeout=15)
        first_line = (res.stdout or res.stderr).strip().splitlines()[0] if (res.stdout or res.stderr) else "OK"
        return res.returncode == 0, first_line
    except Exception as exc:
        return False, str(exc)


def main() -> int:
    print("--- AI Video Edit Suite Diagnostic Check ---")
    all_ok = True

    # 1. Binaries
    for cmd, args in [("python3" if shutil.which("python3") else "python", ["--version"]), ("node", ["--version"]), ("npx", ["--version"]), ("ffmpeg", ["-version"])]:
        ok, info = check_cmd(cmd, args)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] Binary `{cmd}`: {info}")
        if not ok:
            all_ok = False

    # 2. Python packages
    for pkg, mod in [("faster-whisper", "faster_whisper"), ("numpy", "numpy"), ("Pillow", "PIL")]:
        try:
            __import__(mod)
            print(f"[PASS] Python package `{pkg}` is importable")
        except ImportError:
            print(f"[FAIL] Python package `{pkg}` is missing (run: pip install -r requirements.txt)")
            all_ok = False

    # 3. Tools
    missing_tools = [t for t in EXPECTED_TOOLS if not (ROOT / t).exists()]
    if not missing_tools:
        print(f"[PASS] All {len(EXPECTED_TOOLS)} YTB-Edit-Kit pipeline tools present")
    else:
        print(f"[FAIL] Missing tools: {missing_tools}")
        all_ok = False

    # 4. Skills in repo
    for folder in [".agents/skills", ".claude/skills"]:
        missing_skills = [s for s in EXPECTED_SKILLS if not (ROOT / folder / s / "SKILL.md").exists()]
        if not missing_skills:
            print(f"[PASS] All {len(EXPECTED_SKILLS)} skills present in `{folder}/`")
        else:
            print(f"[FAIL] Missing skills in `{folder}/`: {missing_skills}")
            all_ok = False

    # 5. Steering files
    for steering in ["CLAUDE.md", "AGENTS.md", "GEMINI.md", ".cursorrules"]:
        if (ROOT / steering).exists():
            print(f"[PASS] Agent steering config `{steering}` present")
        else:
            print(f"[WARN] Steering config `{steering}` not generated yet")

    print("--------------------------------------------")
    if all_ok:
        print("Result: ALL CHECKS PASSED. Your agent is ready to edit videos!")
        return 0
    print("Result: Some checks need attention (see [FAIL] lines above).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
