# Condense Audit Log — STA_DS (sem1)

*Append-only log of all incremental condensing runs, extraction methods, and current chapter coverage.*

---

## Run 2026-12-09 08:02 — [Initial Catch-Up]
- **Command / Scope:** `originals/sem1/STA_DS/` → `study/sem1/STA_DS/`
- **Delta Summary:** `35` new · `0` modified · `0` rebuilt · `0` unchanged · `19` indexed/Tier-3 (`1` Tier 3 + `18` Skip) · `0` removed

### 1. Sources Processed & Extraction Method
| Source File | Status | Tier | Extraction & Verification Method | Target Output(s) |
|:------------|:------:|:----:|:---------------------------------|:-----------------|
| `Allgemeines/_Statistik_Lehrendendetails.pdf` (4p) | NEW | Tier 1 | `extract_pdf.py` | `overview.md` |
| `Allgemeines/*.md` & `Nachrichten und Ankündigungen/**/[*.md` (18 files) | NEW | Tier 1 | Direct read + checked against `study/DEADLINES.md` | `overview.md`, `01_jmp_introduction.md`, `03_summary_statistics.md`, `07_t_tests.md`, `08_statistical_studies_and_imrad.md` |
| `Woche 1： JMP kennenlernen/StaPra_Blatt01.pdf` (1p) & `JMP lernen*.md` | NEW | Tier 1 | `extract_pdf.py` + direct read | `01_jmp_introduction.md`, `jmp_clickpaths.md` |
| `Woche 2： Abschnitte 1.2, 1.3 und 1.4/FENSTER.docx` | NEW | Tier 1 | Python OOXML extraction (`word/document.xml`) | `02_foundations_scales_and_data_collection.md` |
| `Woche 2： Abschnitte 1.2, 1.3 und 1.4/blatt01.pdf` (4p), `blatt02.pdf` (2p) | NEW | Tier 1 | `extract_pdf.py` | `02_foundations_scales_and_data_collection.md`, `jmp_clickpaths.md` |
| `Woche 3： Kapitel 2 Statistische Kennzahlen/blatt03.pdf` (3p), `blatt04.pdf` (2p) | NEW | Tier 1 | `extract_pdf.py` | `03_summary_statistics.md`, `jmp_clickpaths.md` |
| `Woche 5： Normalverteilung und Konfidenzintervalle/Statistik Normalverteilung und Fehlerbalken (Kap. 4).pdf` (16p) | NEW | Tier 1 | `extract_pdf.py` + `pdftoppm` visual check on pp. 11, 12, 15 (CI/JMP output, error bars, QQ-plot shapes) | `05_normal_distribution_clt_and_confidence_intervals.md`, `jmp_clickpaths.md` |
| `Woche 5： Normalverteilung und Konfidenzintervalle/blatt05.pdf` (1p) | NEW | Tier 1 | `extract_pdf.py` | `04_graphical_representations_and_correlation.md`, `05_normal_distribution_clt_and_confidence_intervals.md`, `jmp_clickpaths.md` |
| `Woche 6： Hypothesentests/Statistik Grundlagen der Hypothesentests (Kap. 5).pdf` (14p) | NEW | Tier 1 | `extract_pdf.py` + `pdftoppm` visual check on pp. 7, 8 (3 decision rules & 1-sided critical/p-value diagrams) | `06_hypothesis_testing_foundations.md`, `jmp_clickpaths.md` |
| `Woche 6： Hypothesentests/blatt06.pdf` (1p) | NEW | Tier 1 | `extract_pdf.py` | `06_hypothesis_testing_foundations.md`, `jmp_clickpaths.md` |
| `Woche 7： t-Tests/blatt07.pdf` (2p) | NEW | Tier 1 | `extract_pdf.py` + `pdftoppm` visual check on p. 1 (table & paired $t$ formula) | `07_t_tests.md`, `jmp_clickpaths.md` |
| `Woche 8： Statistische Studien/Statistik Aufbau statistischer Studien.pdf` (12p) | NEW | Tier 1 | `extract_pdf.py` + `pdftoppm` visual check on pp. 7, 12 (CI vs. relevance $d=2$, sample poster) | `08_statistical_studies_and_imrad.md` |
| `Woche 8： Statistische Studien/FallstudieRaucher.pdf` (2p) | NEW | Tier 1 | `extract_pdf.py` + `pdftoppm` visual check on p. 2 (image-only JMP Oneway & Sample Size dialog) | `08_statistical_studies_and_imrad.md` |
| `Woche 8： Statistische Studien/Streaming.pdf` (2p) | NEW | Tier 1 | `extract_pdf.py` + `pdftoppm` visual check on p. 1 (fixed garbled font math `$H_0: d = \mu_{St} - \mu_{TV} = 0$`, `$H_1: d > 0$`) | `08_statistical_studies_and_imrad.md` |
| `Woche 9： Tests für Anteile und Standardabweichungen/WorldTradeCenter.pdf` (3p) | NEW | Tier 1 | `extract_pdf.py` | `09_proportion_and_variance_tests.md` |
| `Woche 9： Tests für Anteile und Standardabweichungen/blatt08.pdf` (2p) | NEW | Tier 1 | `extract_pdf.py` + `pdftoppm` visual check on p. 1 (Brewery summary table & $\chi^2$ quantile) | `09_proportion_and_variance_tests.md`, `jmp_clickpaths.md` |
| `Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (330p) | NEW_TIER3 | Tier 3 | Registered in `.manifest.json` as `lookup_only`; targeted lookups only for referenced definitions/formulas/JMP click-paths (Sec. 1.1–1.4, Kap. 2–3, Sec. 6.1.1–6.1.3, 6.2.2–6.2.5) | Referenced in Ch. 01–04, 07, 09 |
| 18 datasets / archives / stubs (`.jmp`, `.xlsx`, `.xls`, `.jrn`, `.zip`, `Forum intro.md`) | NEW_SKIP | Skip | Registered in `.manifest.json` as `indexed` and mapped into Exercise Roadmaps | Ch. 01–04, 06–09, `overview.md` |

### 2. Outputs Created / Updated
- **Created:** `01_jmp_introduction.md`, `02_foundations_scales_and_data_collection.md`, `03_summary_statistics.md`, `04_graphical_representations_and_correlation.md`, `05_normal_distribution_clt_and_confidence_intervals.md`, `06_hypothesis_testing_foundations.md`, `07_t_tests.md`, `08_statistical_studies_and_imrad.md`, `09_proportion_and_variance_tests.md`, `overview.md`, `glossary.md` (+95 German *Fachbegriffe* entries), `jmp_clickpaths.md` (Capstone), `.manifest.json`, `CONDENSE_LOG.md`
- **Updated:** None (initial catch-up)
- **Deadlines Checked:** No new dates found beyond those already tracked in `study/DEADLINES.md` (Data Science Vernissage & KW 50/51 JMP exam window already recorded).

### 3. Quality Gate Checks
- [x] Math/LaTeX visually verified on flagged `VISUAL_REVIEW_PAGES` (0 extraction artifacts; resolved `Streaming.pdf` font encoding & read `FallstudieRaucher.pdf` p. 2 JMP screenshots)
- [x] English explanations + exact German *Fachbegriffe* bolded inline and rolled up alphabetically into `glossary.md`
- [x] No homework solutions written (prioritized Exercise Roadmap only across all 9 chapters)
- [x] `originals/` verified untouched (read-only)
- [x] `.manifest.json` updated atomically & re-verified with `inventory_course.py`

### 4. Current Course Coverage Snapshot
| Chapter | File | Status | Contributing Sources |
|:--------|:-----|:-------|:---------------------|
| 01 — Getting Started with JMP | `01_jmp_introduction.md` | Up to Date | `StaPra_Blatt01.pdf`, JMP guides/install posts, `Fitness.jmp`, `IntroJMP_THI_Oct26.jrn`, `NeurodermitisDataExcel.xlsx` |
| 02 — Foundations, Scales & Data Collection | `02_foundations_scales_and_data_collection.md` | Up to Date | `blatt01.pdf`, `blatt02.pdf`, `FENSTER.docx`, `EurostatTable.xls`, `Studierendenumfrage_{klein,gross}.xlsx` |
| 03 — Summary Statistics | `03_summary_statistics.md` | Up to Date | `blatt03.pdf`, `blatt04.pdf`, `Studienalltag.xlsx` |
| 04 — Graphical Representations & Correlation | `04_graphical_representations_and_correlation.md` | Up to Date | `AL_Europa.jmp`, `blatt05.pdf` (A3a–b), targeted Kap. 3 lookup |
| 05 — Normal Distribution, CLT & CIs | `05_normal_distribution_clt_and_confidence_intervals.md` | Up to Date | `Statistik Normalverteilung und Fehlerbalken (Kap. 4).pdf`, `blatt05.pdf` |
| 06 — Hypothesis Testing Foundations | `06_hypothesis_testing_foundations.md` | Up to Date | `Statistik Grundlagen der Hypothesentests (Kap. 5).pdf`, `blatt06.pdf`, `JMP_Tabelle_zu_z-Test.jmp` |
| 07 — t-Tests | `07_t_tests.md` | Up to Date | `blatt07.pdf`, `Braking.jmp`, `Job_satisfaction.jmp`, `Running_Heats.jmp`, `Gingko.jmp` |
| 08 — Statistical Studies & IMRaD | `08_statistical_studies_and_imrad.md` | Up to Date | `Statistik Aufbau statistischer Studien.pdf`, `FallstudieRaucher.{pdf,jmp}`, `Streaming.{pdf,jmp}` |
| 09 — Proportion & Variance Tests | `09_proportion_and_variance_tests.md` | Up to Date | `blatt08.pdf`, `WorldTradeCenter.pdf`, `Brauerei.jmp` |

---

## Run 2026-12-12 09:01 — [Incremental Update]
- **Command / Scope:** `originals/sem1/STA_DS/` → `study/sem1/STA_DS/`
- **Delta Summary:** `6` new · `0` modified · `0` rebuilt · `54` unchanged · `1` indexed/Skip · `0` removed

### 1. Sources Processed & Extraction Method
| Source File | Status | Tier | Extraction & Verification Method | Target Output(s) |
|:------------|:------:|:----:|:---------------------------------|:-----------------|
| `Allgemeines/Sie sind in Gruppe 3. Ihre Prüfung： Freitag, 18.12... (Kopie).md` | NEW | Tier 1 | Direct read → updated `study/DEADLINES.md`, `overview.md`, `jmp_clickpaths.md` | `overview.md`, `jmp_clickpaths.md` |
| `Allgemeines/Nachrichten und Ankündigungen/26-12-07 Treffpunkt um 17_00 Uhr/[155576] David Meintrup.md` | NEW | Tier 1 | Direct read (past Vernissage meeting notice) | `overview.md` |
| `Allgemeines/Nachrichten und Ankündigungen/26-12-08 Infos zu Freitag 11.12. und Montag 14.02/[155670] David Meintrup.md` | NEW | Tier 1 | Direct read → noted Week 10 excluded from JMP practical exam & Mon 14.12. 14:00 *Proberunde* | `overview.md`, `10_nonparametric_and_equivalence_tests.md` |
| `Praktische Prüfung JMP Proberunde/Abgabe JMP - Praktische Prüfung/Assignment intro.md` | NEW | Tier 1 | Direct read → documented `<Nachname>.jmp` upload naming rule | `overview.md`, `jmp_clickpaths.md` |
| `Woche 10： nicht-parametrische Tests und Äquivalenztests/Nichtparametrische Tests und Äquivalenztests.pdf` (18p) | NEW | Tier 1 | `extract_pdf.py` + `pdftoppm` visual check on pp. 5, 6, 9, 13, 14, 15 (Wilcoxon signed-rank/rank-sum formulas, TOST 4 cases & JMP screenshots) | `10_nonparametric_and_equivalence_tests.md`, `jmp_clickpaths.md` |
| `Woche 10： nicht-parametrische Tests und Äquivalenztests/blatt09.pdf` (2p) | NEW | Tier 1 | `extract_pdf.py` + `pdftoppm` visual check on pp. 1, 2 | `10_nonparametric_and_equivalence_tests.md`, `jmp_clickpaths.md` |
| `Woche 10： nicht-parametrische Tests und Äquivalenztests/Studierende.jmp` | NEW_SKIP | Skip | Registered in `.manifest.json` as `indexed` (mapped in Chapter 10 Exercise Roadmap) | `10_nonparametric_and_equivalence_tests.md` |

### 2. Outputs Created / Updated
- **Created:** `10_nonparametric_and_equivalence_tests.md`
- **Updated:** `study/DEADLINES.md`, `overview.md` (synced 11.12.2026 official exam schedule + Dec 18 Gruppe 3 JMP exam + Chapter 10 index + relative links), `glossary.md` (+5 net entries, 108 total), `jmp_clickpaths.md` (added `<Nachname>.jmp` upload rule, fixed JMP 19 `Sample Size Explorers` path, added Week 10 theory-only block), `.manifest.json`
- **Deadlines Checked:** Updated `study/DEADLINES.md` with **Mon 2026-12-14 14:00** *Proberunde Praktische Prüfung JMP* and **Fri 2026-12-18 13:15 (`K013`, Gruppe 3)** `STAPRA_DS` JMP Practical Exam (arrive 13:05; Week 10 excluded).

### 3. Quality Gate Checks
- [x] Math/LaTeX visually verified on flagged `VISUAL_REVIEW_PAGES` (pp. 5, 6, 9, 13, 14, 15 & `blatt09` pp. 1–2; 0 extraction artifacts)
- [x] Obsidian-ready YAML frontmatter, relative links, foldable `> [!question]-` callouts, and English explanations + exact German *Fachbegriffe*
- [x] No homework solutions written (prioritized Exercise Roadmap only; `blatt09` unsolved)
- [x] `originals/` verified untouched (read-only)
- [x] `.manifest.json` updated atomically & re-verified with `inventory_course.py`

### 4. Current Course Coverage Snapshot
| Chapter | File | Status | Contributing Sources |
|:--------|:-----|:-------|:---------------------|
| 01–09 | `01_jmp_introduction.md` … `09_proportion_and_variance_tests.md` | Up to Date | Unchanged from Run 2026-12-09 (remediation tracked in `VERIFY_REPORT.md`) |
| 10 — Nonparametric & Equivalence Tests | `10_nonparametric_and_equivalence_tests.md` | Up to Date | `Nichtparametrische Tests und Äquivalenztests.pdf`, `blatt09.pdf`, `[155670]`, `Studierende.jmp` |


---

## Run 2026-12-12 09:11 — [Verification Remediation (`/verify STA_DS --fix`)]
- **Command / Scope:** Surgical remediation of all `P0` / `P1` / `P2` findings from `VERIFY_REPORT.md` (`2026-12-12 08:55`) across `01`–`09`, `overview.md`, `jmp_clickpaths.md`, `glossary.md`, and `.manifest.json`
- **Delta Summary:** `1` reclassified (`skip` → `tier1`: `Woche 1： JMP kennenlernen/IntroJMP_THI_Oct26.jrn`) · `11` study files remediated · `0` new/modified originals pending (`UP_TO_DATE: true`)

### 1. Key Remediations Applied
- **Factual & JMP 19 Fixes (`P0-1`–`P0-5`, `P0-7`):** Fixed JMP horizontal QQ-plot heavy/light tail S-curve orientation (`05`), updated retired `DOE > Design Diagnostics > Sample Size and Power` to JMP 19's `DOE > Sample Size Explorers > Power` (`08`, `jmp_clickpaths.md`), corrected JMP `Two Sample Test for Proportions` to **Adjusted Wald / Agresti–Caffo** (`09`), corrected Parallel Plot crossing lines to **weak or negative** correlation (`04`, `glossary.md`), fixed Graph Builder *Stabdiagramm* (`Bar > Needle`), *Dot Plot* (`X` + `Jitter Side: Positive`), and *Parallel Plot* (`Shift-Click ▼ Graph Builder > Parallel Axis Merging > Never`) click-paths (`04`, `jmp_clickpaths.md`), and reclassified + condensed `IntroJMP_THI_Oct26.jrn` (`01`, `jmp_clickpaths.md`, `.manifest.json`).
- **Homework Policy & Citation Fixes (`P1-5`–`P1-16`, `P1-18`–`P1-20`):** Purged all leaked exercise solutions across Chapters `01`, `02`, `03`, `06`, `07`, `09` (replaced with textbook worked examples or synthetic scenarios), separated `ActiveComponent.jmp` ($p=50.86\%$) from `Job_satisfaction.jmp` (`07`), pointed `Sauerstoff.jmp` to `BuchMeintrupData.zip` (`04`, `05`, `overview.md`), trimmed out-of-week scope creep (`01`, `02`, `07`, `09`), and added verified `> [!CAUTION] Textbook Erratum` callouts in Chapters `02`, `07`, and `09`.
- **Obsidian Formatting, Omissions & Rollups (`P1-1`–`P1-3`, `P1-17`, `P1-21`–`P1-26`, `P2-1`–`P2-10`):** Added YAML frontmatter, relative source links, and foldable `> [!question]-` callouts across `01`–`09`; removed all `file://` URLs from `glossary.md` (now **125** alphabetical entries; note initial Run 2026-12-09 actually created 103 entries); relabeled `jmp_clickpaths.md` to **8 Parametric Hypothesis Tests (Weeks 6–9)**; verified **`static_audit.py` = `PASS (P0=0, P1=0, P2=0)`**.
