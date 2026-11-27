# Complete Breakdown: The 3 Repositories, How They Were Installed & How They Work Together

This document explains everything about your three workspaces (`hyperframes`, `skills`, and `ytb-edit-kit`), how they were installed, and how they form a unified **Code-Driven AI Video Editing Stack**.

---

## 1. Overview of the Three Repositories

Your workspace combines three complementary layers:

```text
+-----------------------------------------------------------------------------+
| LAYER 3: YTB-EDIT-KIT (penndivinefavour-lab/ytb-edit-kit)                   |
| Upstream: Mohcen56/ytb-edit-kit                                             |
| Role: Declarative YouTube/Reel Director, Brand System & Whisper Audio Tools |
| Skills: about-me, design-system, script-and-audio, edit                     |
+-----------------------------------------------------------------------------+
                                      |
                         Compiles shots.py into HTML
                                      v
+-----------------------------------------------------------------------------+
| LAYER 2: HYPERFRAMES (penndivinefavour-lab/hyperframes)                     |
| Upstream: heygen-com/hyperframes                                            |
| Role: Deterministic HTML/CSS/GSAP/Three.js -> MP4 Video Rendering Engine    |
| Skills: hyperframes, hyperframes-cli, hyperframes-registry (450+ blocks),   |
|         media-use, reverse-any-video, style-sampling, figma, slideshow,     |
|         remotion-to-hyperframes                                             |
+-----------------------------------------------------------------------------+
                                      +
+-----------------------------------------------------------------------------+
| LAYER 1: SKILLS FOR REAL ENGINEERS (penndivinefavour-lab/skills)            |
| Upstream: mattpocock/skills                                                 |
| Role: Agent Alignment, Relentless Design Grilling, Prototyping & Workflows  |
| Skills: grill-me, grilling, grill-with-docs, prototype, research, handoff,  |
|         writing-for-agents, tdd, diagnosing-bugs, implement, code-review    |
+-----------------------------------------------------------------------------+
```

---

## 2. How They Were Installed in Your Environment

1. **GitHub Forking & Project Attachment:**
   Each upstream repository was forked into your GitHub account (`penndivinefavour-lab`) and attached to your project resources:
   - `heygen-com/hyperframes` → [`penndivinefavour-lab/hyperframes`](https://github.com/penndivinefavour-lab/hyperframes)
   - `mattpocock/skills` → [`penndivinefavour-lab/skills`](https://github.com/penndivinefavour-lab/skills)
   - `Mohcen56/ytb-edit-kit` → [`penndivinefavour-lab/ytb-edit-kit`](https://github.com/penndivinefavour-lab/ytb-edit-kit)

2. **Workspace Mounting & Rule Auto-Loading:**
   - All three forks were cloned into `/home/antigravity/penndivinefavour-lab/<repo-name>`.
   - Each repository contains root steering files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`) that coding agents automatically load into their system instructions at session start.
   - The agent skills inside `.agents/skills/` and `.claude/skills/` (or `~/.agents/skills/` and `~/.claude/skills/`) register as on-demand skills that the agent looks up whenever a task matches their description.

---

## 3. Deep Dive Into Each Repository

### A. `hyperframes` (The Rendering Engine & Motion Graphics Core)
- **What it is:** An open-source (Apache 2.0) HTML-to-video framework by HeyGen. Instead of locking animations inside binary project files (like Premiere or After Effects) or requiring React boilerplate (like Remotion), HyperFrames turns standard **HTML + CSS + GSAP / Three.js / Lottie + Audio** into frame-accurate, deterministic MP4 videos using headless Chrome (Puppeteer) and FFmpeg.
- **How a HyperFrames Composition Works:**
  - A stage element (`data-composition-id="main" data-width="1920" data-height="1080"`) holds clips (`class="clip" data-start="0" data-duration="5" data-track-index="0"`).
  - A paused GSAP root timeline is registered on `window.__timelines[compositionId]`.
  - During rendering, HyperFrames seeks the root timeline and video/audio tracks frame-by-frame (`frame / fps`), captures the DOM in headless Chrome, mixes the audio tracks in FFmpeg, and outputs an `.mp4`.
- **Internal Monorepo Packages (`packages/`):**
  - `packages/cli`: The `npx hyperframes` CLI (`init`, `lint`, `check`, `snapshot`, `preview`, `render`, `catalog`, `add`, `skills`, `share`).
  - `packages/core`: HTML/timeline parsers, static linter, runtime frame-seek contract, and frame adapters (GSAP, CSS, WAAPI, Lottie, Three.js, Anime.js).
  - `packages/engine`: Seekable page-to-video capture engine (Puppeteer + FFmpeg).
  - `packages/producer`: Full rendering pipeline (frame capture + video encode + multi-track audio mix).
  - `packages/studio`: Browser-based visual timeline & composition editor UI.
  - `packages/player`: Embeddable `<hyperframes-player>` web component.
  - `packages/shader-transitions`: WebGL shader transitions between scenes.
  - `registry/`: Over 450 installable blocks (`registry/blocks/`) and components (`registry/components/`) for data charts, maps, kinetic typography, 3D scenes, captions, and transitions.
- **The 9 HyperFrames Skills (`skills/`):**
  1. `/hyperframes`: Master render contract, work loop, and references for film, captions, overlays, motion, and look.
  2. `/hyperframes-cli`: CLI operations (`init`, `lint`, `check`, `snapshot`, `preview`, `render`).
  3. `/hyperframes-registry`: Search and install from 450+ ready-made visual blocks (`npx hyperframes add`).
  4. `/media-use`: Generate/process music, SFX, voiceover, background cutouts, transcripts, and color grading.
  5. `/reverse-any-video`: Rebuild any existing MP4 video into editable HyperFrames HTML code and verify frame-by-frame.
  6. `/style-sampling`: Create faceless explainer episodes in 5 proven styles (*Collage Explainer*, *Finance Explainer*, *Animated Science Explainer*, *3D Brand Explainer*, *3D True Crime*).
  7. `/figma`: Convert Figma designs, brand tokens, and storyboard frames into animated compositions.
  8. `/remotion-to-hyperframes`: Port Remotion, Motion Canvas, Lottie, or Three.js projects to HyperFrames.
  9. `/slideshow`: Build interactive HTML presentation decks with presenter mode.

---

### B. `ytb-edit-kit` (The Voiceover-Driven YouTube & Reel Editing Kit)
- **What it is:** A higher-level Python + Agent Skills toolkit created by `Mohcen56` that sits on top of **HyperFrames**. Instead of writing raw HTML/GSAP by hand for a 10-minute YouTube voiceover, you define your video as a clean Python list of shots (`SHOTS = [dict(at="exact spoken words", kind="...", ...)]`) in `videos/<name>/shots.py`.
- **The 4 YTB-Edit-Kit Skills (`.agents/skills/` & `.claude/skills/`):**
  1. `about-me`: Interviews you once (10-15 multiple-choice questions) and writes `brand/about_me/who_i_am.md`, `how_you_work.md`, `voice.md`, and `competitors.md`.
  2. `design-system`: Grills you one branch at a time (with live HTML visual previews!) to lock in your channel's personality, background color, accent color, contrast-checked text color, Google Fonts (title, body, mono), caption style, sound effects (`sfx/`), pacing (`max_hold`), and "Never" list. Writes human rules to `brand/design.md` and machine tokens to `brand/design.json`.
  3. `script-and-audio`: Structures scripts into high-retention visual beats (strong 15s hook, explicit `"but"`/`"because"` turns, concrete numbers, line-to-visual plan) and cuts/normalizes the voiceover audio.
  4. `edit`: Orchestrates the entire edit from voiceover to storyboard to self-checked MP4 render.
- **The Python Pipeline (`tools/`):**
  - `tools/transcribe.py`: Runs local `faster-whisper` (`small.en`, `int8`) on `voice.mp3` (guided by `script.txt` for accurate spelling) to produce word-by-word timestamps in `words.json`, and automatically flags any `>4s` gaps where Whisper may have skipped speech.
  - `tools/tighten.py`: Uses FFmpeg `silencedetect` to find pauses longer than `0.30s` (`-34 dB`), cuts them down to `0.22s` with `12ms` click-free fades (while respecting intentional `<break time="..."/>` tags in `voiceover_cadence.txt`), normalizes loudness to YouTube's `-14 LUFS` (`-1.5 dBTP` at `48 kHz`), and outputs `voice_tight.wav` + `words_tight.json`.
  - `tools/captions.py`: Generates `.srt` and brand-styled `.ass` subtitle files from `words_tight.json` (can also be imported into Premiere, DaVinci Resolve, or CapCut).
  - `tools/gif2mp4.py`: Converts GIFs into clean fixed-duration MP4 clips so memes never glitch or stretch.
  - `tools/edit_kit/new_video.py`: Scaffolds `videos/<name>/` (`audio/`, `assets/screens/`, `assets/broll/`, `assets/gifs/`, `assets/logos/`, `renders/`, and starter `shots.py`).
  - `tools/edit_kit/build.py` + `kinds.py` + `theme.py`: Matches every shot's `at="..."` phrase and internal `..._at` cue words to exact word onset timestamps in `words_tight.json`, applies `brand/design.json` colors/fonts and `sfx/` audio with a `0.35s` anti-stacking gap, and compiles a complete HyperFrames project in `videos/<name>/project/`.
  - `tools/edit_kit/storyboard.py`: Runs `npx hyperframes snapshot` just after each shot's animation lands and stitches a labeled contact sheet (`videos/<name>/storyboard/storyboard.jpg`) so you can review every shot before rendering.
  - `tools/edit_kit/final_check.py`: Re-transcribes the rendered MP4 audio with Whisper and compares it against `words_tight.json` to ensure no sound effect drowned out a spoken word, and verifies final EBU R128 loudness (`-14 LUFS`).

---

### C. `skills` (Matt Pocock's Engineering & Alignment Skills)
- **What it is:** A collection of 27 composable skills divided into `engineering/` and `productivity/` that eliminate the four biggest failure modes of AI coding agents:
  1. **Misalignment ("The agent didn't do what I want")** → Solved by `/grill-me`, `/grilling`, and `/grill-with-docs` (relentlessly interviewing you one question at a time until every branch of the design tree is settled).
  2. **Verbosity & Jargon Drift** → Solved by `/domain-modeling` and `GLOSSARY.md` (shared ubiquitous vocabulary).
  3. **Broken Output / Weak Feedback Loops** → Solved by `/tdd`, `/diagnosing-bugs`, and `/prototype` (generating visual HTML prototypes to compare layout variations before committing to full animation).
  4. ** Architectural Entropy** → Solved by `/codebase-design`, `/to-spec`, `/to-tickets`, `/implement`, `/code-review`, and `/handoff`.
- **Why it supercharges video editing:**
  - When planning a complex custom animation, `/grill-me` and `/prototype` let the agent generate 3–4 visual HTML style cards for you to pick from in seconds.
  - When debugging a complex GSAP/Three.js timeline or FFmpeg render issue, `/diagnosing-bugs` enforces a disciplined reproduction-and-fix loop.
  - When switching sessions on a long documentary or course edit, `/handoff` compacts the exact edit state into a handoff document for the next agent session.
