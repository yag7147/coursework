---
name: condense
description: >-
  ONLY activate when the user explicitly invokes the `/condense` command syntax
  (e.g., `/condense STA_DS`, `/condense MA1_DS`, or `/condense status`). Do NOT
  auto-trigger during casual discussion about courses. Incrementally condenses
  raw coursework from originals/sem<N>/<COURSE>/ into structured, self-contained
  80/20 Markdown chapters, glossaries, exam capstones, .manifest.json state, and
  CONDENSE_LOG.md audit logs under study/sem<N>/<COURSE>/.
---

# `/condense` — Incremental Coursework Condensing Skill

Transforms rolling-release raw course materials from `originals/sem<N>/<COURSE>/` into self-contained, exam-focused Markdown chapters and companion assets in `study/sem<N>/<COURSE>/`.

## Invocation Syntax

| Command | Action |
|:--------|:-------|
| `/condense <COURSE>` | Incrementally catch up `<COURSE>` (default `sem1`) — processes only `NEW`, `MODIFIED`, or `MISSING_OUTPUT` files. |
| `/condense <COURSE> --sem sem2` | Same, targeting a specific semester folder. |
| `/condense status` | Read-only check (`inventory_course.py --all`) showing pending deltas across all courses; writes nothing. |

## Hard Rules

1. **Strict Manual Trigger:** Only run this workflow when explicitly invoked via `/condense ...`.
2. **`originals/` is strictly read-only.** Never modify, move, rename, or delete any file inside `originals/`.
3. **Incremental & idempotent.** Always run `scripts/inventory_course.py` first. Process **only** `NEW`, `MODIFIED`, or `MISSING_OUTPUT` items. If `UP_TO_DATE: true`, report `"<COURSE> is already up to date"` and stop without writing files.
4. **No tutoring or solving homework.** Never solve problem sheets or write assignment answers. Curate the prioritized **Exercise Roadmap** (Section 5 of chapter template) instead.
5. **Language policy.** Write 100% of prose in **English**, keeping exact **German *Fachbegriffe*** bolded inline on first use (e.g., *"The **Konfidenzintervall** (confidence interval)..."*) and rolling them up into `glossary.md`.
6. **Verify math & diagrams visually.** Never trust `pdftotext` alone on pages listed in `VISUAL_REVIEW_PAGES`. Render key flagged pages with `scripts/render_pages.sh` into `<Artifact Directory Path>/scratch/pdf_renders/<COURSE>/` and inspect them via `read_file`.

---

## 5-Stage Procedure

### Stage 0 — Delta & Reconciliation
- For `/condense status`, run and report the output, then stop:
  ```bash
  python3 /home/yannick/Coursework/.agents/skills/condense/scripts/inventory_course.py --all --sem sem1
  ```
- For `/condense <COURSE>`, run:
  ```bash
  python3 /home/yannick/Coursework/.agents/skills/condense/scripts/inventory_course.py --course <COURSE> --sem sem1
  ```
- If `UP_TO_DATE: true`, report that `<COURSE>` is already up to date and exit.
- Group actionable `tier1`/`tier2` sources into natural weekly or topic chapters (`<NN>_<topic>.md`) and map `skip`/`tier3` items to their related chapters.

### Stage 1 — Exam Contract, Announcements & Deadlines
1. Read the course entry in `AGENTS.md` (Sem 1) or `study/CURRICULUM.md` (Sem 2+), plus [references/exam-archetypes.md](./references/exam-archetypes.md) to determine exact exam format, allowed aids, and required capstone asset.
2. Read all `NEW` / `MODIFIED` `.md` announcement and section-summary files in `originals/sem<N>/<COURSE>/`.
3. If any new exam dates, room changes, bonus deadlines, or scope cuts appear, update `study/DEADLINES.md` immediately and note it for `CONDENSE_LOG.md`.

### Stage 2 — Format-Aware Extraction
Extract only the actionable `tier1` and `tier2` files:
- **PDFs:**
  ```bash
  python3 /home/yannick/Coursework/.agents/skills/condense/scripts/extract_pdf.py "<pdf_path>" --start 1 --end 60
  ```
  For any page listed in `VISUAL_REVIEW_PAGES` whose equations, tables, or diagrams matter for the chapter, render to PNGs in scratch and inspect with `read_file`:
  ```bash
  /home/yannick/Coursework/.agents/skills/condense/scripts/render_pages.sh "<pdf_path>" <start_p> <end_p> "<Artifact Directory Path>/scratch/pdf_renders/<COURSE>"
  ```
- **Jupyter Notebooks (`.ipynb`):**
  ```bash
  python3 /home/yannick/Coursework/.agents/skills/condense/scripts/extract_ipynb.py "<ipynb_path>"
  ```
- **Tier 3 Books:** Do **not** extract or condense cover-to-cover. Query specific page ranges only if a `tier1` slide/exercise explicitly references a missing definition or proof.
- **Large Catch-Up Runs (4+ chapters):** Process one chapter at a time (or use parallel `research` subagents for raw per-chapter extraction only) so every chapter keeps consistent depth.

### Stage 3 — Chapter Synthesis or Surgical Update
1. Follow [references/chapter-template.md](./references/chapter-template.md) strictly (Metadata Header + all 7 numbered sections mandatory).
2. **New week/topic (`NEW`):** Write a complete, self-contained `study/sem<N>/<COURSE>/<NN>_<topic>.md` file.
3. **Chapter delta (`MODIFIED` or new solution/supplement for an existing chapter):** Read the existing chapter `.md` and use `edit_file` surgically rather than overwriting unrelated sections.
4. **Tier 2 solutions:** Use official solutions only to verify tested methods, flag common pitfalls, and mark `Solution Available? = Yes (<filename>)` in the Exercise Roadmap — never paste full homework solutions.

### Stage 4 — Rollups, QA Gate, Manifest & Audit Log
1. **Course Rollups:** Create or update `overview.md`, `glossary.md` (alphabetical DE ↔ EN rollup across all chapters), and the course's capstone file per [references/exam-archetypes.md](./references/exam-archetypes.md).
2. **QA Gate:** Verify zero `pdftotext` math corruption (`p x 2`, missing `\bar{}`, broken roots/fractions), valid KaTeX & Mermaid syntax, accurate `[Source, pp. X–Y]` citations, zero solved homework answers, and `originals/` untouched.
3. **Atomic Manifest Update:**
   ```bash
   python3 /home/yannick/Coursework/.agents/skills/condense/scripts/update_manifest.py \
     --course <COURSE> --sem sem1 --sync-skips \
     --entries-file "<scratch_entries.json>" --chapters-file "<scratch_chapters.json>"
   ```
4. **Audit Log:** Append a full run entry to `study/sem<N>/<COURSE>/CONDENSE_LOG.md` following [references/log-template.md](./references/log-template.md).
5. **Re-verify:** Re-run `inventory_course.py --course <COURSE> --sem sem1` to confirm `UP_TO_DATE: true`.
