# ==============================================================================
# AI Video Edit Suite — Automated Installer (Windows PowerShell)
# Run with: powershell -ExecutionPolicy Bypass -File .\install.ps1
# ==============================================================================

$ErrorActionPreference = "Stop"
$RepoDir = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "  AI Video Edit Suite — Windows Setup" -ForegroundColor Cyan
Write-Host "  Workspace: $RepoDir" -ForegroundColor Cyan
Write-Host "========================================================" -ForegroundColor Cyan

# 1. Check Python, Node.js, FFmpeg
Write-Host "`n[1/5] Checking prerequisites (Python, Node.js, FFmpeg)..." -ForegroundColor Yellow

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Error "Python 3.10+ is not installed or not on PATH. Install from https://www.python.org/"
}
Write-Host "  OK Python: $(python --version)" -ForegroundColor Green

if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Error "Node.js 22+ is not installed or not on PATH. Install from https://nodejs.org/"
}
Write-Host "  OK Node.js: $(node --version)" -ForegroundColor Green

if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host "  ! FFmpeg not found. Attempting install via winget..." -ForegroundColor Yellow
    if (Get-Command winget -ErrorAction SilentlyContinue) {
        winget install Gyan.FFmpeg --accept-source-agreements --accept-package-agreements
    } else {
        Write-Error "FFmpeg not found. Run: winget install Gyan.FFmpeg"
    }
}
Write-Host "  OK FFmpeg found." -ForegroundColor Green

# 2. Install Python packages
Write-Host "`n[2/5] Installing Python dependencies (faster-whisper, numpy, Pillow)..." -ForegroundColor Yellow
python -m pip install -r "$RepoDir\requirements.txt"
Write-Host "  OK Python dependencies installed." -ForegroundColor Green

# 3. Copy/Link all 20 bundled skills into ~/.claude/skills and ~/.agents/skills
Write-Host "`n[3/5] Installing all 20 skills into user profile (~/.claude/skills & ~/.agents/skills)..." -ForegroundColor Yellow
$Dests = @(
    (Join-Path $HOME ".claude\skills"),
    (Join-Path $HOME ".agents\skills")
)
foreach ($Dest in $Dests) {
    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    Get-ChildItem -Path "$RepoDir\.agents\skills" -Directory | ForEach-Object {
        $Target = Join-Path $Dest $_.Name
        if (Test-Path $Target) {
            Remove-Item -Recurse -Force $Target
        }
        Copy-Item -Recurse -Force $_.FullName $Target
    }
    Write-Host "  OK Installed 20 skills into $Dest" -ForegroundColor Green
}

# 4. Warm up HyperFrames CLI
Write-Host "`n[4/5] Caching HyperFrames CLI..." -ForegroundColor Yellow
npx --yes hyperframes@0.8.226 --version | Out-Null
Write-Host "  OK HyperFrames CLI ready." -ForegroundColor Green

# 5. Run Verification
Write-Host "`n[5/5] Running diagnostic verification..." -ForegroundColor Yellow
python "$RepoDir\verify_setup.py"
