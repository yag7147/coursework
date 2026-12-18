# Coursework

## Purpose
1. **Material → Study Notes:** Pull raw course materials from Moodle (and future sources) into `originals/`, then distill them into clean, streamlined, efficient notes in `study/`—structured for learning rather than mirroring the messy university layout.
2. **LLM Tutor Context:** Keep deep, accurate context on the exact courses, lectures, exercises, and exam regulations in one place so any agent can act as an informed tutor immediately—grounded in the actual materials without rebuilding context each session.

## Rules

- `originals/` is **strictly read-only** (raw Moodle downloads, SPO/MHB/exam PDFs, `PROPRA_DS/praktikum-ds` submodule). Never edit or delete anything there.
- `maintenance/` is isolated (`moodle-dl` + GitHub auto-sync). Do not touch unless asked.
- Put study notes in `study/` in plain **German** (keep original English technical terms). Use **English** for chat, plans, and filenames.
- Keep everything minimal and barebones. No extra logs, dashboards, or rigid templates.
- Whenever you add, change, or remove any script, skill, or function, update `README.md` to match.
- Never fabricate data or citations. Prefer `pdftotext` over visual reads for text PDFs.
