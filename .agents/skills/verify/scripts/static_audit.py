#!/usr/bin/env python3
"""Layer 1 Deterministic Static Auditor for Coursework Study Material.

Performs 100% objective, reproducible checks across one course or an entire semester:
  1. Manifest & originals/ SHA-256 sync (uncondensed, modified, missing, orphaned files)
  2. Verification staleness check against .manifest.json["verification"]
  3. Required course companion files (overview.md, glossary.md, CONDENSE_LOG.md, capstone)
  4. Relative Markdown/Obsidian link resolution & PDF #page=N bounds verification
  5. Chapter YAML frontmatter & 7-section template conformance
  6. KaTeX math balance, pdftotext corruption artifacts, and Mermaid syntax linting
  7. Python fenced code block AST syntax validation
  8. Cross-course rollup integrity (overview <-> chapters, Section 7 terms <-> glossary.md)
  9. Anti-homework-solution guard inside Section 5 (Exercise Roadmap)

Strictly read-only. Never modifies originals/ or study/.
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path
from typing import Any

# Reuse authoritative inventory & hashing helpers from /condense
SKILLS_DIR = Path(__file__).resolve().parents[2]
CONDENSE_SCRIPTS = SKILLS_DIR / "condense" / "scripts"
sys.path.insert(0, str(CONDENSE_SCRIPTS))

from inventory_course import inventory_course, load_manifest, sha256_file  # noqa: E402

CAPSTONE_BY_COURSE: dict[str, str] = {
    "STA_DS": "jmp_clickpaths.md",
    "PROPRA_DS": "exam_cookbook.md",
    "INF1_DS": "cheatsheet_A4.md",
    "MA1_DS": "formulas_and_methods.md",
    "BWLVWL_DS": "formulas_and_diagrams.md",
}

STANDARD_NON_CHAPTER_FILES = {
    "overview.md",
    "glossary.md",
    "CONDENSE_LOG.md",
    "VERIFY_REPORT.md",
    "jmp_clickpaths.md",
    "exam_cookbook.md",
    "cheatsheet_A4.md",
    "formulas_and_methods.md",
    "formulas_and_diagrams.md",
    "rubric_and_defense.md",
}

REQUIRED_FRONTMATTER_KEYS = (
    "course",
    "semester",
    "chapter",
    "title",
    "german_title",
    "exam_relevance",
    "status",
    "last_condensed",
    "tags",
)

SUPPORTED_MERMAID_HEADERS = (
    "flowchart",
    "graph",
    "sequencediagram",
    "statediagram",
    "statediagram-v2",
    "classdiagram",
    "erdiagram",
    "xychart-beta",
)

PDF_PAGE_CACHE: dict[Path, int | None] = {}


def get_pdf_pages(pdf_path: Path) -> int | None:
    resolved = pdf_path.resolve()
    if resolved in PDF_PAGE_CACHE:
        return PDF_PAGE_CACHE[resolved]
    pages: int | None = None
    try:
        res = subprocess.run(
            ["pdfinfo", str(resolved)],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        if res.returncode == 0:
            for line in res.stdout.splitlines():
                if line.startswith("Pages:"):
                    pages = int(line.split(":", 1)[1].strip())
                    break
    except (OSError, ValueError, subprocess.SubprocessError):
        pages = None
    PDF_PAGE_CACHE[resolved] = pages
    return pages


def add_finding(
    findings: list[dict[str, Any]],
    severity: str,
    category: str,
    file_rel: str,
    line: int | None,
    message: str,
    remediation: str = "",
) -> None:
    findings.append(
        {
            "severity": severity,
            "category": category,
            "file": file_rel,
            "line": line,
            "message": message,
            "remediation": remediation,
        }
    )


def iter_fenced_blocks(text: str) -> list[dict[str, Any]]:
    """Extract fenced code blocks with line numbers and language tags."""
    blocks: list[dict[str, Any]] = []
    lines = text.splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0
    lang = ""
    start_line = 0
    buf: list[str] = []

    for idx, line in enumerate(lines, start=1):
        stripped = line.lstrip(" >")
        if not in_fence:
            m = re.match(r"^(`{3,}|~{3,})\s*([^\s`~]*)", stripped)
            if m:
                in_fence = True
                fence_char = m.group(1)[0]
                fence_len = len(m.group(1))
                lang = m.group(2).strip().lower()
                start_line = idx
                buf = []
        else:
            close_pat = rf"^{re.escape(fence_char)}{{{fence_len},}}\s*$"
            if re.match(close_pat, stripped):
                blocks.append(
                    {
                        "lang": lang,
                        "start_line": start_line,
                        "end_line": idx,
                        "content": "\n".join(buf),
                    }
                )
                in_fence = False
            else:
                buf.append(line)

    if in_fence:
        blocks.append(
            {
                "lang": lang,
                "start_line": start_line,
                "end_line": len(lines),
                "content": "\n".join(buf),
                "unclosed": True,
            }
        )
    return blocks


def strip_code_for_line_scan(text: str) -> list[tuple[int, str]]:
    """Return (1-indexed line_no, text_outside_fenced_and_inline_code)."""
    out: list[tuple[int, str]] = []
    lines = text.splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0
    for idx, line in enumerate(lines, start=1):
        stripped = line.lstrip(" >")
        if not in_fence:
            m = re.match(r"^(`{3,}|~{3,})", stripped)
            if m:
                in_fence = True
                fence_char = m.group(1)[0]
                fence_len = len(m.group(1))
                continue
        else:
            if re.match(rf"^{re.escape(fence_char)}{{{fence_len},}}\s*$", stripped):
                in_fence = False
            continue
        # Remove inline code spans (`...`)
        cleaned = re.sub(r"`+[^`]*`+", "", line)
        out.append((idx, cleaned))
    return out


def extract_markdown_links(line: str) -> list[tuple[str, str]]:
    """Extract (label, target) Markdown links, handling balanced parentheses inside targets."""
    links: list[tuple[str, str]] = []
    i = 0
    n = len(line)
    while i < n:
        if line[i] == "[" and (i == 0 or line[i - 1] != "\\"):
            # Skip wikilinks [[...]]
            if i + 1 < n and line[i + 1] == "[":
                i += 2
                continue
            close_br = line.find("]", i + 1)
            if close_br == -1:
                i += 1
                continue
            if close_br + 1 < n and line[close_br + 1] == "(":
                label = line[i + 1 : close_br]
                j = close_br + 2
                if j < n and line[j] == "<":
                    end_ang = line.find(">", j + 1)
                    if end_ang != -1 and end_ang + 1 < n and line[end_ang + 1] == ")":
                        links.append((label, line[j + 1 : end_ang].strip()))
                        i = end_ang + 2
                        continue
                depth = 1
                k = j
                while k < n and depth > 0:
                    ch = line[k]
                    if ch == "\\" and k + 1 < n:
                        k += 2
                        continue
                    if ch == "(":
                        depth += 1
                    elif ch == ")":
                        depth -= 1
                    k += 1
                if depth == 0:
                    raw_target = line[j : k - 1].strip()
                    # Strip optional title: target "title"
                    if ' "' in raw_target:
                        raw_target = raw_target.split(' "', 1)[0].strip()
                    links.append((label, raw_target))
                    i = k
                    continue
        i += 1
    return links


def extract_wikilinks(line: str) -> list[str]:
    return [m.group(1).strip() for m in re.finditer(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", line)]


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, int]:
    """Return (shallow key->value map, end_line) if YAML frontmatter exists at top."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 0
    fm: dict[str, str] = {}
    for idx in range(1, min(len(lines), 80)):
        ln = lines[idx]
        if ln.strip() == "---":
            return fm, idx + 1
        if ":" in ln and not ln.startswith(" ") and not ln.startswith("-"):
            k, v = ln.split(":", 1)
            fm[k.strip()] = v.strip()
    return None, 0


def check_links(
    md_path: Path,
    rel_name: str,
    root: Path,
    study_dir: Path,
    non_code_lines: list[tuple[int, str]],
    findings: list[dict[str, Any]],
) -> None:
    for line_no, text in non_code_lines:
        for label, target in extract_markdown_links(text):
            if not target or target.startswith(("#", "http://", "https://", "mailto:", "conversation://")):
                continue
            if target.startswith("file://") or target.startswith("/"):
                add_finding(
                    findings,
                    "P1",
                    "CITATION_MISMATCH",
                    rel_name,
                    line_no,
                    f"Non-portable absolute/file link '{target}' (Obsidian requires relative vault paths).",
                    "Replace with a relative Markdown path inside /home/yannick/Coursework.",
                )
                continue

            path_part, _, frag = target.partition("#")
            decoded_rel = urllib.parse.unquote(path_part)
            resolved = (md_path.parent / decoded_rel).resolve()

            if not resolved.exists():
                add_finding(
                    findings,
                    "P1",
                    "CITATION_MISMATCH",
                    rel_name,
                    line_no,
                    f"Broken relative link '[{label}]({target})' -> target not found: {decoded_rel}",
                    "Fix the relative path or filename spelling.",
                )
                continue

            # Ensure target stays inside workspace root
            try:
                resolved.relative_to(root)
            except ValueError:
                add_finding(
                    findings,
                    "P1",
                    "CITATION_MISMATCH",
                    rel_name,
                    line_no,
                    f"Link escapes Coursework vault root: '{target}'",
                    "Link only to files inside /home/yannick/Coursework.",
                )
                continue

            # Validate PDF #page=N bounds
            if resolved.suffix.lower() == ".pdf" and frag:
                m = re.match(r"^page=(\d+)(?:-(\d+))?$", frag.strip(), re.IGNORECASE)
                if m:
                    p_start = int(m.group(1))
                    p_end = int(m.group(2)) if m.group(2) else p_start
                    total = get_pdf_pages(resolved)
                    if p_start < 1 or (total is not None and (p_start > total or p_end > total)) or p_end < p_start:
                        add_finding(
                            findings,
                            "P1",
                            "CITATION_MISMATCH",
                            rel_name,
                            line_no,
                            f"Out-of-bounds PDF page anchor '#{frag}' on '{resolved.name}' (total pages: {total}).",
                            "Verify the actual page number in the source PDF and update the #page= anchor.",
                        )

        for wl in extract_wikilinks(text):
            target_part = wl.split("#", 1)[0].strip()
            if not target_part:
                continue
            candidates = [
                study_dir / target_part,
                study_dir / f"{target_part}.md",
                root / target_part,
                root / f"{target_part}.md",
            ]
            if not any(c.exists() for c in candidates):
                # Fallback: search by stem inside study_dir
                found = any(p.stem == target_part or p.name == target_part for p in study_dir.glob("*.md"))
                if not found:
                    add_finding(
                        findings,
                        "P1",
                        "CITATION_MISMATCH",
                        rel_name,
                        line_no,
                        f"Unresolved Obsidian wikilink '[[{wl}]]'.",
                        "Replace with a valid relative Markdown link or existing file name.",
                    )


def check_math_and_artifacts(
    rel_name: str,
    text: str,
    non_code_lines: list[tuple[int, str]],
    findings: list[dict[str, Any]],
) -> None:
    # Check raw control characters / replacement characters
    for idx, line in enumerate(text.splitlines(), start=1):
        if "\ufffd" in line or "\x0c" in line:
            add_finding(
                findings,
                "P1",
                "TEMPLATE_OR_RENDER_BUG",
                rel_name,
                idx,
                "Contains raw PDF extraction control or replacement character (U+FFFD / form-feed).",
                "Re-extract or visually inspect the source page and clean the text.",
            )

    # Track $$ blocks and inline $ parity across non-code lines
    in_display_math = False
    display_start_line = 0
    para_dollar_count = 0
    para_start_line = 0

    def flush_paragraph() -> None:
        nonlocal para_dollar_count, para_start_line
        if para_dollar_count % 2 != 0:
            add_finding(
                findings,
                "P1",
                "TEMPLATE_OR_RENDER_BUG",
                rel_name,
                para_start_line,
                f"Unbalanced inline '$' delimiters ({para_dollar_count} unescaped '$' in paragraph starting at line {para_start_line}).",
                "Check for unclosed inline math or unescaped literal currency '$' (use '\\$' in prose).",
            )
        para_dollar_count = 0
        para_start_line = 0

    for line_no, line in non_code_lines:
        stripped = line.strip()
        if not stripped:
            if not in_display_math:
                flush_paragraph()
            continue

        # Remove escaped \$ before scanning
        clean = re.sub(r"\\\$", "", line)

        # Handle $$ display delimiters
        dd_matches = list(re.finditer(r"\$\$", clean))
        if dd_matches:
            if not in_display_math:
                flush_paragraph()
            for _ in dd_matches:
                in_display_math = not in_display_math
                if in_display_math:
                    display_start_line = line_no
            # Remove $$ pairs to inspect any residual single $ on same line
            remainder = re.sub(r"\$\$", "", clean)
            if not in_display_math and remainder.count("$") > 0:
                if para_start_line == 0:
                    para_start_line = line_no
                para_dollar_count += remainder.count("$")
            continue

        if in_display_math:
            continue

        single_dollars = clean.count("$")
        if single_dollars > 0:
            if para_start_line == 0:
                para_start_line = line_no
            para_dollar_count += single_dollars

        # Detect obvious pdftotext LaTeX corruption inside math spans
        for m in re.finditer(r"\$([^$]+)\$", clean):
            expr = m.group(1)
            if re.search(r"\\frac\s+[^{]", expr):
                add_finding(
                    findings,
                    "P1",
                    "TEMPLATE_OR_RENDER_BUG",
                    rel_name,
                    line_no,
                    f"Malformed \\frac syntax in math span: '${expr}$'",
                    "Use braced arguments: \\frac{num}{den}.",
                )

    if not in_display_math:
        flush_paragraph()
    else:
        add_finding(
            findings,
            "P1",
            "TEMPLATE_OR_RENDER_BUG",
            rel_name,
            display_start_line,
            f"Unclosed display math block '$$' opened at line {display_start_line}.",
            "Add closing '$$' delimiter.",
        )


def check_fenced_blocks(
    rel_name: str,
    text: str,
    blocks: list[dict[str, Any]],
    findings: list[dict[str, Any]],
) -> None:
    lines = text.splitlines()
    for blk in blocks:
        if blk.get("unclosed"):
            add_finding(
                findings,
                "P1",
                "TEMPLATE_OR_RENDER_BUG",
                rel_name,
                blk["start_line"],
                "Unclosed fenced code block.",
                "Add matching closing fence.",
            )
            continue

        lang = blk["lang"]
        content = blk["content"]
        start_line = blk["start_line"]

        if lang == "mermaid":
            non_empty = [ln.strip() for ln in content.splitlines() if ln.strip() and not ln.strip().startswith("%%")]
            if not non_empty:
                add_finding(
                    findings,
                    "P1",
                    "TEMPLATE_OR_RENDER_BUG",
                    rel_name,
                    start_line,
                    "Empty Mermaid diagram block.",
                    "Populate or remove empty Mermaid fence.",
                )
                continue
            first_word = non_empty[0].split()[0].lower()
            if first_word not in SUPPORTED_MERMAID_HEADERS:
                add_finding(
                    findings,
                    "P1",
                    "TEMPLATE_OR_RENDER_BUG",
                    rel_name,
                    start_line,
                    f"Unsupported Mermaid diagram type '{non_empty[0]}'.",
                    f"Use one of: {', '.join(SUPPORTED_MERMAID_HEADERS)}.",
                )
            for offset, mln in enumerate(content.splitlines(), start=1):
                if re.search(r"<(br|b|i|span|div|strong|em)\b", mln, re.IGNORECASE):
                    add_finding(
                        findings,
                        "P1",
                        "TEMPLATE_OR_RENDER_BUG",
                        rel_name,
                        start_line + offset,
                        "HTML tag inside Mermaid diagram label (breaks Obsidian/renderer guidelines).",
                        "Remove HTML tags from Mermaid labels.",
                    )
                # Flag unquoted node label with parentheses inside [...]
                for m in re.finditer(r"\[([^\"\]]*\([^\"\]]*\))\]", mln):
                    add_finding(
                        findings,
                        "P1",
                        "TEMPLATE_OR_RENDER_BUG",
                        rel_name,
                        start_line + offset,
                        f"Unquoted parentheses in Mermaid node label '[{m.group(1)}]' (causes Mermaid parse errors).",
                        f'Quote the label: ["{m.group(1)}"].',
                    )

        elif lang in {"python", "py"}:
            # Skip intentional error/trap snippets or ellipsis-stubbed pseudocode
            lower_c = content.lower()
            prev_context = "\n".join(lines[max(0, start_line - 6) : start_line - 1]).lower()
            if any(
                marker in lower_c or marker in prev_context
                for marker in ("# error", "# bad", "# trap", "# invalid", "# wrong", "syntaxerror", "[!warning]", "...")
            ):
                continue
            # Strip leading blockquote '>' if nested in callout
            cleaned_code = "\n".join(re.sub(r"^\s*>\s?", "", ln) for ln in content.splitlines())
            # Strip interactive prompt >>> if present
            if any(ln.lstrip().startswith(">>>") for ln in cleaned_code.splitlines()):
                continue
            try:
                ast.parse(cleaned_code)
            except SyntaxError as exc:
                add_finding(
                    findings,
                    "P0",
                    "FACTUAL_ERROR",
                    rel_name,
                    start_line + (exc.lineno or 1),
                    f"Python syntax error in code block: {exc.msg}",
                    "Fix the Python snippet or verify against the original notebook/slides.",
                )


def check_chapter_template(
    rel_name: str,
    text: str,
    blocks: list[dict[str, Any]],
    findings: list[dict[str, Any]],
) -> list[str]:
    """Validate chapter YAML frontmatter, 7 sections, Section 5 anti-solution rule, and return Section 7 terms."""
    fm, _ = parse_frontmatter(text)
    if fm is None:
        add_finding(
            findings,
            "P1",
            "TEMPLATE_OR_RENDER_BUG",
            rel_name,
            1,
            "Missing YAML frontmatter block.",
            "Add standard YAML frontmatter per chapter-template.md.",
        )
    else:
        missing_keys = [k for k in REQUIRED_FRONTMATTER_KEYS if k not in fm]
        if missing_keys:
            add_finding(
                findings,
                "P1",
                "TEMPLATE_OR_RENDER_BUG",
                rel_name,
                1,
                f"YAML frontmatter missing required keys: {', '.join(missing_keys)}.",
                "Add missing frontmatter properties.",
            )

    if "**Sources:**" not in text:
        add_finding(
            findings,
            "P1",
            "TEMPLATE_OR_RENDER_BUG",
            rel_name,
            None,
            "Missing '> **Sources:**' provenance header.",
            "Add linked source citations in the chapter header.",
        )

    for sec_num in range(1, 8):
        if not re.search(rf"^##\s+{sec_num}\.", text, re.MULTILINE):
            add_finding(
                findings,
                "P1",
                "TEMPLATE_OR_RENDER_BUG",
                rel_name,
                None,
                f"Missing mandatory Section {sec_num} heading ('## {sec_num}. ...').",
                "Follow the 7-section chapter template strictly.",
            )

    if "> [!IMPORTANT]" not in text:
        add_finding(
            findings,
            "P2",
            "TEMPLATE_OR_RENDER_BUG",
            rel_name,
            None,
            "Missing '> [!IMPORTANT]' callout in Section 2.",
            "Highlight non-negotiable exam targets using a > [!IMPORTANT] callout.",
        )

    if "> [!WARNING]" not in text:
        add_finding(
            findings,
            "P2",
            "TEMPLATE_OR_RENDER_BUG",
            rel_name,
            None,
            "Missing '> [!WARNING]' callout in Section 4 (Common Exam Traps).",
            "Format exam traps using a > [!WARNING] callout.",
        )

    if not re.search(r"^>\s*\[!question\]-", text, re.MULTILINE):
        add_finding(
            findings,
            "P1",
            "TEMPLATE_OR_RENDER_BUG",
            rel_name,
            None,
            "Missing Obsidian foldable '> [!question]-' active-recall callouts in Section 6.",
            "Use foldable '> [!question]-' callouts for self-check questions.",
        )

    # Anti-homework-solution guard inside Section 5
    sec5_match = re.search(r"^##\s+5\..*?(?=^##\s+6\.|\Z)", text, re.MULTILINE | re.DOTALL)
    if sec5_match:
        sec5_start_line = text[: sec5_match.start()].count("\n") + 1
        sec5_end_line = text[: sec5_match.end()].count("\n") + 1
        for blk in blocks:
            if sec5_start_line <= blk["start_line"] <= sec5_end_line:
                line_count = len(blk["content"].splitlines())
                if line_count > 12:
                    add_finding(
                        findings,
                        "P1",
                        "POLICY_VIOLATION",
                        rel_name,
                        blk["start_line"],
                        f"Large code block ({line_count} lines) inside Section 5 Exercise Roadmap — possible solved homework violation.",
                        "Keep Section 5 strictly as a prioritized task-mapping roadmap without solving exercises.",
                    )

    # Extract Section 7 bold German terms for glossary rollup verification
    terms: list[str] = []
    sec7_match = re.search(r"^##\s+7\..*?\Z", text, re.MULTILINE | re.DOTALL)
    if sec7_match:
        for ln in sec7_match.group(0).splitlines():
            if ln.strip().startswith("|"):
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                if cells:
                    first_cell = cells[0]
                    if first_cell.lower().startswith("german") or set(first_cell) <= {"-", ":"}:
                        continue
                    m = re.search(r"\*\*([^*]+)\*\*", first_cell)
                    term = (m.group(1) if m else first_cell).strip()
                    if term and not term.startswith("<"):
                        terms.append(term)
    else:
        add_finding(
            findings,
            "P1",
            "TEMPLATE_OR_RENDER_BUG",
            rel_name,
            None,
            "Missing Section 7 Mini-Glossary table.",
            "Add Section 7 Fachbegriffe table.",
        )

    return terms


def normalize_term(term: str) -> str:
    cleaned = re.sub(r"[*_`]", "", term).strip().lower()
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned


def compute_study_fingerprints(study_dir: Path) -> dict[str, str]:
    fps: dict[str, str] = {}
    if not study_dir.is_dir():
        return fps
    for r, dirs, files in os.walk(study_dir):
        dirs[:] = sorted(d for d in dirs if d != ".venv")
        for fn in sorted(files):
            if fn.endswith(".md") and fn != "VERIFY_REPORT.md":
                abs_p = Path(r) / fn
                rel_p = abs_p.relative_to(study_dir).as_posix()
                fps[rel_p] = sha256_file(abs_p)
    return fps


def audit_course(
    root: Path,
    sem: str,
    course: str,
    chapter_filter: str | None = None,
    strict_empty: bool = False,
) -> dict[str, Any]:
    inv = inventory_course(root=root, sem=sem, course=course)
    study_dir = root / "study" / sem / course
    manifest_path = study_dir / ".manifest.json"
    manifest = load_manifest(manifest_path)

    findings: list[dict[str, Any]] = []
    study_md_files = [f for f in inv["existing_study_markdown"] if f != "VERIFY_REPORT.md"]
    chapter_files = sorted(f for f in study_md_files if Path(f).name not in STANDARD_NON_CHAPTER_FILES)

    if chapter_filter:
        matched = [
            f for f in chapter_files
            if f == chapter_filter
            or Path(f).name == chapter_filter
            or Path(f).stem.startswith(chapter_filter)
        ]
        if not matched:
            raise FileNotFoundError(f"No chapter matching '{chapter_filter}' in {study_dir}")
        audited_md_files = matched
    else:
        audited_md_files = study_md_files

    # Handle courses not yet condensed
    if not study_md_files and not manifest_path.is_file():
        if strict_empty:
            add_finding(
                findings,
                "P0",
                "UNCONDENSED_OR_STALE",
                ".manifest.json",
                None,
                f"Course {course} has not been condensed yet ({inv['counts']['NEW']} actionable sources pending).",
                f"Run /condense {course} first.",
            )
        return {
            "course": course,
            "sem": sem,
            "status": "NOT_CONDENSED",
            "verification_state": "NOT_CONDENSED",
            "stale_files": [],
            "study_files_count": 0,
            "chapter_files": [],
            "inventory_counts": inv["counts"],
            "counts_by_severity": {"P0": len([f for f in findings if f["severity"] == "P0"]), "P1": 0, "P2": 0},
            "findings": findings,
        }

    # 1. Manifest & originals sync checks
    for it in inv["actionable"]:
        add_finding(
            findings,
            "P0",
            "UNCONDENSED_OR_STALE",
            ".manifest.json",
            None,
            f"Original source '{it['source']}' is {it['status']} ({it['tier']}) and not up-to-date in study/.",
            f"Run /condense {course} before final verification.",
        )

    for it in inv["non_primary_pending"]:
        add_finding(
            findings,
            "P1",
            "UNCONDENSED_OR_STALE",
            ".manifest.json",
            None,
            f"Non-primary original '{it['source']}' has pending status {it['status']} ({it['tier']}).",
            f"Sync manifest skips/tier3 entries via /condense {course}.",
        )

    for rem in inv["removed_sources"]:
        add_finding(
            findings,
            "P1",
            "UNCONDENSED_OR_STALE",
            ".manifest.json",
            None,
            f"Manifest references removed source '{rem}' that no longer exists in originals/.",
            "Reconcile manifest and remove stale references if source was retracted.",
        )

    # Manifest chapters <-> disk chapters consistency
    manifest_chapters: dict[str, Any] = manifest.get("chapters", {})
    for ch_file in manifest_chapters:
        if not (study_dir / ch_file).is_file():
            add_finding(
                findings,
                "P0",
                "UNCONDENSED_OR_STALE",
                ".manifest.json",
                None,
                f"Manifest lists chapter '{ch_file}' which is missing on disk.",
                f"Rebuild missing chapter via /condense {course}.",
            )
    for ch_file in chapter_files:
        if ch_file not in manifest_chapters:
            add_finding(
                findings,
                "P1",
                "UNCONDENSED_OR_STALE",
                ch_file,
                None,
                f"Chapter file '{ch_file}' exists on disk but is untracked in .manifest.json['chapters'].",
                "Register the chapter and its contributing sources in .manifest.json.",
            )

    # 2. Required companion & capstone files
    if not chapter_filter:
        for req in ("overview.md", "glossary.md", "CONDENSE_LOG.md"):
            if not (study_dir / req).is_file():
                add_finding(
                    findings,
                    "P1",
                    "CROSS_CHAPTER_DRIFT",
                    req,
                    None,
                    f"Required course companion file '{req}' is missing.",
                    f"Generate '{req}' per exam-archetypes.md.",
                )
        expected_capstone = CAPSTONE_BY_COURSE.get(course, "rubric_and_defense.md")
        if chapter_files and not (study_dir / expected_capstone).is_file():
            add_finding(
                findings,
                "P1",
                "CROSS_CHAPTER_DRIFT",
                expected_capstone,
                None,
                f"Required exam-archetype capstone file '{expected_capstone}' is missing.",
                f"Create '{expected_capstone}' per exam-archetypes.md.",
            )

    # 3. Per-file markdown checks
    all_chapter_terms: dict[str, list[str]] = {}
    for rel_md in audited_md_files:
        md_path = study_dir / rel_md
        text = md_path.read_text(encoding="utf-8", errors="replace")
        blocks = iter_fenced_blocks(text)
        non_code = strip_code_for_line_scan(text)

        check_links(md_path, rel_md, root, study_dir, non_code, findings)
        if Path(rel_md).name != "CONDENSE_LOG.md":
            check_math_and_artifacts(rel_md, text, non_code, findings)
            check_fenced_blocks(rel_md, text, blocks, findings)

        if rel_md in chapter_files:
            terms = check_chapter_template(rel_md, text, blocks, findings)
            all_chapter_terms[rel_md] = terms

            # Check mapped sources are actually cited in the chapter
            ch_meta = manifest_chapters.get(rel_md, {})
            unquoted_text = urllib.parse.unquote(text)
            for src_rel in ch_meta.get("sources", []):
                src_name = Path(src_rel).name
                src_stem = Path(src_rel).stem
                if src_name not in unquoted_text and src_stem not in unquoted_text:
                    add_finding(
                        findings,
                        "P1",
                        "CITATION_MISMATCH",
                        rel_md,
                        None,
                        f"Manifest maps source '{src_rel}' to this chapter, but the chapter never cites '{src_name}'.",
                        "Verify whether content from this source was omitted or add explicit provenance link.",
                    )

    # 4. Cross-chapter rollup checks (overview.md & glossary.md)
    if not chapter_filter:
        overview_path = study_dir / "overview.md"
        if overview_path.is_file():
            ov_text = urllib.parse.unquote(overview_path.read_text(encoding="utf-8", errors="replace"))
            for ch_file in chapter_files:
                ch_name = Path(ch_file).name
                if ch_name not in ov_text:
                    add_finding(
                        findings,
                        "P1",
                        "CROSS_CHAPTER_DRIFT",
                        "overview.md",
                        None,
                        f"Chapter '{ch_file}' is not linked or indexed in overview.md.",
                        "Add the chapter to the overview.md chapter index table.",
                    )

        glossary_path = study_dir / "glossary.md"
        if glossary_path.is_file() and all_chapter_terms:
            gl_text_norm = normalize_term(glossary_path.read_text(encoding="utf-8", errors="replace"))
            for ch_file, terms in all_chapter_terms.items():
                for term in terms:
                    norm_t = normalize_term(term)
                    # Also allow matching the primary headword before parentheses
                    headword = re.split(r"\s*\(", norm_t)[0].strip()
                    if norm_t not in gl_text_norm and (not headword or headword not in gl_text_norm):
                        add_finding(
                            findings,
                            "P1",
                            "OMISSION_MINOR",
                            "glossary.md",
                            None,
                            f"Chapter Fachbegriff '{term}' (from {ch_file} Section 7) is missing from master glossary.md.",
                            f"Add '{term}' to glossary.md with a link to {ch_file}.",
                        )

    # 5. Verification staleness check
    ver_meta = manifest.get("verification")
    stale_files: list[str] = []
    if not isinstance(ver_meta, dict) or not ver_meta.get("verdict"):
        verification_state = "UNVERIFIED"
    else:
        current_study_fps = compute_study_fingerprints(study_dir)
        saved_study_fps: dict[str, str] = ver_meta.get("study_sha256", {})
        saved_source_fps: dict[str, str] = ver_meta.get("originals_sha256", {})

        for k, v in current_study_fps.items():
            if saved_study_fps.get(k) != v:
                stale_files.append(f"study:{k}")
        for k in set(saved_study_fps.keys()) - set(current_study_fps.keys()):
            stale_files.append(f"study_removed:{k}")

        manifest_sources = manifest.get("sources", {})
        for k, meta in manifest_sources.items():
            if meta.get("tier") in {"tier1", "tier2"} and saved_source_fps.get(k) != meta.get("sha256"):
                stale_files.append(f"original:{k}")

        if stale_files or inv["counts"]["NEW"] > 0 or inv["counts"]["MODIFIED"] > 0:
            verification_state = "STALE"
        else:
            verification_state = ver_meta.get("verdict", "UNVERIFIED")

    p0 = sum(1 for f in findings if f["severity"] == "P0")
    p1 = sum(1 for f in findings if f["severity"] == "P1")
    p2 = sum(1 for f in findings if f["severity"] == "P2")

    static_status = "PASS" if (p0 == 0 and p1 == 0) else "FAIL"

    return {
        "course": course,
        "sem": sem,
        "status": static_status,
        "verification_state": verification_state,
        "last_verified_at": ver_meta.get("verified_at") if isinstance(ver_meta, dict) else None,
        "stale_files": stale_files,
        "study_files_count": len(study_md_files),
        "chapter_files": chapter_files,
        "inventory_counts": inv["counts"],
        "counts_by_severity": {"P0": p0, "P1": p1, "P2": p2},
        "findings": findings,
    }


def print_human_report(res: dict[str, Any]) -> None:
    c = res["counts_by_severity"]
    last_v = res.get("last_verified_at") or "never"
    print(f"=== {res['course']} ({res['sem']}) ===")
    print(
        f"  Static Audit: {res['status']} (P0={c['P0']}, P1={c['P1']}, P2={c['P2']}) | "
        f"Deep Verify State: {res['verification_state']} (last: {last_v})"
    )
    print(
        f"  Study files: {res['study_files_count']} ({len(res['chapter_files'])} chapters) | "
        f"Originals pending: NEW={res['inventory_counts']['NEW']}, MODIFIED={res['inventory_counts']['MODIFIED']}"
    )
    if res["stale_files"]:
        preview = ", ".join(res["stale_files"][:6])
        more = f" (+{len(res['stale_files']) - 6} more)" if len(res["stale_files"]) > 6 else ""
        print(f"  Stale since last verify: {preview}{more}")
    if res["findings"]:
        print("  Static Findings:")
        for f in res["findings"]:
            loc = f"{f['file']}:{f['line']}" if f["line"] else f["file"]
            print(f"    [{f['severity']} | {f['category']}] {loc} — {f['message']}")


def main() -> int:
    default_root = Path(__file__).resolve().parents[4]
    parser = argparse.ArgumentParser(description="Deterministic static audit for condensed coursework.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--course", help="Course folder name (e.g., STA_DS)")
    group.add_argument("--all", action="store_true", help="Audit all courses under originals/<sem>/")
    parser.add_argument("--chapter", help="Optional chapter filename or prefix (only with --course)")
    parser.add_argument("--sem", default="sem1", help="Semester folder (default: sem1)")
    parser.add_argument("--root", default=str(default_root), help="Coursework root path")
    parser.add_argument("--strict-empty", action="store_true", help="Fail courses with 0 condensed files")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    if args.chapter and args.all:
        print("Error: --chapter cannot be combined with --all", file=sys.stderr)
        return 1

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
                audit_course(
                    root=root,
                    sem=args.sem,
                    course=c_name,
                    chapter_filter=args.chapter,
                    strict_empty=args.strict_empty,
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
