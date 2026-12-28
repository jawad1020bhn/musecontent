# Shorts Video Harness — Install Log

Date: 2026-12-28
Workspace: `/home/user/musecontent`
Branch: `arena/206d5f01-musecontent`

## Runtime Prerequisites

| Tool | Status | Location / Version | Notes |
|---|---|---|---|
| Node.js | OK | `v22.22.3` | |
| npm | OK | `10.9.8` | registry reachable |
| Python | OK | `3.11.2` | |
| uv | OK | `0.14.0` | installed via `pip install --user --break-system-packages` |
| git | OK | `2.39.5` | GitHub reachable |
| FFmpeg | OK | `/usr/local/bin/ffmpeg` (`n9.0.2`) | from `imageio-ffmpeg` static binary; has `libx264`, `libass`, `libfreetype` |
| ffprobe | OK | `/usr/local/bin/ffprobe` (`4.0.2-static`) | from npm `ffprobe-static` (`imageio-ffprobe` does not exist on PyPI) |
| Chrome / Chromium | BLOCKED | — | `cdn.playwright.dev` blocked (ECONNRESET/TLS); browser smoke tests skipped |

## Installed Skills & Repos (`.agents/skills/`)

### Tier 1
- **MotionSmith** (`.agents/skills/motionsmith`) — cloned, pinned commit `831b461b2cd0c083a0c421d4a2b98f713857114d`. `install.py` audited (benign). User's own tool; licence not a block.
- **HyperFrames** (`heygen-com/hyperframes`) — installed via `npx -y skills add ... -y --agent '*'`. Includes `hyperframes`, `hyperframes-cli`, `hyperframes-docs`, `hyperframes-registry`, `agent-wrapped`, `figma`, `slideshow`, `media-use`, `reverse-any-video`, `style-sampling`.
- **Remotion** (`remotion-dev/skills`) — full official set installed via `npx -y skills add ... -y --agent '*'`.

### Tier 2
- **OpenMotion** (`nexu-io/openmotion --skill openmotion`) — installed.
- **Melvynx** (`Melvynx/video-agent-skills`) — installed (`broll`, `outliers`, `steal`).
- **Lemo-Opuscar** — cloned to `vendor/lemo-opuscar`, symlinked to `.agents/skills/lemo-opuscar`.

### Tier 3
- **MotionMaxxing** (`.agents/skills/motionmaxxing`) — cloned. Licence verified: **Apache-2.0**. Note: SKILL.md mentions ElevenLabs voice path — **DISABLED** per harness audio rule.
- **GSAP** (`greensock/gsap-skills`) — installed (`gsap-core`, `gsap-frameworks`, `gsap-performance`, `gsap-plugins`, `gsap-react`, `gsap-scrolltrigger`, `gsap-timeline`, `gsap-utils`).
- **LottieFiles** (`LottieFiles/motion-design-skill`) — installed.
- **iart-ai** (`.agents/skills/iart-ai-motion-skills`) — cloned (10 skill folders present).
- **Video ShotCraft** (`Vincentwei1021/video-shotcraft`) — installed.

### Tier 4
- **video-use** (`.agents/skills/video-use`) — cloned.
- **claude-shorts** (`.agents/skills/claude-shorts`) — cloned.
- **Ghost Editor** — SKIPPED (Apple-silicon only; Linux sandbox).

### Tier 5
- **ffmpeg-skill** (`.agents/skills/ffmpeg-skill`) — cloned.
- **auto-editor** (`WyattBlue/auto-editor`) — installed (`auto-editor`, `auto-editor-effects`, `auto-editor-export`, `auto-editor-transcribe`, `auto-editor-transitions`).

### Tier 7 / Optional
- **skill-creator** (`anthropics/skills --skill skill-creator`) — installed.
- **last30days** (`mvanhorn/last30days-skill`) — installed.
- **Cinetic** (`Leonxlnx/cinetic --skill cinetic-studio`) — installed (optional alt director).

## Disabled / Enforced Policies
- **Voice / TTS generation:** DISABLED everywhere (no ElevenLabs, no bundled voice/synthesized-soundtrack paths).
- **Headless browser rendering:** Unavailable due to blocked Playwright CDN; log and skip browser-dependent smoke tests in this sandbox.
- **Secrets:** Environment variables only (`.env` gitignored).
- **Personal profiles:** `profiles/personal/` gitignored and never committed.
- **Publishing / spending / external sends:** Explicit user approval required.
