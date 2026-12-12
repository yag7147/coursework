#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 4 ] || [ "$#" -gt 5 ]; then
    echo "Usage: $0 <pdf_path> <start_page> <end_page> <out_dir> [dpi]" >&2
    exit 1
fi

PDF_PATH="$1"
START_PAGE="$2"
END_PAGE="$3"
OUT_DIR="$4"
DPI="${5:-150}"

if ! command -v pdftoppm >/dev/null 2>&1; then
    echo "Error: pdftoppm not found in PATH" >&2
    exit 1
fi

if [ ! -f "$PDF_PATH" ]; then
    echo "Error: PDF not found: $PDF_PATH" >&2
    exit 1
fi

mkdir -p "$OUT_DIR"

BASENAME="$(basename "$PDF_PATH" .pdf)"
SAFE_PREFIX="$(printf '%s' "$BASENAME" | tr -cs '[:alnum:]_-' '_' | sed 's/^_//;s/_$//')"

pdftoppm -png -r "$DPI" -f "$START_PAGE" -l "$END_PAGE" "$PDF_PATH" "$OUT_DIR/$SAFE_PREFIX"

find "$OUT_DIR" -maxdepth 1 -type f -name "${SAFE_PREFIX}-*.png" | sort
