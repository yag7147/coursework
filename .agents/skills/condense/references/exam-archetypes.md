# Exam Archetypes & Course Companion Files

Every condensed course directory `study/sem<N>/<COURSE>/` maintains four standard course-level files plus one **exam-specific capstone asset** tailored to how that module is graded.

---

## Standard Course-Level Files (All Courses)

1. **`overview.md`**
   - Exact exam format, duration, weighting, and **allowed aids (*Hilfsmittel*)** from `AGENTS.md` + Moodle announcements.
   - Complete chapter index table (`Chapter | File | Sources Covered | Status | Exam Weight/Priority`).
   - Recommended 80/20 study order (prioritizing highest exam-yield chapters first).
2. **`glossary.md`**
   - Master alphabetical DE ↔ EN *Fachbegriffe* table aggregated from Section 7 of every chapter (`German Term | English Meaning | Exam Context | Chapter Link`).
3. **`CONDENSE_LOG.md`**
   - Append-only engineering audit trail following [log-template.md](./log-template.md).
4. **`.manifest.json`**
   - Machine state managed exclusively via `scripts/update_manifest.py`.

---

## Exam-Format Mapping & Capstone Assets

| Course / Archetype | Exam Rules | Natural Chapter Split | Capstone File & Design Spec |
|:-------------------|:-----------|:----------------------|:----------------------------|
| **`STA_DS`** *(Meintrup `2049`)*<br>*Stats + JMP Praktikum* | `schrP` 90m (`STA_DS`) + **strict fail-all** 70% JMP `schrP` 60m (`STAPRA_DS`, KW 50/51) | By week (`Woche 1–9`): `01_<topic>.md` … `09_<topic>.md` | **`jmp_clickpaths.md`** — Exact JMP menu click-paths (`Analyze → Distribution`, `Fit Y by X`, etc.), test-selection decision flowchart, and output-reading checklist (`p-value`, `DF`, `KI`). |
| **`PROPRA_DS`**<br>*Closed-Book Practical* | `prP` 30m in JupyterLab SEB; **no aids except `help()`/`dir()`**, 100% of grade | By session (`01–11`): `01_...md` … `09_tools_and_shell.md`, `10_11_projects.md` | **`exam_cookbook.md`** — Minimal memory-safe Python, NumPy, Pandas, Bash, and `help()`/`dir()` lookup patterns runnable cold without internet/notes, plus top SEB/JupyterHub failure traps. |
| **`INF1_DS`**<br>*1-Sheet Handwritten `schrP`* | `schrP` 90m; **1 DIN A4 sheet, handwritten front & back (no copies)** | By topic (`01_...` – `05_...`) after deduplicating `CS1`/`CS2` vs. main script | **`cheatsheet_A4.md`** — Ruthlessly budgeted to fit **front + back of 1 handwritten DIN A4 page**: dense conversion tables, logic gates, complexity orders, OSI layers, Bash flags, crypto primitives. |
| **`MA1_DS`**<br>*Math Calculation `schrP`* | `schrP` 120m; check Moodle `Formelsammlung` rules | By week (`Woche 0–9`): `00_...md` … `09_...md` | **`formulas_and_methods.md`** — Visually verified formula & pattern-recognition index (*"Integral/Series/ODE looks like X → apply technique Y"*), explicitly cross-checked against `formelsammlung.pdf`. |
| **`BWLVWL_DS`**<br>*Concept/Diagram `schrP`* | `schrP` 90m (**60% BWL / 40% VWL**, non-prog calculator) | By chapter: `bwl_00_...`–`bwl_06_...`, `vwl_00_...`–`vwl_02_...` | **`formulas_and_diagrams.md`** — High-yield BWL ratios/formulas (ROI, Break-Even, Kapitalwert, etc.) + key VWL market/policy curves & diagram takeaways weighted 60/40. |
| **Sem 2+ `PP` / `SA` / `Proj` / `mdlP`** | Portfolio parts, seminar papers, or 15–30m oral exams | By module weeks/topics | **`rubric_and_defense.md`** — Component weights, KW deadlines, strict-fail flags, page/minute budgets, and oral defense Q&A map. |
