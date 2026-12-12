#!/usr/bin/env python3
"""Extract page-numbered text from a PDF and flag pages needing visual inspection.

Flags pages with embedded images, low/scanned text density, math symbols or
pdftotext LaTeX-corruption artifacts, or dense floating diagram labels.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

MATH_SYMBOL_RE = re.compile(r"[√∫∑∏∈∉⊂⊆∪∩∀∃⇒⇔≤≥≠≈±∞∂∇α-ωΑ-Ω]")
BROKEN_SQRT_LINE_RE = re.compile(r"^\s*[pq]\s*$", re.MULTILINE)


def get_total_pages(pdf_path: Path) -> int:
    """Return total PDF page count via pdfinfo."""
    res = subprocess.run(
        ["pdfinfo", str(pdf_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    for line in res.stdout.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":", 1)[1].strip())
    raise RuntimeError(f"Could not determine page count for {pdf_path}")


def get_images_per_page(pdf_path: Path, start: int, end: int) -> Counter[int]:
    """Run pdfimages -list once for the range and return {page_num: image_count}."""
    counts: Counter[int] = Counter()
    res = subprocess.run(
        ["pdfimages", "-list", "-f", str(start), "-l", str(end), str(pdf_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    if res.returncode != 0:
        return counts

    past_sep = False
    for line in res.stdout.splitlines():
        if not past_sep:
            if line.startswith("---"):
                past_sep = True
            continue
        parts = line.split()
        if parts and parts[0].isdigit():
            counts[int(parts[0])] += 1
    return counts


def extract_pages(pdf_path: Path, start: int, end: int, layout: bool) -> list[str]:
    """Run pdftotext once across start..end and split cleanly on form-feed."""
    cmd = ["pdftotext"]
    if layout:
        cmd.append("-layout")
    cmd.extend(["-f", str(start), "-l", str(end), str(pdf_path), "-"])
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)

    expected = end - start + 1
    chunks = res.stdout.split("\x0c")
    # pdftotext appends a trailing form feed after the final extracted page
    if len(chunks) > expected and chunks[-1].strip() == "":
        chunks = chunks[:-1]
    while len(chunks) < expected:
        chunks.append("")
    return chunks[:expected]


def flag_page(text: str, image_count: int) -> list[str]:
    """Return visual-review reason flags for a single page."""
    flags: list[str] = []
    stripped = text.strip()
    if image_count > 0:
        flags.append(f"images={image_count}")
    if len(stripped) < 60:
        flags.append("low_text_or_scan")
    if MATH_SYMBOL_RE.search(text) or BROKEN_SQRT_LINE_RE.search(text):
        flags.append("math")
    non_empty = [ln.strip() for ln in stripped.splitlines() if ln.strip()]
    if len(non_empty) >= 8:
        avg_len = sum(len(ln) for ln in non_empty) / len(non_empty)
        if avg_len < 18:
            flags.append("diagram_labels_suspect")
    return flags


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract page-numbered PDF text with visual review flags.")
    parser.add_argument("pdf_path", help="Path to PDF file")
    parser.add_argument("--start", type=int, default=1, help="First page (1-indexed)")
    parser.add_argument("--end", type=int, default=None, help="Last page (inclusive)")
    parser.add_argument("--layout", action="store_true", help="Pass -layout to pdftotext")
    args = parser.parse_args()

    pdf_path = Path(args.pdf_path).resolve()
    if not pdf_path.is_file():
        print(f"Error: file not found: {pdf_path}", file=sys.stderr)
        return 1

    total = get_total_pages(pdf_path)
    start = max(1, args.start)
    end = min(total, args.end if args.end is not None else total)
    if start > end:
        print(f"Error: invalid range {start}..{end} (total={total})", file=sys.stderr)
        return 1

    img_counts = get_images_per_page(pdf_path, start, end)
    page_texts = extract_pages(pdf_path, start, end, args.layout)

    flagged: list[tuple[int, list[str]]] = []
    rendered_blocks: list[str] = []

    for idx, text in enumerate(page_texts):
        pnum = start + idx
        flags = flag_page(text, img_counts.get(pnum, 0))
        if flags:
            flagged.append((pnum, flags))
        flag_str = f" [{', '.join(flags)}]" if flags else ""
        rendered_blocks.append(f"=== PAGE {pnum}{flag_str} ===\n{text.strip()}\n")

    print(f"FILE: {pdf_path}")
    print(f"TOTAL_PAGES: {total}")
    print(f"EXTRACTED_RANGE: {start}-{end}")
    if flagged:
        summary = ", ".join(f"p.{p} ({'+'.join(fl)})" for p, fl in flagged)
        print(f"VISUAL_REVIEW_PAGES: {summary}")
    else:
        print("VISUAL_REVIEW_PAGES: none")
    print("-" * 72)
    print("\n".join(rendered_blocks))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
