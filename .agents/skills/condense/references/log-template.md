# Condense Audit Log Template (`CONDENSE_LOG.md`)

Prepend a header once when initializing `CONDENSE_LOG.md`, then **append** one structured block per run at the bottom. Never delete prior run entries.

## Initial File Header

```markdown
# Condense Audit Log — <COURSE> (<semN>)

*Append-only log of all incremental condensing runs, extraction methods, and current chapter coverage.*
```

## Per-Run Entry Template

```markdown
---

## Run <YYYY-MM-DD HH:MM> — [<Initial Catch-Up | Incremental Update | Rebuild Missing>]
- **Command / Scope:** `originals/<semN>/<COURSE>/` → `study/<semN>/<COURSE>/`
- **Delta Summary:** `<N_NEW>` new · `<N_MOD>` modified · `<N_MISS>` rebuilt · `<N_UNCH>` unchanged · `<N_SKIP>` indexed/Tier-3 · `<N_REM>` removed

### 1. Sources Processed & Extraction Method
| Source File | Status | Tier | Extraction & Verification Method | Target Output(s) |
|:------------|:------:|:----:|:---------------------------------|:-----------------|
| `<rel/path.pdf>` (<N>p) | NEW / MODIFIED | Tier 1 | `extract_pdf.py` + `pdftoppm` visual check on pp. X, Y (`math`/`diagrams`) | `<NN_chapter.md>` |
| `<rel/notebook.ipynb>` | NEW | Tier 1 | `extract_ipynb.py` (stripped base64 attachments/outputs) | `<NN_chapter.md>` |
| `<rel/loesung.pdf>` | NEW | Tier 2 | `extract_pdf.py` → verified traps & solution availability only | `<NN_chapter.md>` |
| `<rel/book.pdf>` | NEW_TIER3 | Tier 3 | Registered in `.manifest.json` as `lookup_only` (not bulk-condensed) | — |
| `<rel/data.jmp>` | NEW_SKIP | Skip | Registered in `.manifest.json` as `indexed` (referenced in Exercise Roadmap) | `<NN_chapter.md>` |

### 2. Outputs Created / Updated
- **Created:** `<list of new .md files>` (or `None`)
- **Updated:** `<list of surgically edited chapters, overview.md, glossary.md (+N terms), capstone file, .manifest.json>`
- **Deadlines Checked:** `<No new dates found | Updated study/DEADLINES.md with ...>`

### 3. Quality Gate Checks
- [x] Math/LaTeX visually verified on flagged `VISUAL_REVIEW_PAGES` (0 extraction artifacts)
- [x] English explanations + exact German *Fachbegriffe* bolded inline
- [x] No homework solutions written (prioritized Exercise Roadmap only)
- [x] `originals/` verified untouched (read-only)
- [x] `.manifest.json` updated atomically & re-verified with `inventory_course.py`

### 4. Current Course Coverage Snapshot
| Chapter | File | Status | Contributing Sources |
|:--------|:-----|:-------|:---------------------|
| <01 — Topic> | `<01_topic.md>` | Up to Date | `<file1>`, `<file2>` |
```
