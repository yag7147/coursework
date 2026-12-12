#!/usr/bin/env python3
"""Extract clean Markdown and code cells from a Jupyter notebook (.ipynb).

Strips base64 image attachments and rich binary outputs so notebooks condense cleanly
without bloating context.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ATTACHMENT_IMG_RE = re.compile(r"!\[([^\]]*)\]\(attachment:[^)]+\)")


def clean_markdown(text: str) -> str:
    """Replace embedded attachment image references with a concise placeholder."""
    return ATTACHMENT_IMG_RE.sub(
        lambda m: f"[embedded image stripped: {m.group(1) or 'diagram'}]",
        text,
    )


def format_output(out: dict, max_lines: int) -> str | None:
    """Format a single Jupyter cell output concisely, omitting binary blobs."""
    otype = out.get("output_type", "")
    if otype == "stream":
        txt = "".join(out.get("text", []))
    elif otype in ("execute_result", "display_data"):
        data = out.get("data", {})
        if "text/plain" in data:
            txt = "".join(data["text/plain"])
        elif any(k.startswith("image/") or k == "text/html" for k in data):
            kinds = ", ".join(sorted(data.keys()))
            return f"[rich output omitted: {kinds}]"
        else:
            return None
    elif otype == "error":
        ename = out.get("ename", "Error")
        evalue = out.get("evalue", "")
        txt = f"{ename}: {evalue}"
    else:
        return None

    lines = txt.rstrip().splitlines()
    if len(lines) > max_lines:
        lines = lines[:max_lines] + [f"... ({len(lines) - max_lines} more output lines truncated)"]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract clean Markdown + code from an .ipynb file.")
    parser.add_argument("ipynb_path", help="Path to .ipynb notebook")
    parser.add_argument("--include-outputs", action="store_true", help="Include concise text outputs")
    parser.add_argument("--max-output-lines", type=int, default=20, help="Max text lines per output")
    args = parser.parse_args()

    nb_path = Path(args.ipynb_path).resolve()
    if not nb_path.is_file():
        print(f"Error: file not found: {nb_path}", file=sys.stderr)
        return 1

    with nb_path.open("r", encoding="utf-8") as f:
        nb = json.load(f)

    cells = nb.get("cells", [])
    md_count = sum(1 for c in cells if c.get("cell_type") == "markdown")
    code_count = sum(1 for c in cells if c.get("cell_type") == "code")

    print(f"FILE: {nb_path}")
    print(f"CELLS: {len(cells)} total ({md_count} markdown, {code_count} code)")
    print("-" * 72)

    for idx, cell in enumerate(cells, start=1):
        ctype = cell.get("cell_type", "")
        raw_src = "".join(cell.get("source", []))
        if not raw_src.strip():
            continue

        if ctype == "markdown":
            print(f"\n### [Cell {idx} — Markdown]\n")
            print(clean_markdown(raw_src).rstrip())
        elif ctype == "code":
            print(f"\n### [Cell {idx} — Code]\n")
            print("```python")
            print(raw_src.rstrip())
            print("```")
            if args.include_outputs:
                outs = [
                    fmt for fmt in (
                        format_output(o, args.max_output_lines) for o in cell.get("outputs", [])
                    ) if fmt
                ]
                if outs:
                    print("\n**Output:**\n```text")
                    print("\n---\n".join(outs))
                    print("```")
        else:
            print(f"\n### [Cell {idx} — {ctype}]\n")
            print(raw_src.rstrip())

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
