#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# AI Video Edit Suite — Automated Installer (Linux / macOS / WSL / Cloud VM)
# Installs & links:
#   1. YTB-Edit-Kit (4 YouTube editing skills + Python Whisper/FFmpeg tools)
#   2. HyperFrames (9 video rendering, registry, media & reverse-video skills)
#   3. Matt Pocock Engineering & Productivity Skills (grill-me, prototype, etc.)
# ==============================================================================

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "========================================================"
echo "  AI Video Edit Suite — One-Command Setup"
echo "  Workspace: $REPO_DIR"
echo "========================================================"

# 1. Check / Install System Dependencies (Python, Node.js, FFmpeg)
echo ""
echo "[1/5] Checking system prerequisites (Python 3, Node.js, FFmpeg)..."

if ! command -v python3 >/dev/null 2>&1 && ! command -v python >/dev/null 2>&1; then
  echo "  ! Python 3 is not installed. Please install Python 3.10+ first."
  exit 1
fi
PYTHON_BIN="$(command -v python3 || command -v python)"
echo "  ✓ Python: $($PYTHON_BIN --version)"

if ! command -v node >/dev/null 2>&1; then
  echo "  ! Node.js is not installed. Please install Node.js 22+ (https://nodejs.org)."
  exit 1
fi
echo "  ✓ Node.js: $(node --version)"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "  ! FFmpeg not found on PATH. Attempting automatic install..."
  if command -v apt-get >/dev/null 2>&1; then
    sudo apt-get update -y && sudo apt-get install -y ffmpeg
  elif command -v brew >/dev/null 2>&1; then
    brew install ffmpeg
  else
    echo "  ! Could not auto-install FFmpeg. Install it manually (e.g. brew install ffmpeg or sudo apt install ffmpeg)."
    exit 1
  fi
fi
echo "  ✓ FFmpeg: $(ffmpeg -version | head -n 1)"

# 2. Install Python Dependencies (faster-whisper, numpy, Pillow)
echo ""
echo "[2/5] Installing Python dependencies (faster-whisper, numpy, Pillow)..."
$PYTHON_BIN -m pip install --upgrade pip >/dev/null 2>&1 || true
$PYTHON_BIN -m pip install -r "$REPO_DIR/requirements.txt" || $PYTHON_BIN -m pip install --break-system-packages -r "$REPO_DIR/requirements.txt"
echo "  ✓ Python dependencies installed."

# 3. Link all 20 bundled skills into global agent skill directories (~/.claude/skills and ~/.agents/skills)
echo ""
echo "[3/5] Linking all 20 skills into ~/.claude/skills and ~/.agents/skills..."
DESTS=("$HOME/.claude/skills" "$HOME/.agents/skills")
for DEST in "${DESTS[@]}"; do
  mkdir -p "$DEST"
  for skill_dir in "$REPO_DIR/.agents/skills"/*; do
    if [ -d "$skill_dir" ]; then
      skill_name="$(basename "$skill_dir")"
      target="$DEST/$skill_name"
      if [ -e "$target" ] && [ ! -L "$target" ]; then
        rm -rf "$target"
      fi
      ln -sfn "$skill_dir" "$target"
    fi
  done
  echo "  ✓ Linked 20 skills into $DEST"
done

# 4. Warm up HyperFrames CLI & Optional Global Source Clones
echo ""
echo "[4/5] Verifying HyperFrames CLI..."
npx --yes hyperframes@0.8.226 --version >/dev/null 2>&1 && echo "  ✓ HyperFrames CLI (v0.8.226) cached and ready." || echo "  ! Note: npx hyperframes will download on first run."

if [ "${CLONE_FULL_SOURCES:-0}" = "1" ]; then
  echo "  Cloning full upstream repositories into $REPO_DIR/vendor/..."
  mkdir -p "$REPO_DIR/vendor"
  [ ! -d "$REPO_DIR/vendor/hyperframes" ] && git clone https://github.com/penndivinefavour-lab/hyperframes.git "$REPO_DIR/vendor/hyperframes"
  [ ! -d "$REPO_DIR/vendor/skills" ] && git clone https://github.com/penndivinefavour-lab/skills.git "$REPO_DIR/vendor/skills"
  [ ! -d "$REPO_DIR/vendor/ytb-edit-kit" ] && git clone https://github.com/penndivinefavour-lab/ytb-edit-kit.git "$REPO_DIR/vendor/ytb-edit-kit"
fi

# 5. Run Verification Check
echo ""
echo "[5/5] Running diagnostic verification..."
$PYTHON_BIN "$REPO_DIR/verify_setup.py"

echo ""
echo "========================================================"
echo "  Setup Complete! Open this folder in Claude Code, Codex,"
echo "  Antigravity, or Cursor and say:"
echo "    1. \"run the about me interview\""
echo "    2. \"build my design system\""
echo "    3. \"edit this video\""
echo "========================================================"
