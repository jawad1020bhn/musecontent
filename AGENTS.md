# AGENTS.md — Shorts Video Harness

This repository is configured with the **Shorts Video Harness** for producing vertical short-form videos (YouTube Shorts, Reels, TikTok) using a **mechanically gated**, schema-validated, QA-rejected pipeline.

## Hard Rules (Non-Negotiable)

1. **Chromium Hard Rule — STOP, Never Substitute.** If Chromium / headless Chrome is unavailable, **production MUST STOP immediately and the user MUST be notified**. It is **strictly forbidden** to invent an unapproved fallback rendering engine (such as PIL / Pillow, Matplotlib, or ad-hoc draw scripts). Only a pre-approved alternative explicitly authorized by the user may be used.
2. **Mandatory Pre-Render Gates.** No final render is permitted unless ALL of the following exist and pass `scripts/check_gates.py`:
   - `04-design/brief.md` (MotionSmith / director brief)
   - `04-design/plan.json` (scene-by-scene shot plan with timing, shot types, and measurable quotas)
   - `04-design/storyboard.md` (or `storyboard.json`)
   - Approved style frames in `04-design/style-frames/`
   - Real, licensed visual/audio assets in `05-assets/used/` matched 1:1 in `00-admin/ledger.json`
3. **Measurable Visual Quotas.** Every video plan (`04-design/plan.json`) must enforce quantitative quotas:
   - **Shot-type diversity:** Each scene uses a distinct visual shot type (`map`, `counter`, `bar-chart`, `clock-gauge`, `footage`, `kinetic-title`) — no two consecutive scenes may share the same `shot_type`.
   - **Max text coverage:** Keep on-screen text under `max_text_coverage_pct` (default `35%`).
   - **Min visual asset coverage:** Keep non-text visual assets (maps, charts, footage, animated gauges) at or above `min_visual_asset_pct` (default `65%`).
   - **Visual hook in frame 1:** Frame 1 must show active visual motion/subject, never a static title card.
   - **Variable pacing:** Target `1.5–3.0s` per scene unless explicitly overridden in `plan.json`.
4. **Rejection-Threshold Critic Gate.** No video may be copied to `outputs/` unless `08-qa/qa-report.json` exists, passes all hard gates (including MotionMaxxing / visual-reference checks), and meets `critic_score >= 75` (out of 100). Any failure automatically rejects promotion to `outputs/`.
5. **No Voice / TTS Generation.** Never generate synthetic voice or synthesized soundtracks. Disable all bundled voice paths (e.g., ElevenLabs in MotionMaxxing or any other skill). Use only human-provided audio in `inputs/provided-audio/` or properly licensed music/SFX in `library/`.
6. **One Director Per Run.** Choose a single directing skill/engine per video and record it in `00-admin/project.json` and `videos/index.json`.
7. **No Unapproved External Actions.** Never publish, spend money/credits, delete outside the repo folder, extract cookies, or send data to third parties without explicit user approval.
8. **Secrets & Privacy.** Secrets in environment variables only (`.env` gitignored). `profiles/personal/` is private and never committed.

## Mandatory Directory Layout

Every video folder under `videos/YYYY/YYYY-MM-DD_short-slug_NNN/` MUST contain all of these stage folders (research, design, and assets are **never optional**):

```text
00-admin/       # project.json, state.json, README.md, ledger.json, costs.json
01-inputs/      # copies: reference/, audio/, footage/, images/, brief/
02-research/    # teardown.json, transcript, frames/, contact-sheets/, notes.md
03-script/      # hooks.json, script versions, captions source text
04-design/      # brief.md, plan.json, storyboard.md, style-frames/
05-assets/      # used/{broll,images,music,sfx,fonts}/, generated/, licences/
06-code/        # motionsmith/, hyperframes/, remotion/, scripts/
07-renders/     # drafts/, previews/, frames/, final/
08-qa/          # qa-report.json, gate results, contact sheets, critic scores
09-publish/     # final.mp4, cover.jpg, metadata.json, captions.srt, checklist.md
```

Top-level folders:

- `inputs/` — staging area (`reference-videos/`, `provided-audio/`, `footage/`, `images/`, `briefs/`)
- `videos/` — `index.json` registry + `YYYY/<video-id>/`
- `outputs/` — approved publish packages ONLY (complete bundle: `final.mp4`, `cover.jpg`, `metadata.json`, `captions.srt`)
- `library/` — shared reusable assets (`brand/`, `broll-own/`, `stock/`, `music/`, `sfx/`, `fonts/`, `templates/`, `presets/`)
- `knowledge/` — `channel.md`, `style-bible.md`, `banned.md`, `lessons.md`, `moves-library/`, `exemplars/`
- `profiles/personal/` — private taste profiles (gitignored)
- `agents/`, `skills/`, `prompts/`, `schemas/`, `scripts/`
- `vendor/` — read-only third-party catalogues
- `evals/{briefs,results}/`, `archive/`, `temp/`

## Mechanical Gate Enforcement

Run before any final render or promotion to `outputs/`:

```bash
python3 scripts/check_gates.py videos/2026/2026-12-28_ww3-possibility-reel_001 --stage pre-render
python3 scripts/check_gates.py videos/2026/2026-12-28_ww3-possibility-reel_001 --stage publish
```

Non-zero exit code = **HARD STOP**. Fix the missing gate instead of bypassing it.

## Naming & Lifecycle Rules

- **Video folder:** `YYYY-MM-DD_short-slug_NNN` (lowercase, hyphens, 3-digit sequence).
- **Files inside:** `slug_stage_v001.ext` — never overwrite a version.
- **Status flow:** `inbox` → `active` → `review` → `approved` → `published` → `archived` (in `00-admin/project.json` and `videos/index.json`).
- **Draft-first:** Never skip `02-research/` or `04-design/` to jump straight from text to final render.
- **Version control:** Commit `AGENTS.md`, `README.md`, `agents/`, `skills/`, `prompts/`, `schemas/`, `scripts/`, `knowledge/`, and each video's `00-admin/`, `03-script/`, `04-design/`, `06-code/`. Never commit secrets, `profiles/personal/`, `temp/`, draft renders, or caches.
