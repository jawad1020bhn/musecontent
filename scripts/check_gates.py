#!/usr/bin/env python3
"""Mechanical gate checker for the Shorts Video Harness.

Usage:
  python3 scripts/check_gates.py <video-dir> --stage pre-render
  python3 scripts/check_gates.py <video-dir> --stage publish

Exit codes:
  0 = all required gates passed
  1 = one or more hard gates failed (STOP production / block promotion to outputs/)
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

MIN_CRITIC_SCORE = 75
MAX_TEXT_COVERAGE_PCT = 35
MIN_VISUAL_ASSET_PCT = 65


def find_chromium() -> str | None:
    for candidate in ("chromium", "chromium-browser", "google-chrome", "chrome"):
        found = shutil.which(candidate)
        if found:
            return found
    return None


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def check_structure(video_dir: Path, errors: list[str]) -> None:
    for rel in REQUIRED_DIRS:
        p = video_dir / rel
        if not p.is_dir():
            fail(errors, f"Missing required directory: {rel}")


def check_design(video_dir: Path, errors: list[str]) -> None:
    design = video_dir / "04-design"
    if not (design / "brief.md").is_file():
        fail(errors, "Missing 04-design/brief.md")
    if not ((design / "storyboard.md").is_file() or (design / "storyboard.json").is_file()):
        fail(errors, "Missing 04-design/storyboard.md (or storyboard.json)")

    style_frames = design / "style-frames"
    if not style_frames.is_dir() or not any(style_frames.iterdir()):
        fail(errors, "Missing approved style frames in 04-design/style-frames/")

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


def check_publish(video_dir: Path, errors: list[str]) -> None:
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

    pub = video_dir / "09-publish"
    for req in ("final.mp4", "cover.jpg", "metadata.json", "captions.srt"):
        if not (pub / req).is_file():
            fail(errors, f"Missing 09-publish/{req}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check mandatory harness gates for a video folder.")
    parser.add_argument("video_dir", type=Path, help="Path to videos/YYYY/<video-id>")
    parser.add_argument("--stage", choices=("pre-render", "publish"), default="pre-render")
    args = parser.parse_args()

    errors: list[str] = []
    if not args.video_dir.is_dir():
        print(f"FAIL: video dir not found: {args.video_dir}", file=sys.stderr)
        return 1

    if not find_chromium():
        fail(errors, "HARD RULE: Chromium/headless Chrome is unavailable. STOP production; unapproved fallback renderers (e.g. PIL) are forbidden.")

    check_structure(args.video_dir, errors)
    check_research(args.video_dir, errors)
    check_design(args.video_dir, errors)
    check_assets(args.video_dir, errors)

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
