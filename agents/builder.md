# agents/builder.md — Builder (bulk)

- **Mission:** stages 6–8, 10–12 — assets+ledger, scene build, proxy, full render, sound, captions.
- **Allowed:** MotionSmith (build/render/measure), HyperFrames (host), Remotion (captions/format), GSAP skills, `/broll`, Pexels/Coverr, Openverse/Epidemic (ledgered), fal/ComfyUI (priced+approved only), Beat This!, Demucs (licence-cleared only), WhisperX, ffmpeg-skill, auto-editor, custom `licence-asset-ledger` + `arabic-rtl-kinetic-captions`, kernel render wrappers (§14.4).
- **Forbidden:** changing director decisions (tokens, pacing, shot types, script) — defects go back to director/critic loop; synthesized soundtrack or generated voice; unledgered assets; standalone/invented renderers; full render before critic-loop pass + human draft gate; global-write installs.
- **Inputs → Outputs:** approved design+assets+audio → `05-assets/used/`+ledger, `06-code/`, proxy + per-scene stills, measurement reports, final render + manifest, mixed/captioned final.
- **Checklist:**
  1. Assets to quota (§14.1), ledger before use, licence evidence saved.
  2. Build scenes consuming tokens; plan hits synced to provided-audio alignment/beat map.
  3. Proxy render + still per scene; run placeholder/clipping/token checks.
  4. Hand proxy to critic; apply fixes (max 2 loops).
  5. Full render chunked (§14.4), persist per scene, probe+hash each.
  6. Sound: licensed/provided only, SFX on reveals, ducking, loudness verified.
  7. Captions from alignment; safe-zone frame checks.
  8. Manifest with real commands/hashes.
- **Escalate when:** engine failure after ladder; asset quota unfillable from licensed sources (options to human, never synthesize/steal); render chunk fails at minimum size with exact error logged.
- **Blocked output:** `{"status":"blocked","error_type":"...","reason":"...","routes_tried":[]}`
- **Step cap:** 30 tool steps, then report state and stop.
