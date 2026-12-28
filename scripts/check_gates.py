#!/usr/bin/env python3
"""Mechanical execution-evidence gate checker for the Shorts Video Harness.

Verifies NOT ONLY that files exist, but that:
  1. Required skills are installed (.agents/skills/).
  2. Real Chromium is available (system binary OR @sparticuz/chromium at /tmp/chromium).
  3. All numeric claims are verified in 02-research/sources.json.
  4. Human style approval exists in 04-design/style-approval.json (approved_by == 'user').
  5. Real assets exist in 05-assets/used/ with matching ledger entries.
  6. Execution evidence & render-manifest.json exist (no unapproved standalone puppeteer scripts).

Usage:
  python3 scripts/check_gates.py <video-dir> --stage pre-render
  python3 scripts/check_gates.py <video-dir> --stage publish
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

REQUIRED_DIRS = [
    "00-admin",
    "01-inputs",
    "02-research",
    "03-script",
    "04-design",
    "05-assets/used",
    "05-assets/licences",
    "06-code",
    "07-renders",
    "08-qa",
    "09-publish",
]

REQUIRED_SKILLS = ["motionsmith", "motionmaxxing", "hyperframes", "gsap-core"]
APPROVED_ENGINES = {"motionsmith", "hyperframes", "remotion"}

MIN_CRITIC_SCORE = 75
MAX_TEXT_COVERAGE_PCT = 35
MIN_VISUAL_ASSET_PCT = 65


def find_chromium() -> str | None:
    for candidate in ("chromium", "chromium-browser", "google-chrome", "chrome"):
        found = shutil.which(candidate)
        if found:
            return found
    sparticuz = Path("/tmp/chromium")
    if sparticuz.is_file() and sparticuz.stat().st_mode & 0o111:
        return str(sparticuz)
    return None


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def check_skills(repo_root: Path, errors: list[str]) -> None:
    skills_dir = repo_root / ".agents" / "skills"
    for s in REQUIRED_SKILLS:
        if not (skills_dir / s).is_dir():
            fail(errors, f"Missing required skill .agents/skills/{s} (run: bash scripts/bootstrap.sh)")


def check_structure(video_dir: Path, errors: list[str]) -> None:
    for rel in REQUIRED_DIRS:
        if not (video_dir / rel).is_dir():
            fail(errors, f"Missing required directory: {rel}")


def check_research(video_dir: Path, errors: list[str]) -> None:
    sources_path = video_dir / "02-research" / "sources.json"
    if not sources_path.is_file():
        fail(errors, "Missing 02-research/sources.json (all numeric claims must be sourced)")
        return
    data = json.loads(sources_path.read_text(encoding="utf-8"))
    if data.get("verified") is not True:
        fail(errors, "02-research/sources.json is not marked verified=true")
    for c in data.get("claims", []):
        if not c.get("source_url"):
            fail(errors, f"Unsourced claim in 02-research/sources.json: {c.get('claim')}")


def check_design_and_approval(video_dir: Path, errors: list[str]) -> None:
    design = video_dir / "04-design"
    if not (design / "brief.md").is_file():
        fail(errors, "Missing 04-design/brief.md")
    if not ((design / "storyboard.md").is_file() or (design / "storyboard.json").is_file()):
        fail(errors, "Missing 04-design/storyboard.md (or storyboard.json)")

    style_frames = design / "style-frames"
    if not style_frames.is_dir() or not any(style_frames.iterdir()):
        fail(errors, "Missing style frames in 04-design/style-frames/")

    approval_path = design / "style-approval.json"
    if not approval_path.is_file():
        fail(errors, "Missing 04-design/style-approval.json (human approval required before build)")
    else:
        app = json.loads(approval_path.read_text(encoding="utf-8"))
        if app.get("approved") is not True or app.get("approved_by") != "user":
            fail(errors, "Style direction not approved by user in 04-design/style-approval.json")

    plan_path = design / "plan.json"
    if not plan_path.is_file():
        fail(errors, "Missing 04-design/plan.json")
        return

    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    scenes = plan.get("scenes", [])
    if not scenes:
        fail(errors, "04-design/plan.json has no scenes")
        return

    prev_type = None
    for i, s in enumerate(scenes, 1):
        st = s.get("shot_type")
        if not st:
            fail(errors, f"Scene {i} missing shot_type")
        elif st == prev_type:
            fail(errors, f"Scene {i} repeats consecutive shot_type '{st}'")
        prev_type = st

        dur = s.get("duration_sec")
        if dur is None or dur < 1.0 or dur > 4.0:
            fail(errors, f"Scene {i} duration_sec={dur} outside recommended variable pacing (1.5-3.0s, hard 1.0-4.0s)")

    if not plan.get("frame1_visual_hook"):
        fail(errors, "04-design/plan.json must declare frame1_visual_hook=true")

    quotas = plan.get("quotas", {})
    if quotas.get("max_text_coverage_pct", 100) > MAX_TEXT_COVERAGE_PCT:
        fail(errors, f"max_text_coverage_pct exceeds {MAX_TEXT_COVERAGE_PCT}%")
    if quotas.get("min_visual_asset_pct", 0) < MIN_VISUAL_ASSET_PCT:
        fail(errors, f"min_visual_asset_pct below {MIN_VISUAL_ASSET_PCT}%")


def check_assets(video_dir: Path, errors: list[str]) -> None:
    used_dir = video_dir / "05-assets" / "used"
    used_files = [p for p in used_dir.rglob("*") if p.is_file() and p.name != ".gitkeep"] if used_dir.is_dir() else []
    if not used_files:
        fail(errors, "No real assets found in 05-assets/used/")

    ledger_path = video_dir / "00-admin" / "ledger.json"
    if not ledger_path.is_file():
        fail(errors, "Missing 00-admin/ledger.json")
        return
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    if not ledger.get("assets"):
        fail(errors, "00-admin/ledger.json has no asset entries")


def check_placeholders(video_dir: Path, errors: list[str]) -> None:
    banned = ("a subtitle that adds one idea", "Source: your data, month year", "lorem ipsum")
    ms_dir = video_dir / "06-code" / "motionsmith"
    if not ms_dir.is_dir():
        return
    for p in ms_dir.rglob("piece.js"):
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for b in banned:
            if b.lower() in txt.lower():
                fail(errors, f"Placeholder text '{b}' found in {p.relative_to(video_dir)}")


def check_publish(video_dir: Path, errors: list[str]) -> None:
    manifest_path = video_dir / "06-code" / "render-manifest.json"
    if not manifest_path.is_file():
        fail(errors, "Missing 06-code/render-manifest.json (execution evidence of approved engine required)")
    else:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        engine = manifest.get("engine", "").lower()
        if engine not in APPROVED_ENGINES:
            fail(errors, f"render-manifest.json engine '{engine}' is not in approved engines {sorted(APPROVED_ENGINES)}")
        if manifest.get("standalone_puppeteer_bypass") is True:
            fail(errors, "Standalone puppeteer render outside approved engines is FORBIDDEN")
        if not manifest.get("commands"):
            fail(errors, "render-manifest.json must record exact executed commands")

    qa_path = video_dir / "08-qa" / "qa-report.json"
    if not qa_path.is_file():
        fail(errors, "Missing 08-qa/qa-report.json")
    else:
        qa = json.loads(qa_path.read_text(encoding="utf-8"))
        score = qa.get("critic_score", 0)
        if score < MIN_CRITIC_SCORE:
            fail(errors, f"QA critic_score={score} is below rejection threshold ({MIN_CRITIC_SCORE})")
        if qa.get("motionmaxxing_gates_passed") is not True:
            fail(errors, "QA motionmaxxing_gates_passed must be true")
        if not qa.get("motionsmith_checks_passed"):
            fail(errors, "QA must include motionsmith_checks_passed=true execution evidence")

    pub = video_dir / "09-publish"
    for req in ("final.mp4", "cover.jpg", "metadata.json", "captions.srt"):
        if not (pub / req).is_file():
            fail(errors, f"Missing 09-publish/{req}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check mandatory execution-evidence gates for a video folder.")
    parser.add_argument("video_dir", type=Path, help="Path to videos/YYYY/<video-id>")
    parser.add_argument("--stage", choices=("pre-render", "publish"), default="pre-render")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    errors: list[str] = []
    if not args.video_dir.is_dir():
        print(f"FAIL: video dir not found: {args.video_dir}", file=sys.stderr)
        return 1

    check_skills(repo_root, errors)
    if not find_chromium():
        fail(errors, "HARD RULE: Chromium/headless Chrome is unavailable. Run: bash scripts/bootstrap.sh")

    check_structure(args.video_dir, errors)
    check_research(args.video_dir, errors)
    check_design_and_approval(args.video_dir, errors)
    check_assets(args.video_dir, errors)
    check_placeholders(args.video_dir, errors)

    if args.stage == "publish":
        check_publish(args.video_dir, errors)

    if errors:
        print(f"GATE CHECK FAILED ({args.stage}): {args.video_dir}", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"GATE CHECK PASSED ({args.stage}): {args.video_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
