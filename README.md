# musecontent — Shorts Video Harness

Production harness for vertical short-form video (YouTube Shorts, Reels, TikTok) with **mechanical pre-render and publish gates**.

## Hard Rules (Summary)

- **Chromium required:** If Chromium is unavailable, **stop production and notify the user**. Unapproved fallback renderers (e.g., PIL/Pillow) are forbidden.
- **No direct text-to-render:** Every video must pass `04-design/` (`brief.md`, `plan.json`, `storyboard.md`, `style-frames/`) and `05-assets/used/` + `ledger.json` before rendering.
- **Measurable quotas:** Distinct shot types per consecutive scene, max text coverage, min visual asset coverage, visual hook in frame 1, variable pacing (`1.5–3.0s`).
- **QA rejection gate:** `08-qa/qa-report.json` must pass all gates with `critic_score >= 75/100` before anything enters `outputs/`.
- **No voice/TTS generation:** Only human-provided audio or licensed music/SFX.

## Gate Checker

```bash
python3 scripts/check_gates.py videos/<year>/<video-id> --stage pre-render
python3 scripts/check_gates.py videos/<year>/<video-id> --stage publish
```

## Directory Structure

- `inputs/` — staging (`reference-videos/`, `provided-audio/`, `footage/`, `images/`, `briefs/`)
- `videos/` — `index.json` registry + self-contained `YYYY/<video-id>/` runs (`00-admin` through `09-publish`, all mandatory)
- `outputs/` — approved complete publish packages ONLY (`final.mp4`, `cover.jpg`, `metadata.json`, `captions.srt`)
- `library/` — shared reusable brand & media assets
- `knowledge/` — `channel.md`, `style-bible.md`, `banned.md`, `lessons.md`, `moves-library/`, `exemplars/`
- `scripts/` — mechanical gate scripts (`check_gates.py`)
- `agents/`, `skills/`, `prompts/`, `schemas/`, `evals/`, `archive/`, `temp/`, `vendor/`

See `AGENTS.md` for full rules and `install-log.md` for installed runtimes/skills.
