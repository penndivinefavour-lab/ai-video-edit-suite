<p align="center">
  <img src="assets/banner.png" alt="AI Video Edit Suite: HyperFrames + YTB-Edit-Kit + Engineering Skills" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-F2C200?style=flat-square&labelColor=16171B" alt="MIT license">
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code-F4F4F2?style=flat-square&labelColor=16171B" alt="Claude Code">
  <img src="https://img.shields.io/badge/works%20with-Codex-F4F4F2?style=flat-square&labelColor=16171B" alt="Codex">
  <img src="https://img.shields.io/badge/works%20with-Antigravity-F4F4F2?style=flat-square&labelColor=16171B" alt="Antigravity">
  <img src="https://img.shields.io/badge/works%20with-Cursor-F4F4F2?style=flat-square&labelColor=16171B" alt="Cursor">
  <img src="https://img.shields.io/badge/renders%20with-HyperFrames-F4F4F2?style=flat-square&labelColor=16171B" alt="HyperFrames">
</p>

# AI Video Edit Suite (`hyperframes` + `ytb-edit-kit` + `skills`)

**The turnkey, ready-to-install repository that equips any AI coding agent (Claude Code, OpenAI Codex, Google Antigravity, Cursor, Windsurf, Gemini CLI) to edit YouTube videos, Shorts/Reels, SaaS launch demos, and faceless explainers in code.**

It unifies three repositories from your workspace into one zero-friction setup:
1. **[`penndivinefavour-lab/ytb-edit-kit`](https://github.com/penndivinefavour-lab/ytb-edit-kit)** *(upstream: `Mohcen56/ytb-edit-kit`)* — Declarative voiceover-synced YouTube editing kit (`about-me`, `design-system`, `script-and-audio`, `edit`) + local `faster-whisper` transcription, pause tightening (`-14 LUFS`), 24 shot kinds, storyboard contact sheets, and automated audio verification.
2. **[`penndivinefavour-lab/hyperframes`](https://github.com/penndivinefavour-lab/hyperframes)** *(upstream: `heygen-com/hyperframes`)* — Deterministic HTML/CSS/GSAP/Three.js-to-MP4 rendering engine + all 9 official skills (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`, `figma`, `slideshow`, `remotion-to-hyperframes`).
3. **[`penndivinefavour-lab/skills`](https://github.com/penndivinefavour-lab/skills)** *(upstream: `mattpocock/skills`)* — Core agent alignment, design interviewing, and prototyping skills (`grill-me`, `grilling`, `prototype`, `research`, `diagnosing-bugs`, `writing-for-agents`, `handoff`).

---

## ✦ 1-Command Installation (For Any Coding Agent)

### Linux / macOS / WSL / Cloud VM
```bash
git clone https://github.com/penndivinefavour-lab/ai-video-edit-suite.git
cd ai-video-edit-suite
./install.sh
```

### Windows (PowerShell)
```powershell
git clone https://github.com/penndivinefavour-lab/ai-video-edit-suite.git
cd ai-video-edit-suite
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

### What the installer does automatically:
1. Verifies **Python 3.10+**, **Node.js 22+**, and **FFmpeg** (and auto-installs FFmpeg if missing).
2. Installs Python dependencies (`faster-whisper`, `numpy`, `Pillow`).
3. Links all **20 bundled skills** into both `~/.claude/skills` and `~/.agents/skills` (in addition to project-local `.claude/skills` and `.agents/skills`).
4. Caches the **HyperFrames CLI** (`npx hyperframes@0.8.226`) and runs `python verify_setup.py`.

---

## ✦ Copy-Paste Prompt to Install in Another Coding Agent

Open your new coding agent (Claude Code, Codex, Antigravity, Cursor) and paste this prompt:

```text
Clone https://github.com/penndivinefavour-lab/ai-video-edit-suite.git, cd into it, run ./install.sh (or .\install.ps1 on Windows), and run `python verify_setup.py` to confirm all 20 skills and tools pass. Then read `CLAUDE.md`, `ARCHITECTURE_AND_HOW_IT_WORKS.md`, and `AGENT_PROMPTS_AND_PLAYBOOK.md` and tell me when you are ready to build my design system or edit a video.
```

---

## ✦ Documentation & Guides Inside This Repo

| Guide | What's Inside |
|---|---|
| **[`ARCHITECTURE_AND_HOW_IT_WORKS.md`](ARCHITECTURE_AND_HOW_IT_WORKS.md)** | Complete breakdown of `hyperframes`, `ytb-edit-kit`, and `skills`, how they were installed, and how every tool and skill works under the hood |
| **[`AGENT_PROMPTS_AND_PLAYBOOK.md`](AGENT_PROMPTS_AND_PLAYBOOK.md)** | Best configuration methods for Claude Code, Codex, Antigravity, and Cursor + **7 copy-paste master prompts** for every kind of video edit |
| **[`SHOT_KINDS_CHEATSHEET.md`](SHOT_KINDS_CHEATSHEET.md)** | Full code reference for all 24 `shots.py` visual shot kinds + the 450+ blocks in `hyperframes-registry` |
| **[`templates/`](templates/)** | 5 ready-to-customize `shots.py` templates (Tutorial/Screen Demo, Top-10 Listicle with Hub Map, Versus/Data Essay, Coding/AI Chat Walkthrough, Short/Reel) |
| **[`tools/edit_kit/KINDS.md`](tools/edit_kit/KINDS.md)** | Original quick reference for `shots.py` shot dicts |

---

## ✦ All 20 Bundled Skills (`.agents/skills/` & `.claude/skills/`)

### 1. YouTube & Voiceover Editing (`ytb-edit-kit`)
- `about-me` — Interviews you once to write `brand/about_me/` (`who_i_am.md`, `how_you_work.md`, `voice.md`, `competitors.md`).
- `design-system` — Grills you with visual previews to lock colors, fonts, captions, SFX, pacing, and Never rules into `brand/design.md` & `brand/design.json`.
- `script-and-audio` — Structures scripts into visual beats, transcribes word timings (`transcribe.py`), catches skipped Whisper spans, cuts pauses >0.30s down to 0.22s, and normalizes loudness to `-14 LUFS` (`tighten.py`).
- `edit` — Builds `videos/<name>/shots.py`, compiles the HyperFrames project (`build.py`), generates a contact-sheet storyboard (`storyboard.py`), renders the MP4, and verifies audio clarity (`final_check.py`).

### 2. HyperFrames Rendering, Catalog & Pro Workflows (`hyperframes`)
- `hyperframes` — Master HTML-to-video contract, GSAP timeline architecture, and motion/look/caption references.
- `hyperframes-cli` — CLI reference for `init`, `lint`, `check`, `snapshot`, `preview`, `render`, and `share`.
- `hyperframes-registry` — 450+ ready-made blocks & components (`npx hyperframes catalog` / `add`).
- `media-use` — Music, SFX, voiceover, cutouts, color grades, and multi-track audio mixing.
- `style-sampling` — Create faceless explainers in 5 proven styles (*Collage*, *Finance*, *Animated Science*, *3D Brand*, *3D True Crime*).
- `reverse-any-video` — Reverse-engineer any MP4 video into editable HyperFrames HTML code verified frame by frame.
- `figma` — Bring Figma frames, components, and tokens into animated compositions.
- `remotion-to-hyperframes` — Port Remotion, Motion Canvas, Lottie, or Three.js compositions to HyperFrames.
- `slideshow` — Build interactive HTML presentation decks with presenter mode.

### 3. Design Grilling, Prototyping & Debugging (`mattpocock/skills`)
- `grill-me` & `grilling` — Relentless one-question-at-a-time design tree interviewer.
- `prototype` — Generate side-by-side HTML visual prototypes before committing to animation code.
- `research` — Deep primary-source research captured as cited Markdown.
- `diagnosing-bugs` — Disciplined red-green diagnosis loop for layout or rendering bugs.
- `writing-for-agents` — Maintain clean `CLAUDE.md` / `AGENTS.md` and skill files.
- `handoff` — Compact long editing sessions into handoff docs for the next session.

---

## ✦ Quick Verification

Run the built-in diagnostic checker at any time:
```bash
python verify_setup.py
```
