#!/usr/bin/env python3
"""Atomically record deep verification state in study/<sem>/<course>/.manifest.json.

Snapshots authoritative SHA-256 hashes of every study/*.md file (excluding VERIFY_REPORT.md)
and every tier1/tier2 source in originals/<sem>/<course>/ so any future edit or Moodle sync
automatically flags the course's verification status as STALE.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
SKILLS_DIR = SCRIPT_DIR.parents[1]
CONDENSE_SCRIPTS = SKILLS_DIR / "condense" / "scripts"
sys.path.insert(0, str(CONDENSE_SCRIPTS))
sys.path.insert(0, str(SCRIPT_DIR))

from inventory_course import load_manifest, sha256_file  # noqa: E402
from static_audit import compute_study_fingerprints  # noqa: E402
from update_manifest import atomic_write_json  # noqa: E402


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def main() -> int:
    default_root = Path(__file__).resolve().parents[4]
    parser = argparse.ArgumentParser(description="Record verification state in course .manifest.json.")
    parser.add_argument("--course", required=True, help="Course folder name (e.g., STA_DS)")
    parser.add_argument("--sem", default="sem1", help="Semester folder (default: sem1)")
    parser.add_argument("--root", default=str(default_root), help="Coursework root path")
    parser.add_argument(
        "--verdict",
        required=True,
        choices=["PASS", "PASS_WITH_WARNINGS", "FAIL"],
        help="Overall verification verdict",
    )
    parser.add_argument("--scope", default="full_course", help="Scope audited (e.g., full_course or 03_hypothesentests.md)")
    parser.add_argument("--p0", type=int, default=0, help="Unresolved P0 blocker count")
    parser.add_argument("--p1", type=int, default=0, help="Unresolved P1 major count")
    parser.add_argument("--p2", type=int, default=0, help="Advisory P2 count")
    parser.add_argument("--external-checks", type=int, default=0, help="Count of external/computational checks performed")
    parser.add_argument("--visual-pages", type=int, default=0, help="Count of rendered PDF pages visually inspected")
    parser.add_argument("--notes", default="", help="Short summary of audit outcome")
    args = parser.parse_args()

    # Enforce hard verdict invariant: cannot record PASS if unresolved P0 > 0 or P1 > 0
    if args.verdict == "PASS" and (args.p0 > 0 or args.p1 > 0):
        print(
            f"Error: Cannot record PASS with unresolved defects (p0={args.p0}, p1={args.p1}).",
            file=sys.stderr,
        )
        return 1
    if args.verdict == "PASS_WITH_WARNINGS" and args.p0 > 0:
        print(
            f"Error: Cannot record PASS_WITH_WARNINGS with unresolved P0 blockers (p0={args.p0}).",
            file=sys.stderr,
        )
        return 1

    root = Path(args.root).resolve()
    orig_dir = root / "originals" / args.sem / args.course
    study_dir = root / "study" / args.sem / args.course
    manifest_path = study_dir / ".manifest.json"

    if not manifest_path.is_file():
        print(f"Error: manifest not found: {manifest_path} (run /condense {args.course} first)", file=sys.stderr)
        return 1

    manifest = load_manifest(manifest_path)
    study_fps = compute_study_fingerprints(study_dir)

    orig_fps: dict[str, str] = {}
    for rel, meta in manifest.get("sources", {}).items():
        if meta.get("tier") in {"tier1", "tier2"}:
            abs_p = orig_dir / rel
            if abs_p.is_file():
                orig_fps[rel] = sha256_file(abs_p)

    ts = now_iso()
    prev_ver: dict[str, Any] = manifest.get("verification", {})
    history: list[dict[str, Any]] = prev_ver.get("history", []) if isinstance(prev_ver, dict) else []
    history.append(
        {
            "verified_at": ts,
            "scope": args.scope,
            "verdict": args.verdict,
            "p0": args.p0,
            "p1": args.p1,
            "p2": args.p2,
            "external_checks": args.external_checks,
            "visual_pages": args.visual_pages,
            "notes": args.notes,
        }
    )

    manifest["verification"] = {
        "verdict": args.verdict,
        "verified_at": ts,
        "scope": args.scope,
        "counts": {"P0": args.p0, "P1": args.p1, "P2": args.p2},
        "external_checks": args.external_checks,
        "visual_pages": args.visual_pages,
        "notes": args.notes,
        "study_sha256": study_fps,
        "originals_sha256": orig_fps,
        "history": history[-25:],  # keep last 25 runs in JSON; full log lives in VERIFY_REPORT.md
    }

    atomic_write_json(manifest_path, manifest)
    print(
        f"Recorded verification in {manifest_path}: verdict={args.verdict}, "
        f"P0={args.p0}, P1={args.p1}, P2={args.p2}, "
        f"study_files={len(study_fps)}, originals={len(orig_fps)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
