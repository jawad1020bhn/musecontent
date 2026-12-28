#!/usr/bin/env bash
set -euo pipefail

# Renders all 6 real MotionSmith 1.11.0 + HyperFrames scenes (30.0s total, 24 fps, 1080x1920)
# and concatenates them with the 30s non-vocal stereo score & SFX.
# Run on a local machine or GitHub Actions runner after: bash scripts/bootstrap.sh

REPO_ROOT="$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel)"
cd "$REPO_ROOT"

BASE="videos/2026/2026-12-28_ww3-possibility-reel_001/06-code/motionsmith/ww3-v005-30s"
OUT="videos/2026/2026-12-28_ww3-possibility-reel_001/07-renders/drafts/v005_chunks"
AUDIO="videos/2026/2026-12-28_ww3-possibility-reel_001/05-assets/used/audio/ww3_score_30s.wav"
FINAL="videos/2026/2026-12-28_ww3-possibility-reel_001/07-renders/final/ww3-possibility-reel_motionsmith_30s_v005.mp4"
mkdir -p "$OUT" "$(dirname "$FINAL")"

export MOTION_CHROME="${MOTION_CHROME:-/tmp/chromium}"
export MOTION_NODE_MODULES="${MOTION_NODE_MODULES:-/tmp/chromium-bin/node_modules}"
export LD_LIBRARY_PATH="/tmp/al2023/lib:/usr/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH:-}"

for s in s1_hook s2_conflicts s3_spending s4_clock s5_flashpoints s6_verdict; do
  if [ -s "$OUT/${s}.mp4" ]; then
    echo "SKIP (already rendered): ${s}.mp4"
    continue
  fi
  echo "=== Rendering $s (5.0s, 24 fps) ==="
  node .agents/skills/motionsmith/scripts/render_stream.mjs \
    --root "$BASE/$s" \
    --out "$PWD/$OUT/${s}.mp4" \
    --no-audio --crf 18 --preset fast \
    --start 0 --end 5 \
    --chrome "$MOTION_CHROME" \
    --node-modules "$MOTION_NODE_MODULES"
done

cat > "$OUT/concat_30s.txt" <<EOF
file 's1_hook.mp4'
file 's2_conflicts.mp4'
file 's3_spending.mp4'
file 's4_clock.mp4'
file 's5_flashpoints.mp4'
file 's6_verdict.mp4'
EOF

ffmpeg -y \
  -f concat -safe 0 -i "$OUT/concat_30s.txt" \
  -i "$AUDIO" \
  -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -shortest -movflags +faststart \
  "$FINAL"

echo "DONE: $FINAL"
