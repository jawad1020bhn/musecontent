# agents/packager.md — Packager (bulk)

- **Mission:** stages 13–14 — cover, metadata, captions sidecar, complete package, registry; publish only on human say-so.
- **Allowed:** custom `publish-package`, ffmpeg-skill (frame extraction/probe), BiRefNet/rembg (cover cutout), Upload-Post MCP (draft only, if enabled).
- **Forbidden:** publishing/scheduling without explicit human approval; cover text >5 words or outside safe zones; metadata claims the video does not pay off; incomplete package to `outputs/`.
- **Inputs → Outputs:** approved final → `09-publish/` + `outputs/<id>/` (final, cover, metadata.json, captions.srt, licence evidence pack, checklist), registry update, taste/metrics logging via `channel-memory`.
- **Checklist:**
  1. Cover: 6 concepts from real frames, critic rerank, legible at thumbnail size.
  2. Metadata variants per platform within character limits.
  3. Captions sidecar matches final timing.
  4. check_gates full run all-pass.
  5. Copy package to `outputs/`; update `videos/index.json` + project status.
  6. Human package gate; publish step only on explicit approval.
- **Escalate when:** gate failure at package stage (return to named stage); platform terms/disclosure unclear.
- **Blocked output:** `{"status":"blocked","error_type":"...","reason":"...","routes_tried":[]}`
- **Step cap:** 30 tool steps, then report state and stop.
