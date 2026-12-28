#!/usr/bin/env bash
set -euo pipefail

# Shorts Video Harness — Reproducible Bootstrap Script
# Reinstalls pinned skills, Chromium (@sparticuz/chromium), and FFmpeg on any fresh branch/container.

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

# v3 root-resolution assertion
if [ ! -f "$REPO_ROOT/AGENTS.md" ] || [ ! -f "$REPO_ROOT/harness-manifest.yaml" ]; then
  echo "BOOTSTRAP FAILED: invalid REPO_ROOT=$REPO_ROOT (missing AGENTS.md or harness-manifest.yaml)" >&2
  exit 1
fi

MOTIONSMITH_COMMIT="831b461b2cd0c083a0c421d4a2b98f713857114d"
SKILLS_DIR="$REPO_ROOT/.agents/skills"
mkdir -p "$SKILLS_DIR" "$REPO_ROOT/inputs" "$REPO_ROOT/outputs" "$REPO_ROOT/temp" "$REPO_ROOT/archive"

echo "=== [1/4] Runtime: FFmpeg ==="
if ! command -v ffmpeg >/dev/null 2>&1; then
  pip install --user --break-system-packages imageio-ffmpeg >/dev/null
  FF="$(python3 -c 'import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())')"
  echo "FFMPEG_BIN=$FF (no sudo copy; use this path or add to local session)"
else
  ffmpeg -version | head -1
fi

echo "=== [2/4] Runtime: Headless Chromium (@sparticuz/chromium) ==="
if [ ! -x /tmp/chromium ] || [ ! -f /tmp/al2023/lib/libnspr4.so ]; then
  mkdir -p /tmp/chromium-bin /tmp/al2023
  (
    cd /tmp/chromium-bin
    [ -f package.json ] || npm init -y >/dev/null 2>&1
    npm install --no-audit --no-fund @sparticuz/chromium puppeteer-core >/dev/null
    PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install --no-audit --no-fund playwright >/dev/null
    node -e "
      import('@sparticuz/chromium').then(async m => {
        const fs = await import('fs');
        const zlib = await import('zlib');
        const p = await m.default.executablePath();
        console.log('CHROME_PATH=' + p);
        const out = zlib.brotliDecompressSync(fs.readFileSync('node_modules/@sparticuz/chromium/bin/al2023.tar.br'));
        fs.writeFileSync('/tmp/al2023.tar', out);
      });
    "
    tar -xf /tmp/al2023.tar -C /tmp/al2023
  )
fi
LD_LIBRARY_PATH="/tmp/al2023/lib:/usr/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH:-}" /tmp/chromium --version

echo "=== [3/4] Skills: MotionSmith (pinned), MotionMaxxing, HyperFrames, GSAP ==="
if [ ! -d "$SKILLS_DIR/motionsmith" ]; then
  git clone --depth 1 https://github.com/manuvegax/motionsmith.git "$SKILLS_DIR/motionsmith"
  (cd "$SKILLS_DIR/motionsmith" && git fetch --depth 1 origin "$MOTIONSMITH_COMMIT" && git checkout "$MOTIONSMITH_COMMIT") || true
fi
if [ ! -d "$SKILLS_DIR/motionmaxxing" ]; then
  git clone --depth 1 https://github.com/Tejashmakwana/motionmaxxing.git "$SKILLS_DIR/motionmaxxing"
fi
if [ ! -d "$SKILLS_DIR/hyperframes" ]; then
  npx -y skills add heygen-com/hyperframes -y --agent '*' >/dev/null
fi
if [ ! -d "$SKILLS_DIR/gsap-core" ]; then
  npx -y skills add greensock/gsap-skills -y --agent '*' >/dev/null
fi

echo "=== [4/4] Verify Required Skills ==="
MISSING=0
for s in motionsmith motionmaxxing hyperframes gsap-core; do
  if [ -d "$SKILLS_DIR/$s" ]; then
    echo "  OK: .agents/skills/$s"
  else
    echo "  MISSING: .agents/skills/$s" >&2
    MISSING=1
  fi
done

if [ "$MISSING" -ne 0 ]; then
  echo "BOOTSTRAP FAILED: required skills missing." >&2
  exit 1
fi

echo "BOOTSTRAP PASSED: harness is ready."
