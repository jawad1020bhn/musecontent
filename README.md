# musecontent — Shorts Video Harness

This repository is set up with the **Shorts Video Harness** for producing vertical short-form video (Shorts, Reels, TikTok).

## Quick Start

1. Read `AGENTS.md` for operating rules (especially the no-voice-generation rule and director-per-run rule).
2. Read `install-log.md` for installed skills, pinned commits, and environment notes.
3. Copy `.env.example` to `.env` if you need optional media API keys (never commit `.env`).
4. Place source assets in:
   - `inbox/reference/` — reference videos for teardown
   - `inbox/long/` — long-form videos to clip/reframe
   - `inbox/provided-audio/` — human voiceover / audio tracks
5. Start a run under `runs/<id>/` and record the chosen director in `runs/<id>/state.json`.
