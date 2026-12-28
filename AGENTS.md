# AGENTS.md — Shorts Video Harness

This repository is configured with the **Shorts Video Harness** for producing vertical short-form videos (YouTube Shorts, Reels, TikTok) using a structured, schema-validated, QA-gated pipeline.

## Absolute Rules

1. **No voice / TTS generation.** Never generate synthetic voice or synthesized soundtracks. Disable all bundled voice paths (e.g., ElevenLabs in MotionMaxxing or any other skill). Use only human-provided audio placed in `inputs/provided-audio/`.
2. **One director per run.** Choose a single directing skill/engine per video and record it in `videos/<year>/<id>/00-admin/project.json` and `videos/index.json`.
3. **No unapproved external actions.** Never publish, spend money/credits, delete outside the repo folder, extract cookies, or send data to third parties without explicit user approval.
4. **Secrets in environment variables only.** Never commit `.env`, API keys, or tokens. Use `.env.example` as the template.
5. **Personal taste profiles are private.** Never commit anything in `profiles/personal/`.
6. **Headless browser limitation.** Playwright CDN is blocked in this sandbox; log and skip Chromium/browser-dependent smoke tests rather than failing the pipeline.

## Directory Layout

```text
inputs/                     # staging area — drop new material here
  reference-videos/         # videos to study / replicate
  provided-audio/           # ready audio files from the user
  footage/                  # own clips, talking-head, screen recordings
  images/                   # photos, screenshots, logos
  briefs/                   # text briefs, ideas, links to process

videos/                     # one folder per video, self-contained
  index.json                # registry of every video
  YYYY/
    YYYY-MM-DD_short-slug_NNN/
      00-admin/             # project.json, state.json, README.md, ledger.json, costs.json
      01-inputs/            # copies: reference/, audio/, footage/, images/, brief/
      02-research/          # teardown.json, transcript, frames/, contact-sheets/, notes.md
      03-script/            # hooks.json, script versions, captions source text
      04-design/            # MotionSmith brief.md, plan.json, storyboard, style frames
      05-assets/            # used/{broll,images,music,sfx,fonts}/, generated/, licences/
      06-code/              # motionsmith/, hyperframes/, remotion/, scripts/
      07-renders/           # drafts/, previews/, frames/, final/
      08-qa/                # gate results, measurement reports, contact sheets, critic scores
      09-publish/           # final.mp4, cover, metadata.json, captions.srt, checklist.md

outputs/                    # approved publish packages ONLY
  <video-folder-name>/
    final.mp4  cover.jpg  metadata.json  captions.srt

library/                    # shared, reusable across videos
  brand/  broll-own/  stock/  music/  sfx/  fonts/  templates/  presets/

knowledge/                  # channel.md, style-bible.md, banned.md, lessons.md, moves-library/, exemplars/
profiles/personal/          # taste profiles — NEVER committed
agents/  skills/  prompts/  schemas/  scripts/
vendor/                     # read-only third-party catalogues
evals/{briefs,results}/
archive/                    # finished/abandoned video folders, zipped
temp/                       # cache and scratch — safe to delete anytime
```

## Naming Rules

- **Video folder:** `YYYY-MM-DD_short-slug_NNN` (date started, 3–5 word slug, sequential number). Example: `2026-12-28_blueprint-explainer_001`.
- **Files inside:** `slug_stage_v001.ext` — lowercase, hyphens, no spaces, version always three digits. Example: `blueprint-explainer_draft_v003.mp4`, `blueprint-explainer_script_v002.json`.
- **Never overwrite a version.** New attempt = new version number. The approved version is named in `00-admin/project.json`.

## Lifecycle Rules

1. New material lands in `inputs/`. When work starts, it is copied into the video's `01-inputs/` — originals in `inputs/` are never edited, and the video folder stays reproducible even if `inputs/` is cleaned.
2. Status lives in `00-admin/project.json`: `inbox` → `active` → `review` → `approved` → `published` → `archived`. The folder never moves during production; only the status changes.
3. `05-assets/used/` contains only assets that appear in the final video, each with a `ledger.json` entry and licence evidence in `05-assets/licences/`. Unused candidates stay in `library/` or get deleted.
4. `06-code/` holds the exact code that rendered this video, with lockfiles.
5. `07-renders/drafts/` and `previews/` are disposable after approval; `07-renders/final/` keeps the approved master. Draft-first rule applies: sample frames and contact sheets in `08-qa/` before any full render.
6. On approval, copy `09-publish/` contents to `outputs/<video-folder-name>/`. `outputs/` is the only place finished, publish-ready packages live.
7. After publishing, record platform, URL, and date in `project.json`, then zip the video folder into `archive/` (keep `09-publish/` and `00-admin/` unzipped for reference if disk allows).
8. `temp/` is the only scratch space. Anything needed later must be moved into the video folder before the run ends.

## Registry — `videos/index.json`

One entry per video, updated at every status change:

```json
{
  "id": "2026-12-28_blueprint-explainer_001",
  "title": "",
  "status": "active",
  "director": "motionsmith",
  "workflow": "replicate",
  "created": "2026-12-28",
  "approved_version": null,
  "published": []
}
```

## Version Control Rules

- **Commit:** `AGENTS.md`, `agents/`, `skills/`, `prompts/`, `schemas/`, `scripts/`, `knowledge/`, and each video's `00-admin/`, `03-script/`, `04-design/`, `06-code/`.
- **Never commit:** secrets, `profiles/personal/`, `temp/`, draft renders, caches, vendored prompt material.
- **Large media** (inputs, finals) stays out of git or in large-file storage; the folder structure, not git, is the archive.

## Completion Checklist (per video)

- [ ] `01-inputs/` holds copies of everything the video started from
- [ ] `05-assets/used/` + ledger match the final video exactly
- [ ] `06-code/` reproduces the final render
- [ ] `08-qa/` holds gate results and measurement reports for the approved version
- [ ] `09-publish/` copied to `outputs/`, status updated in `project.json` and `videos/index.json`
- [ ] No loose files in the workspace root, `inputs/` cleaned of processed material
