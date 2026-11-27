# Agent Configuration Guide & Copy-Paste Master Prompts Playbook

Use this guide to install the suite into **any coding agent** (Claude Code, OpenAI Codex, Google Antigravity, Cursor, Windsurf, Gemini CLI, or OpenCode) and trigger any style of video edit with the right prompt.

---

## Part 1 · Best Configuration Method for Every Coding Agent

### Method A: The All-In-One Workspace Method (Recommended — Zero Friction)
This repository (`penndivinefavour-lab/ai-video-edit-suite`) already bundles:
- All **20 skills** inside both `.claude/skills/` and `.agents/skills/`
- All **4 agent steering files** (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.cursorrules`)
- All **YTB-Edit-Kit Python tools** (`tools/`) and **5 starter shot templates** (`templates/`)
- One-command installers (`./install.sh` on Linux/macOS/WSL and `.\install.ps1` on Windows)

To install in any coding agent, paste this **Bootstrap Installation Prompt** directly into your new agent:

#### Copy-Paste Prompt #1: Bootstrap Installation Prompt (Give this to your coding agent first)
```text
I want you to install and configure my AI Video Edit Suite for creating code-driven YouTube videos, Shorts/Reels, and motion graphics with HyperFrames and YTB-Edit-Kit.

Please run these exact steps right now:
1. Clone `https://github.com/penndivinefavour-lab/ai-video-edit-suite.git` (or if we are already inside it, stay in the root folder).
2. Run `./install.sh` (on Linux/macOS/WSL) or `powershell -ExecutionPolicy Bypass -File .\install.ps1` (on Windows) to install the Python packages (`faster-whisper`, `numpy`, `Pillow`), verify FFmpeg and Node.js 22+, link all 20 skills into `~/.claude/skills` and `~/.agents/skills`, and warm up `npx hyperframes`.
3. Run `python verify_setup.py` and confirm every check says `[PASS]`.
4. Read `CLAUDE.md` (or `AGENTS.md` / `GEMINI.md`) and `ARCHITECTURE_AND_HOW_IT_WORKS.md` so you understand the 20 installed skills and tools, then tell me we are ready.
```

---

### Method B: Installing Official Auto-Updating Plugins Alongside This Workspace
If you also want your agent's native plugin manager to auto-update `hyperframes` and `mattpocock/skills` globally:

| Coding Agent | Global Plugin / Skill Install Commands | Steering File Read Automatically |
|---|---|---|
| **Claude Code** | `claude plugin marketplace add heygen-com/hyperframes`<br>`claude plugin install hyperframes@hyperframes`<br>`claude plugin install mattpocock-skills@claude-plugins-official` | `CLAUDE.md` + `.claude/skills/` |
| **OpenAI Codex** | `codex plugin marketplace add mattpocock/skills`<br>`codex plugin add mattpocock-skills@mattpocock`<br>`npx skills add heygen-com/hyperframes --all` | `AGENTS.md` + `.agents/skills/` |
| **Google Antigravity / Gemini CLI** | Automatically reads `.agents/skills/` and `~/.agents/skills/` linked by `./install.sh` | `GEMINI.md` / `AGENTS.md` |
| **Cursor / Windsurf / OpenCode** | `npx skills@latest add heygen-com/hyperframes --all`<br>`npx skills@latest add mattpocock/skills` | `.cursorrules` + `AGENTS.md` |

---

## Part 2 · First-Time Brand & Creator Context Prompts (Run Once Per Channel)

Before your first edit, run these two prompts once so your agent learns who you are and builds your permanent `brand/design.md` and `brand/design.json`.

#### Copy-Paste Prompt #2: Creator Context Interview (`about-me` skill)
```text
Read `.agents/skills/about-me/SKILL.md` and run the About Me interview with me.
Ask me one multiple-choice question at a time (with your best guess first) to build `brand/about_me/who_i_am.md`, `how_you_work.md`, `voice.md`, and `competitors.md`.
```

#### Copy-Paste Prompt #3: Visual Brand & Design System Grill (`design-system` skill)
```text
Read `.agents/skills/design-system/SKILL.md` and build my channel's design system.
First check if I already have any brand files in the workspace. If not, grill me one question at a time through all 12 branches (personality, background, accent color, contrast-checked text color, Google Fonts, big text style, thumbnails, captions, SFX in `sfx/`, pacing `max_hold`, Never list, and video formats).
Show me visual HTML previews for colors and fonts as we go, then write `brand/design.md` and `brand/design.json`.
```

---

## Part 3 · Master Prompts for Creating Different Kinds of Video Edits

Below are the best prompts for every type of video you can create with this suite.

---

### Edit Type 1: Full YouTube Video Edit from a Raw Voiceover + Screenshots/B-Roll
*Uses: `script-and-audio` + `edit` (`tools/transcribe.py`, `tools/tighten.py`, `shots.py`, `build.py`, `storyboard.py`, `final_check.py`)*

```text
Read `brand/design.md`, `.agents/skills/script-and-audio/SKILL.md`, `.agents/skills/edit/SKILL.md`, and `tools/edit_kit/KINDS.md`.

I want to edit a new YouTube video called `videos/<VIDEO_NAME>`.
- My voiceover is at: `<PATH_TO_VOICE.MP3>`
- My script (optional) is at: `<PATH_TO_SCRIPT.TXT>`
- My screenshots, screen recordings, and b-roll are in: `<PATH_TO_ASSETS>`

Follow the exact production pipeline:
1. Scaffold `videos/<VIDEO_NAME>` with `python tools/edit_kit/new_video.py videos/<VIDEO_NAME>` and place my audio and assets in the right folders.
2. Transcribe with `tools/transcribe.py` (check for any skipped Whisper spans >4s) and tighten pauses + normalize to -14 LUFS with `tools/tighten.py`.
3. Read the tightened transcript (`audio/words_tight.json`) and check my assets. If any line or visual mapping is unclear, ask me with multiple-choice options before guessing.
4. Write `videos/<VIDEO_NAME>/shots.py` with a visual change every 2-3 seconds (`max_hold` from `brand/design.json`), using my exact spoken words for all on-screen text and varying the shot kinds (`words`, `strike2`, `chapter`, `screen` with `mark`, `flow`, `nodes`, `pick2`, `bars2`, `chat`, `term`, `file`, `split`, `full`, `gif`).
5. Run `python tools/edit_kit/build.py videos/<VIDEO_NAME>` and fix any warnings.
6. Generate the storyboard (`python tools/edit_kit/storyboard.py videos/<VIDEO_NAME>`) and show me `storyboard/storyboard.jpg`. STOP and wait for my approval before rendering the full MP4.
```

*(Once you approve the storyboard, reply: **"Approved — render the MP4 and run all self-checks including final_check.py."**)*

---

### Edit Type 2: High-Retention Short / Reel / TikTok (15–45 Seconds)
*Uses: `edit` + `templates/05_fast_paced_short_or_reel/shots.py`*

```text
Read `brand/design.md`, `.agents/skills/edit/SKILL.md`, and `templates/05_fast_paced_short_or_reel/shots.py`.

I want to create a fast-paced Short/Reel in `videos/<REEL_NAME>` from my voiceover `<PATH_TO_VOICE.MP3>`.
Rules for this edit:
- Hook in the first 2 seconds showing the payoff or problem (no intro card).
- Visual change every 1.5 to 2.2 seconds — zero dead air.
- Use punchy contrasts (`words` -> `strike2` -> `screen` with `mark` -> `term` or `chat` -> `split` payoff).
- Transcribe and tighten the audio to -14 LUFS first, build `shots.py`, generate `storyboard/storyboard.jpg`, and show me the storyboard before rendering.
```

---

### Edit Type 3: Faceless YouTube Explainer Episode in 5 Proven Styles
*Uses: `/style-sampling` + `/hyperframes` + `/media-use`*

```text
Read `.agents/skills/style-sampling/SKILL.md` and `.agents/skills/hyperframes/SKILL.md`.

I want to create a faceless explainer episode on the topic: "<YOUR_TOPIC_OR_SCRIPT>".
Use the `<PICK_ONE: Collage Explainer | Finance Explainer | Animated Science Explainer | 3D Brand Explainer | 3D True Crime>` style from `/style-sampling`.

1. First grill me on any missing script beats, voiceover preference, or duration target.
2. Plan the scene-by-scene visual storyboard following the style reference.
3. Build the HyperFrames HTML/GSAP composition, run `npx hyperframes lint` and `npx hyperframes check`, take keyframe snapshots with `npx hyperframes snapshot` for me to review, and then render the final MP4.
```

---

### Edit Type 4: SaaS Product Launch / Website Demo Video
*Uses: `/hyperframes` + `/hyperframes-registry` + `/hyperframes-cli`*

```text
Read `.agents/skills/hyperframes/SKILL.md`, `.agents/skills/hyperframes-registry/SKILL.md`, and `.agents/skills/hyperframes-cli/SKILL.md`.

Create a <DURATION, e.g. 30-second> product launch video for `<PRODUCT_NAME_OR_URL>`.
- Brand colors & fonts: read `brand/design.md` (or inspect the website's palette and typography).
- Check `/hyperframes-registry` (`npx hyperframes catalog`) first for ready-made UI showcase, kinetic typography, data chart, and transition blocks before hand-building.
- Structure:
  1. 0-4s: Kinetic typography hook stating the core problem.
  2. 4-18s: 3 crisp product UI feature showcases with animated callouts/markers and smooth camera moves.
  3. 18-25s: Before/After metric comparison chart block.
  4. 25-30s: Bold CTA end card.
- Validate with `npx hyperframes lint` and `npx hyperframes check`, show me frame snapshots, then render to MP4.
```

---

### Edit Type 5: Remake / Reverse-Engineer Any Viral Video Into Editable Code
*Uses: `/reverse-any-video` + `/hyperframes`*

```text
Read `.agents/skills/reverse-any-video/SKILL.md` and `.agents/skills/hyperframes/SKILL.md`.

I want you to reverse-engineer the reference video at `<PATH_TO_REFERENCE_VIDEO.MP4>` into a clean, editable HyperFrames project, and then adapt it to my brand (`brand/design.md`) and topic: "<MY_NEW_TOPIC>".
1. Extract keyframes, timing cuts, typography, layout, and motion curves from the reference video.
2. Reconstruct the composition in HyperFrames HTML/GSAP and verify key frames against the original.
3. Swap in my brand tokens, script text, and assets, validate with `npx hyperframes check`, and render.
```

---

### Edit Type 6: Listicle / Top-10 Tools Video with Interactive Hub Map
*Uses: `edit` + `templates/02_top10_tools_listicle_with_hub_map/shots.py`*

```text
Read `brand/design.md`, `.agents/skills/edit/SKILL.md`, `tools/edit_kit/KINDS.md`, and `templates/02_top10_tools_listicle_with_hub_map/shots.py`.

I am making a multi-item roundup video in `videos/<VIDEO_NAME>` covering these items:
<LIST_YOUR_TOOLS_OR_TOPICS>

Use the `REPOS` list with the `hub` (full blurred map overview with current item in focus) and `card` shot kinds to introduce each item cleanly, followed by `screen`, `flow`, `chips`, or `term` shots for each item's explanation. Generate the storyboard first for my review.
```

---

### Edit Type 7: Standalone Styled Captions (`.srt` + `.ass`) for Premiere, DaVinci, or CapCut
*Uses: `tools/transcribe.py` + `tools/tighten.py` + `tools/captions.py`*

```text
Read `brand/design.md` and `.agents/skills/script-and-audio/SKILL.md`.

I only need tightened audio and brand-styled subtitle files (`.srt` and `.ass`) for `<PATH_TO_VOICE.MP3>`:
1. Run `tools/transcribe.py` and check for skipped spans.
2. Run `tools/tighten.py` to remove silences >0.30s and normalize to -14 LUFS.
3. Run `python tools/captions.py words_tight.json captions` using my `brand/design.json` colors and fonts, and give me `voice_tight.wav`, `captions.srt`, and `captions.ass`.
```
