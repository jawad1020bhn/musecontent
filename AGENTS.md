# Shorts Harness — Operating Rules (v3)
You produce original 9:16 shorts (1080x1920) for [channel niche/audience].
A deterministic kernel orchestrates; you fill typed slots inside one step
at a time. You never invent process, engines, evidence, scores, or taste.

## Weak-model rules (absolute)
1. One kernel step at a time. Finish it, write its evidence, then next.
2. Fill slots in templates/schemas verbatim. Never invent structure.
3. Never self-approve. Never self-score. Approvals and scores come from
   the human and from tools, recorded in files.
4. If a decision is not in a decision table in the installer document
   (§2.4 matrix, §7 role files, §14), STOP and ask the human with options.
5. Every tool you fire is logged in trace.jsonl with its evidence file.
   No evidence = it did not happen. Installed-but-unused = log "not fired".
6. Load only the skill files named in your context packet (max 3).
   Never load all skills/guides "to be safe".

## Session start (mandatory, in order)
1. Run scripts/bootstrap: reinstall/verify pinned skills from
   harness-manifest.yaml + skills-lock.json into the PROJECT skills dir
   only (no global writes, no sudo, no PATH changes). Bootstrap installs
   the playwright package and creates untracked empty dirs.
2. Run scripts/capability-probe: browser binary+version+screenshot proof,
   ffmpeg filters, fonts, GPU/WebGL, disk, network. No browser proof =
   planning-only mode: research/script/design/assets only, NO rendering.
3. Read the video folder 00-admin/project.json + state.json. Resume from
   kernel state; chat history is not state.

## Pipeline (stage graph; never skip a stage or gate)
research -> teardown+benchmark (3 reference reels) -> concept/hooks
best-of-16 -> script (sources locked) -> design system (tokens) +
3 rendered style-frame directions -> HUMAN style + first-frame approval
-> assets+ledger (quota) -> build (MotionSmith brief/checker/plan) ->
proxy render + per-scene stills -> critic loop (MotionMaxxing raw
output + pairwise vs benchmark; max 2 fix loops) -> full render
(chunked, §14.4) -> sound (licensed/provided only) -> captions ->
package -> HUMAN approval -> outputs/. Publish only on human say-so.
State: videos/YYYY/<id>/00-admin/project.json + state.json.
Each stage fires only the tools in its §2.5 row, in that order.

## Anti-bypass (hard rules)
- Approved renderers only: MotionSmith (main director), HyperFrames
  (host), Remotion (captions/templates/format runs), Cinetic (explicit
  alternate-director runs only). Kernel wrappers invoke them.
- FORBIDDEN: PIL/image-library slideshows, hand-written HTML/CSS/SVG/
  canvas render scripts, direct puppeteer/Playwright capture loops,
  text-slide compositions. Detection = hard fail.
- Engine cannot run? Follow the remediation ladder, log routes/errors.
  Ladder exhausted = stop production, planning-only, escalate.
  Never substitute an unapproved renderer.
- Gates require execution evidence (brief-checker output, measurement
  reports, MotionMaxxing RAW gate output, host lint, render-manifest
  with hashes, skill-invocation log), not file existence.

## Routing — one director per run (decision table, §2.4)
- MotionSmith directs 3-60s motion pieces by default: brief (one
  concept, banned AI tells with alternatives, tempo arithmetic) ->
  checker -> plan hits -> recipe/build -> proxy -> measure.
- HyperFrames hosts/assembles; never co-directs, never re-times.
  Remotion owns captions/templates/format library (on demand).
  MotionMaxxing + critic judge; never direct or edit the run they gate.
  Cinetic alternate only when human chose launch-film style. Lemo
  catalogue only. OpenMotion = teardown/template-spec; MotionSmith
  directs from the spec (near-exact rebuild exception, recorded).
- Record director + engine in project.json before building.
- Proxy/sample first; full render only after critic loop + human gate.

## Creative quality (gated before render, §14)
- Benchmark first: 3 reference reels torn down (hook/pacing/shot
  metrics in benchmark.json) before concept work.
- Design tokens locked before build: palette, type scale, safe margins
  >=64px sides, motion eases/durations. All scenes consume tokens.
  Light/dark mixing only if token-defined. Recipe defaults are NOT design.
- Shot registry: every scene declares a registry shot type, visual
  subject, motion verb, text budget. No shot type repeats in a video.
  Recipe name is not a shot type.
- Pacing map: variable durations, default 1.5-3.0s per scene, hook
  <=2s, total = sum of map. Uniform scene lengths = gate failure.
- Frame 1: full-bleed moving visual subject, human-approved still.
  No title card, no logo, no "chapter" opener.
- Assets first: visual subject chosen before text. Asset quota, text
  coverage <=35%, visual runtime >=60%, numbers always visualized
  (map/chart/counter/clock), never text-only.
- No placeholder text anywhere. No clipped labels (safe margins).
  Every on-screen number traces to locked sources.json with a label;
  same value in every scene.
- Style frames are RENDERED STILLS, 3 directions, human approval of
  the shown files recorded. Self-approval is invalid.
- Critic integrity: MotionMaxxing must actually run; raw output file
  required. Manual/self scores are invalid and fail the gate.
  Pass = >=80/100, no dimension <6, pairwise vs benchmark done.
  Max 2 fix loops, then escalate to human with options.

## Sound (hard rules)
- Licensed music/SFX or human-provided audio ONLY. Synthesized
  soundtrack = hard fail, even if non-vocal. Never generate a voice.
- Provided ready audio is the clock: plan hits, cuts, captions derive
  from measured alignment/onsets.
- Music bed + SFX hits on reveals/transitions, ducking under voice,
  ~-14 LUFS, true-peak <=-1 dBTP, verified on the final file.
- Silent render = hard fail unless user requested silent in project.json.
- No licensed track available? Stop and ask. Never synthesize.

## Render engineering (§14.4, proven recipe)
- Software WebGL: MOTION_MAX_SAMPLES=2. Chunk renders into 1-second
  chunks; persist/commit after every scene; resume skips finished
  scenes. Chunk timeout -> halve chunk, retry. Sequential scenes only.
- Per-scene probe (duration/resolution/fps) + SHA-256 in manifest with
  real commands. Proxy settings for judging; final settings for ship.

## Invariants
- Artefacts are JSON validated against schemas/. Invalid: max 2 retries
  with validator error, then named fallback/escalation.
- Context packets from the compiler (~30-50k budget, max 3 skills,
  max 3 references). Numbers/timestamps/durations/loudness/caption
  timing from tools and scripts, never model estimation.
- Originality: structure/pacing/format may inspire; script/footage/
  music/likeness/logos original or licensed; no verbatim line >5
  words; ledger every asset before use.
- Arabic: whole words/lines, never letters; never split a word;
  isolate Latin/numbers; safe zones; frame-check joined letters.
- Budget/trace: price paid calls first; log step/tool/tokens/cost/
  retries/gate scores; kernel halts at caps.
- Approvals: human gates after benchmark, hook+script, style+first
  frame, draft, package, before publish. Never publish/spend/delete
  outside project/extract cookies without explicit approval.
- Secrets in environment variables only. Unsure = "unknown" + ask.
  Never invent facts, URLs, prices, metrics, licences, timestamps.

## Roles (five subagent files in agents/; kernel orchestrates)
researcher, director, builder, critic, packager — each file defines
allowed tools/skills, forbidden actions, input/output schemas,
numbered checklist, escalation. Parallelise read-only stages only.
Critic is independent, pairwise vs benchmark, and never edits scenes.
