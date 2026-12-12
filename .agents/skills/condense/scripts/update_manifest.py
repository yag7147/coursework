#!/usr/bin/env python3
"""Atomically update study/<sem>/<course>/.manifest.json.

Computes SHA-256 and file size directly from originals/<sem>/<course>/ so hashes
are always authoritative. Supports syncing skip/tier3 files and pruning removed entries.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from inventory_course import classify_tier, load_manifest, sha256_file, walk_originals  # noqa: E402


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def atomic_write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".manifest.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write("\n")
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def main() -> int:
    default_root = Path(__file__).resolve().parents[4]
    parser = argparse.ArgumentParser(description="Atomically update course .manifest.json.")
    parser.add_argument("--course", required=True, help="Course name (e.g., STA_DS)")
    parser.add_argument("--sem", default="sem1", help="Semester folder (default: sem1)")
    parser.add_argument("--root", default=str(default_root), help="Coursework root path")
    parser.add_argument("--entry", action="append", default=[], help="JSON object for one source entry")
    parser.add_argument("--entries-file", help="Path to JSON file containing list of source entries")
    parser.add_argument("--chapter", action="append", default=[], help="JSON object for one chapter entry")
    parser.add_argument("--chapters-file", help="Path to JSON file containing list of chapter entries")
    parser.add_argument(
        "--sync-skips",
        action="store_true",
        help="Record untracked skip/tier3 files from originals as indexed/lookup_only",
    )
    parser.add_argument(
        "--prune-removed",
        action="store_true",
        help="Remove manifest source entries no longer present on disk",
    )
    args = parser.parse_args()

    root = Path(args.root).resolve()
    orig_dir = root / "originals" / args.sem / args.course
    study_dir = root / "study" / args.sem / args.course
    manifest_path = study_dir / ".manifest.json"

    if not orig_dir.is_dir():
        print(f"Error: originals directory not found: {orig_dir}", file=sys.stderr)
        return 1

    manifest = load_manifest(manifest_path)
    manifest["course"] = args.course
    manifest["sem"] = args.sem
    manifest["updated_at"] = now_iso()
    sources: dict[str, Any] = manifest.setdefault("sources", {})
    chapters: dict[str, Any] = manifest.setdefault("chapters", {})

    raw_entries: list[dict[str, Any]] = [json.loads(e) for e in args.entry]
    if args.entries_file:
        with Path(args.entries_file).open("r", encoding="utf-8") as f:
            loaded = json.load(f)
            if not isinstance(loaded, list):
                raise ValueError("--entries-file must contain a JSON list")
            raw_entries.extend(loaded)

    for item in raw_entries:
        rel = item["source"]
        abs_p = orig_dir / rel
        if not abs_p.is_file():
            raise FileNotFoundError(f"Source file missing in originals: {abs_p}")
        sources[rel] = {
            "tier": item.get("tier", "tier1"),
            "status": item.get("status", "condensed"),
            "sha256": sha256_file(abs_p),
            "size": abs_p.stat().st_size,
            "targets": item.get("targets", []),
            "method": item.get("method", ""),
            "notes": item.get("notes", ""),
            "updated_at": now_iso(),
        }

    raw_chapters: list[dict[str, Any]] = [json.loads(c) for c in args.chapter]
    if args.chapters_file:
        with Path(args.chapters_file).open("r", encoding="utf-8") as f:
            loaded = json.load(f)
            if not isinstance(loaded, list):
                raise ValueError("--chapters-file must contain a JSON list")
            raw_chapters.extend(loaded)

    for ch in raw_chapters:
        ch_file = ch["file"]
        chapters[ch_file] = {
            "title": ch.get("title", ""),
            "status": ch.get("status", "up_to_date"),
            "sources": ch.get("sources", []),
            "updated_at": now_iso(),
        }

    if args.sync_skips or args.prune_removed:
        disk_files = walk_originals(orig_dir)
        disk_rels = {rel for rel, _, _ in disk_files}

        if args.sync_skips:
            for rel, abs_p, siblings in disk_files:
                digest = sha256_file(abs_p)
                prev = sources.get(rel)
                tier, _, _ = classify_tier(rel, abs_p, siblings)
                if tier in {"skip", "tier3"} and (prev is None or prev.get("sha256") != digest):
                    sources[rel] = {
                        "tier": tier,
                        "status": "indexed" if tier == "skip" else "lookup_only",
                        "sha256": digest,
                        "size": abs_p.stat().st_size,
                        "targets": prev.get("targets", []) if prev else [],
                        "method": "inventory_auto_sync",
                        "notes": "",
                        "updated_at": now_iso(),
                    }

        if args.prune_removed:
            for stale in sorted(set(sources.keys()) - disk_rels):
                del sources[stale]

    atomic_write_json(manifest_path, manifest)
    print(f"Updated {manifest_path} (sources={len(sources)}, chapters={len(chapters)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
