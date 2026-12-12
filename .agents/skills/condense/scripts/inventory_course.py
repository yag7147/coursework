#!/usr/bin/env python3
"""Read-only coursework inventory and incremental delta scanner.

Scans originals/<sem>/<course>/, classifies sources into tiers (tier1/tier2/tier3/skip),
computes SHA-256 hashes, reconciles against study/<sem>/<course>/.manifest.json and
existing study outputs on disk, and emits a human-readable or JSON delta report.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

SKIP_EXTENSIONS = {
    ".jmp", ".jrn", ".csv", ".xlsx", ".xls", ".mp4",
    ".jpg", ".jpeg", ".png", ".pages", ".zip", ".gif", ".svg",
}
SKIP_BASENAMES = {
    "check_setup.py",
    "requirements.txt",
    "Forum intro.md",
}

TIER3_BASENAMES = {
    "BuchNeuauflage.pdf",
    "Bamberg_Statistik.pdf",
    "Bamberg_Statistik_Arbeitsbuch.pdf",
    "Carputo_Arbeitsbuch_Statistik.pdf",
    "David_Buch.pdf",
    "Fahrmeir_etal_2024_Statistik _ Der Weg zur Datenanalyse.pdf",
}

DUPLICATE_CHAPTER_BASENAMES = {
    "CS1_Chapter1_Information_and_its_Representation.pdf",
    "CS2_Chapter2_Algorithms_and_Complexity.pdf",
}

TIER2_MARKERS = (
    "loesung",
    "lösung",
    "_lös",
    "_solutions.ipynb",
    "klausurvorbereitung",
    "zusammenfassung_statistik.pdf",
)


def sha256_file(path: Path) -> str:
    """Compute hex SHA-256 digest of a file."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def probe_pdf(path: Path) -> tuple[int | None, bool]:
    """Return (page_count, scanned_suspect) for a PDF without modifying anything."""
    pages: int | None = None
    try:
        info = subprocess.run(
            ["pdfinfo", str(path)],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        if info.returncode == 0:
            for line in info.stdout.splitlines():
                if line.startswith("Pages:"):
                    pages = int(line.split(":", 1)[1].strip())
                    break
    except (OSError, ValueError, subprocess.SubprocessError):
        pages = None

    scanned_suspect = False
    if pages and pages > 0:
        try:
            end_p = min(pages, 3)
            txt = subprocess.run(
                ["pdftotext", "-f", "1", "-l", str(end_p), str(path), "-"],
                capture_output=True,
                text=True,
                timeout=15,
                check=False,
            )
            if txt.returncode == 0 and len(txt.stdout.strip()) < 60:
                scanned_suspect = True
        except (OSError, subprocess.SubprocessError):
            pass

    return pages, scanned_suspect


def classify_tier(rel_path: str, abs_path: Path, sibling_names: set[str]) -> tuple[str, int | None, bool]:
    """Classify a source file into tier1, tier2, tier3, or skip."""
    name = abs_path.name
    ext = abs_path.suffix.lower()
    lower_rel = rel_path.lower()

    if ext in SKIP_EXTENSIONS or name in SKIP_BASENAMES:
        return "skip", None, False

    if name in TIER3_BASENAMES:
        return "tier3", None, False

    if name in DUPLICATE_CHAPTER_BASENAMES and "Computer_Science_1_Script.pdf" in sibling_names:
        return "tier3", None, False

    pages: int | None = None
    scanned = False
    if ext == ".pdf":
        pages, scanned = probe_pdf(abs_path)
        if pages is not None and pages >= 250:
            return "tier3", pages, scanned

    if any(marker in lower_rel for marker in TIER2_MARKERS):
        return "tier2", pages, scanned

    return "tier1", pages, scanned


def walk_originals(course_dir: Path) -> list[tuple[str, Path, set[str]]]:
    """Collect (rel_path, abs_path, sibling_names) for all files under course_dir, skipping .git."""
    collected: list[tuple[str, Path, set[str]]] = []
    for root, dirs, files in os.walk(course_dir):
        dirs[:] = sorted(d for d in dirs if d != ".git")
        root_path = Path(root)
        sibling_names = set(files)
        for fname in sorted(files):
            abs_p = root_path / fname
            rel_p = abs_p.relative_to(course_dir).as_posix()
            collected.append((rel_p, abs_p, sibling_names))
    return collected


def load_manifest(manifest_path: Path) -> dict[str, Any]:
    """Load existing .manifest.json or return empty skeleton."""
    if not manifest_path.is_file():
        return {"schema_version": 1, "sources": {}, "chapters": {}}
    with manifest_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    data.setdefault("sources", {})
    data.setdefault("chapters", {})
    return data


def inventory_course(
    root: Path,
    sem: str,
    course: str,
    reclassify: bool = False,
) -> dict[str, Any]:
    """Produce full read-only inventory and delta state for one course."""
    orig_dir = root / "originals" / sem / course
    study_dir = root / "study" / sem / course
    manifest_path = study_dir / ".manifest.json"

    if not orig_dir.is_dir():
        raise FileNotFoundError(f"Originals directory not found: {orig_dir}")

    manifest = load_manifest(manifest_path)
    manifest_sources: dict[str, Any] = manifest.get("sources", {})

    existing_study_files: list[str] = []
    if study_dir.is_dir():
        for r, dirs, files in os.walk(study_dir):
            dirs[:] = sorted(d for d in dirs if d != ".venv")
            for fn in sorted(files):
                if fn.endswith(".md"):
                    existing_study_files.append(
                        (Path(r) / fn).relative_to(study_dir).as_posix()
                    )

    items: list[dict[str, Any]] = []
    seen_rel: set[str] = set()
    counts: dict[str, int] = {
        "NEW": 0,
        "MODIFIED": 0,
        "MISSING_OUTPUT": 0,
        "UNCHANGED": 0,
        "NEW_TIER3": 0,
        "NEW_SKIP": 0,
        "MODIFIED_NON_PRIMARY": 0,
        "REMOVED_SOURCE": 0,
    }

    for rel_p, abs_p, siblings in walk_originals(orig_dir):
        seen_rel.add(rel_p)
        size = abs_p.stat().st_size
        digest = sha256_file(abs_p)
        prev = manifest_sources.get(rel_p)

        pages: int | None = None
        scanned = False
        if prev and not reclassify and prev.get("tier") in {"tier1", "tier2", "tier3", "skip"}:
            tier = prev["tier"]
        else:
            tier, pages, scanned = classify_tier(rel_p, abs_p, siblings)

        prev_status = prev.get("status") if prev else None
        targets = prev.get("targets", []) if prev else []

        if prev is None or prev_status == "pending":
            if tier in ("tier1", "tier2"):
                status = "NEW"
            elif tier == "tier3":
                status = "NEW_TIER3"
            else:
                status = "NEW_SKIP"
        elif prev.get("sha256") != digest:
            status = "MODIFIED" if tier in ("tier1", "tier2") else "MODIFIED_NON_PRIMARY"
        else:
            missing_targets = [
                t for t in targets if not (study_dir / t).is_file()
            ]
            if targets and missing_targets:
                status = "MISSING_OUTPUT"
            else:
                status = "UNCHANGED"

        # Probe PDF metadata for actionable tier1/tier2 items if not yet probed
        if status in {"NEW", "MODIFIED", "MISSING_OUTPUT"} and abs_p.suffix.lower() == ".pdf" and pages is None:
            pages, scanned = probe_pdf(abs_p)

        counts[status] += 1
        items.append(
            {
                "source": rel_p,
                "tier": tier,
                "status": status,
                "size": size,
                "sha256": digest,
                "pages": pages,
                "scanned_suspect": scanned,
                "targets": targets,
            }
        )

    removed = sorted(set(manifest_sources.keys()) - seen_rel)
    counts["REMOVED_SOURCE"] = len(removed)

    actionable = [
        it for it in items if it["status"] in {"NEW", "MODIFIED", "MISSING_OUTPUT"}
    ]
    up_to_date = (
        len(actionable) == 0
        and counts["NEW_TIER3"] == 0
        and counts["NEW_SKIP"] == 0
        and counts["MODIFIED_NON_PRIMARY"] == 0
        and counts["REMOVED_SOURCE"] == 0
    )

    return {
        "course": course,
        "sem": sem,
        "originals_dir": str(orig_dir),
        "study_dir": str(study_dir),
        "manifest_exists": manifest_path.is_file(),
        "existing_study_markdown": existing_study_files,
        "counts": counts,
        "actionable": actionable,
        "non_primary_pending": [
            it for it in items if it["status"] in {"NEW_TIER3", "NEW_SKIP", "MODIFIED_NON_PRIMARY"}
        ],
        "removed_sources": removed,
        "up_to_date": up_to_date,
    }


def print_human_report(res: dict[str, Any]) -> None:
    """Print a clean, concise delta summary for human and agent consumption."""
    course = res["course"]
    c = res["counts"]
    print(f"=== {course} ({res['sem']}) ===")
    print(
        f"  Manifest: {'present' if res['manifest_exists'] else 'none'} | "
        f"Existing study/*.md: {len(res['existing_study_markdown'])}"
    )
    print(
        f"  Actionable -> NEW={c['NEW']}, MODIFIED={c['MODIFIED']}, MISSING_OUTPUT={c['MISSING_OUTPUT']} | "
        f"Other -> UNCHANGED={c['UNCHANGED']}, NEW_TIER3={c['NEW_TIER3']}, NEW_SKIP={c['NEW_SKIP']}, "
        f"REMOVED={c['REMOVED_SOURCE']}"
    )
    if res["existing_study_markdown"]:
        print(f"  Study files: {', '.join(res['existing_study_markdown'])}")
    if res["actionable"]:
        print("  Actionable sources:")
        for it in res["actionable"]:
            pg = f"{it['pages']}p" if it["pages"] is not None else "-"
            scan = " [SCANNED?]" if it["scanned_suspect"] else ""
            print(f"    [{it['status']:14} | {it['tier']:5} | {pg:>5}{scan}] {it['source']}")
    if res["removed_sources"]:
        print(f"  Removed from originals: {', '.join(res['removed_sources'])}")
    print(f"  UP_TO_DATE: {'true' if res['up_to_date'] else 'false'}")


def main() -> int:
    default_root = Path(__file__).resolve().parents[4]
    parser = argparse.ArgumentParser(description="Inventory coursework originals vs study manifest.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--course", help="Course folder name (e.g., STA_DS)")
    group.add_argument("--all", action="store_true", help="Scan all courses under originals/<sem>/")
    parser.add_argument("--sem", default="sem1", help="Semester folder (default: sem1)")
    parser.add_argument("--root", default=str(default_root), help="Coursework root path")
    parser.add_argument("--reclassify", action="store_true", help="Re-run tier heuristics ignoring stored tiers")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if args.all:
        sem_dir = root / "originals" / args.sem
        if not sem_dir.is_dir():
            print(f"Error: semester directory not found: {sem_dir}", file=sys.stderr)
            return 1
        courses = sorted(d.name for d in sem_dir.iterdir() if d.is_dir())
    else:
        courses = [args.course]

    results = []
    for c_name in courses:
        try:
            results.append(
                inventory_course(
                    root=root,
                    sem=args.sem,
                    course=c_name,
                    reclassify=args.reclassify,
                )
            )
        except FileNotFoundError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1

    if args.json:
        print(json.dumps(results[0] if len(results) == 1 and not args.all else results, indent=2))
    else:
        for res in results:
            print_human_report(res)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
