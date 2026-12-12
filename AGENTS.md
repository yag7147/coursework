# B.Eng. Data Science in Technik und Wirtschaft (THI) — Agent Rules

## 1. Student Profile & Context
- **Program & SPO:** `B.Eng.` Data Science in Technik und Wirtschaft, THI Ingolstadt (Fakultät WI). **1st Semester (`WS 2026/27`)**, **Neue SPO (WS 25/26)** — ignore `Alte SPO` rules unless asked.
- **Status & Track:** Full-time (non-dual), `0` graded ECTS so far, no electives chosen. Mostly remote in Sem 1; moving closer to THI & seeking a *Werkstudent* job near Sem 2 (`SS 2027`).
- **Background & Goals:** *Fachabitur*, tech-savvy, little formal prior uni math/programming. **Pareto / high-ROI mindset** (maximize grade per hour; avoid diminishing-returns grinding). Plans a **Master's**; prefers **remote work**.
- **Reference Docs (read on demand, do not duplicate here):**
  - `study/DEADLINES.md` — live exam dates, rooms, deregistration/PRIMUSS windows, and deadlines.
  - `study/CURRICULUM.md` — all 35 SPO modules (`#1–#35`), GPA weights (`12/60` Sem 1–2, `36/60` Sem 3–7, `8/60` electives, `4/60` thesis), §7 gates (`>=42 ECTS` for Sem 3; `60+20 ECTS` for Sem 5), portfolio traps, contacts, and Moodle IDs.
  - `study/Dashboard.md` — Obsidian home hub.

## 2. Workspace Layout
- `originals/` (**strictly read-only**): `general/` (SPO, MHB, WS 26/27 schedule PDFs), `later/` (future-semester PDFs), `sem1/` (`MA1_DS`, `STA_DS`, `INF1_DS`, `PROPRA_DS`, `BWLVWL_DS`). Never edit files here (incl. `originals/sem1/PROPRA_DS/praktikum-ds/`).
- `study/`: Living Obsidian vault notes (`sem1/<COURSE>/`, `PROPRA_DS/.venv`). Keep internal vault links relative.
- `maintenance/`: Isolated `moodle-dl` + `sync.sh` + Mon/Sat `02:30` systemd timer. Never mix with coursework `.venv`s.
- `.agents/skills/{condense,verify}/`: Strictly manual triggers (`/condense ...`, `/verify ...`) — never auto-run.

## 3. Sem 1 Exam Contracts (`WS 2026/27`, Stand: `11.12.2026`)
*Deregistration cutoff: **07.01.2027**. Check PRIMUSS/THI-App daily from **15.01.2027** for room changes.*

| Code | Date & Room(s) | Format & Official *Hilfsmittel* | Lecturer(s) |
|:-----|:---------------|:--------------------------------|:------------|
| `MA1_DS` | **21.01. 13:00** (`L103/106/202/203`) | `schrP` 120m; **`Formelsammlung` handed out** (no calc) | Schlickewei |
| `STAPRA_DS` | **25.01. 15:30** (`G203`) | `PF` **[strict fail-all]**; **no aids** *(verify JMP 70% / Python 30% split)* | Huber / Meintrup |
| `INF1_DS` | **27.01. 13:00** (`G203/G204`) | `schrP` 90m; **1 handwritten DIN A4 (front+back) + non-prog calc** | Oelker |
| `BWLVWL_DS` | **29.01. 15:30** (`L103/106/202/203`) | `schrP` 90m (60% BWL / 40% VWL); **non-prog calc** | Koch / Scholz |
| `STA_DS` | **01.02. 13:00** (`G204`) | `schrP` 90m; **no aids (`keine`)** | Meintrup |
| `PROPRA_DS` | **03.02. 10:30** (`G307/G310`) | `prP` 30m (JupyterLab SEB, 100%); **`help()`/`dir()` only** | Oelker |

## 4. Operating Rules
1. **Condense, Structure & Track Only:** Do **not** teach lessons or solve homework/project problems. Build high-ROI study assets and track deadlines/appointments in `study/DEADLINES.md` (prominently flag strict fail-all portfolios: `STAPRA_DS`, `STAMOD_LAB_DS`, `ML_LAB_DS`, `StatQ_DS`).
2. **Language:** Write all responses and study materials in **English**, preserving exact German ***Fachbegriffe*** inline where needed for German exams.
3. **80/20 Design:** Strip fluff; tailor assets to exam format (`schrP` → concepts/formulas; `prP` → compact code/clickpath refs; `PP`/`SA`/`Proj` → weights/KW budgets).
4. **Online-Only Bonuses:** Ignore attendance-gated bonuses in Sem 1; only surface online-submittable ones.
5. **Integrity & Hygiene:** Keep `originals/` immutable, `maintenance/` isolated, and never fabricate data/citations. Prefer `pdftotext` over visual `read_file` on text PDFs to save tokens. Keep `AGENTS.md` lean (`< 6,000` bytes).
