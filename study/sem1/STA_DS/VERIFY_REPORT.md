---
course: STA_DS
semester: sem1
type: verify_report
verdict: PASS # PASS | PASS_WITH_WARNINGS | FAIL
last_verified: 2026-12-12
p0_blockers: 0
p1_majors: 0
p2_advisories: 1
tags:
  - sta_ds
  - sem1
  - verification
---

# Verification Audit Report — STA_DS (sem1)

> **Verdict:** `PASS` | **Audited:** `2026-12-12 09:20` | **Scope:** `Full Course (Ch. 01–10 + Rollups)`
> **Defects Open:** `P0: 0` · `P1: 0` · `P2: 1` *(all 13 prior P0s, 26 prior P1s, 10 prior P2s, and 6 re-audit catches fixed & independently re-verified)* | **Visual PDF Pages Checked:** `20` *(12 Layer 3 + 8 Week 10)* | **Compute / External Checks:** `15` *(10 Python + 5 third-party/JMP docs)*

---

## 1. Scorecard

| Dimension | Status | Notes |
|:----------|:------:|:------|
| **Manifest & Originals Sync** (Layer 1) | `PASS` | All 61 originals matched by SHA-256 (`UP_TO_DATE: true`, `NEW=0, MODIFIED=0, REMOVED=0`); Week 10 + Dec 7–12 exam posts condensed; `IntroJMP_THI_Oct26.jrn` reclassified to `tier1` |
| **Recall / Completeness** (`Originals → Study`) | `PASS` | Full coverage of Weeks 1–10 (`01`–`10`), `IntroJMP_THI_Oct26.jrn`, `WorldTradeCenter.pdf`, `FENSTER.docx`, and targeted `BuchNeuauflage.pdf` lookups confirmed by 4 fresh-eyes re-auditors |
| **Precision / Scope Adherence** (`Study → Originals`) | `PASS` | All 5 prior `FACTUAL_ERROR` blockers fixed; 0 homework answer leaks across all 10 chapters; 0 out-of-week scope creep; 0 regressions confirmed on re-audit |
| **Math, Code & Objective Truth** (Visual + Layer 3) | `PASS` | 20 PDF pages visually inspected + 15 Python & third-party/JMP checks; all 3 verified `BuchNeuauflage.pdf` textbook errata documented via `> [!CAUTION]` callouts |
| **Citations, Links & Obsidian Render** (Layer 1) | `PASS` | `static_audit.py` = `PASS (P0=0, P1=0, P2=0)`; strict `yaml.safe_load` = `0` errors across all 10 chapters; `0` table-math pipe errors (`\lvert...\rvert`); `0` `file://` URLs; `0` `<details>` tags |
| **Course-Sum Rollups** (`overview`, `glossary`, capstone, deadlines) | `PASS` | `overview.md`, `jmp_clickpaths.md`, `10_*.md`, `DEADLINES.md`, and `AGENTS.md` §5 100% aligned with 11.12.2026 official exam schedule & Dec 18 Gruppe 3 JMP exam; `glossary.md` = 125 alphabetical entries covering 100% of Ch. 01–10 Sec. 7 terms |

---

## 2. Findings

### P0 — Blockers (All Resolved)

| ID | Category | Study Location | Original Evidence | Defect & Fix Applied | Status |
|:---|:---------|:---------------|:------------------|:---------------------|:------:|
| P0-1 | `FACTUAL_ERROR` | [05_normal_distribution_clt_and_confidence_intervals.md](05_normal_distribution_clt_and_confidence_intervals.md) | [Kap. 4.pdf](../../../originals/sem1/STA_DS/Woche%205%EF%BC%9A%20Normalverteilung%20und%20Konfidenzintervalle/Statistik%20Normalverteilung%20und%20Fehlerbalken%20%28Kap.%204%29.pdf#page=15) | Rewrote QQ-plot shapes consistently for JMP's horizontal layout (`X = Data, Y = Normal Quantile`): heavy tails (`t-dist`: left above, steep middle, right below) & light tails (`uniform`: left below, flatter middle, right above). | Fixed |
| P0-2 | `FACTUAL_ERROR` | [08_statistical_studies_and_imrad.md](08_statistical_studies_and_imrad.md), [jmp_clickpaths.md](jmp_clickpaths.md) | [Aufbau statistischer Studien.pdf](../../../originals/sem1/STA_DS/Woche%208%EF%BC%9A%20Statistische%20Studien/Statistik%20Aufbau%20statistischer%20Studien.pdf#page=6), [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=220) | Replaced retired `DOE > Design Diagnostics > Sample Size and Power` with JMP 19's **`DOE > Sample Size Explorers > Power > Power for One Sample Mean / Two Independent Sample Means`**. | Fixed |
| P0-3 | `FACTUAL_ERROR` | [09_proportion_and_variance_tests.md](09_proportion_and_variance_tests.md) | [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=286) | Corrected JMP's `Two Sample Test for Proportions` description to **`Korrekturfaktor` / Adjusted Wald Test (Agresti–Caffo)**. | Fixed |
| P0-4 | `FACTUAL_ERROR` | [04_graphical_representations_and_correlation.md](04_graphical_representations_and_correlation.md), [glossary.md](glossary.md) | [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=116) | Corrected Parallel Plot crossing lines to signal **weak or negative** correlation (matching Book p. 110 & `SpanishWines.jmp` $r = +0.4168$). | Fixed |
| P0-5 | `FACTUAL_ERROR` | [04_graphical_representations_and_correlation.md](04_graphical_representations_and_correlation.md), [jmp_clickpaths.md](jmp_clickpaths.md) | [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=79), [p. 117](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=117) | Fixed Graph Builder click-paths: *Stabdiagramm* (`Bar > Bar Style: Needle`), *Dot Plot* (`X` only + `Jitter Side: Positive`), *Parallel Plot* (all vars on `X` + `Shift-Click ▼ Graph Builder > Parallel Axis Merging > Never`). | Fixed |
| P0-6 | `BROKEN_EXAM_RULE` | [overview.md](overview.md), [DEADLINES.md](../../DEADLINES.md) | `AGENTS.md` §5, `PrfgTermine_DS-B_WS2026.pdf`, `Sie sind in Gruppe 3...md` | Synced 11.12.2026 official exam schedule (`STA_DS` Mon 01.02.2027 13:00 `G204`, `None (keine)` aids; `STAPRA_DS` official Mon 25.01.2027 15:30 `G203`, `None`) + Gruppe 3 JMP exam (Fri 18.12.2026, 13:15 `K013`) + Mon 14.12. 14:00 mock round. | Fixed |
| P0-7 | `UNCONDENSED_OR_STALE` | [.manifest.json](.manifest.json), [01_jmp_introduction.md](01_jmp_introduction.md), [jmp_clickpaths.md](jmp_clickpaths.md) | `Woche 1： JMP kennenlernen/IntroJMP_THI_Oct26.jrn` | Reclassified from `skip` to `tier1` in `.manifest.json` and condensed 5 concepts, 10-step workflow, JMP 19 shortcuts (`Ctrl+K`, `Alt/Ctrl+Hotspot`, `Select Matching Cells`, `Standardize Attributes`, `(Local) Data Filter`), and case studies into Ch. 01 & `jmp_clickpaths.md`. | Fixed |
| P0-8 | `UNCONDENSED_OR_STALE` | [10_nonparametric_and_equivalence_tests.md](10_nonparametric_and_equivalence_tests.md), [.manifest.json](.manifest.json) | `Woche 10.../Nichtparametrische Tests und Äquivalenztests.pdf` (18p) | Condensed into Chapter 10 (with 6 visually verified slide pages + full Layer 2 fresh-eyes audit = `PASS`). | Fixed |
| P0-9 | `UNCONDENSED_OR_STALE` | [10_nonparametric_and_equivalence_tests.md](10_nonparametric_and_equivalence_tests.md), [.manifest.json](.manifest.json) | `Woche 10.../blatt09.pdf` (2p) | Condensed into Chapter 10 Exercise Roadmap (0 solutions leaked) & `jmp_clickpaths.md` Sec. E. | Fixed |
| P0-10 | `UNCONDENSED_OR_STALE` | [overview.md](overview.md), [DEADLINES.md](../../DEADLINES.md), [.manifest.json](.manifest.json) | `Allgemeines/Sie sind in Gruppe 3. Ihre Prüfung： Freitag, 18.12... (Kopie).md` | Recorded Gruppe 3 Fri 18.12.2026 13:15 `K013` (arrive 13:05) across `overview.md`, `jmp_clickpaths.md`, `DEADLINES.md`, and `.manifest.json`. | Fixed |
| P0-11 | `UNCONDENSED_OR_STALE` | [overview.md](overview.md), [10_nonparametric_and_equivalence_tests.md](10_nonparametric_and_equivalence_tests.md), [DEADLINES.md](../../DEADLINES.md) | `[155670] David Meintrup.md` | Recorded Week 10 exclusion from Dec 18 JMP practical exam + Mon 14.12.2026 14:00 *Proberunde*. | Fixed |
| P0-12 | `UNCONDENSED_OR_STALE` | [overview.md](overview.md), [jmp_clickpaths.md](jmp_clickpaths.md), [.manifest.json](.manifest.json) | `Praktische Prüfung JMP Proberunde/.../Assignment intro.md` | Documented `<Nachname>.jmp` upload naming rule across Ch. 01, `overview.md`, and `jmp_clickpaths.md`. | Fixed |
| P0-13 | `UNCONDENSED_OR_STALE` | [overview.md](overview.md), [.manifest.json](.manifest.json) | `[155576] David Meintrup.md` | Registered Dec 7 Vernissage logistics notice in `.manifest.json` & `overview.md`. | Fixed |

### P1 — Major Defects (All Resolved)

| ID | Category | Study Location | Original Evidence | Defect & Fix Applied | Status |
|:---|:---------|:---------------|:------------------|:---------------------|:------:|
| P1-1 | `TEMPLATE_OR_RENDER_BUG` | `01_*.md` … `10_*.md` | Layer 1 `static_audit.py` + `yaml.safe_load` | Added strictly valid Obsidian YAML frontmatter (with quoted `german_title: "Woche X: ..."`) across all 10 chapters (`0` YAML errors). | Fixed |
| P1-2 | `TEMPLATE_OR_RENDER_BUG` | `01_*.md` … `10_*.md`, [glossary.md](glossary.md), [jmp_clickpaths.md](jmp_clickpaths.md) | Layer 1 `static_audit.py` + Re-Audit | Converted all Section 6 Q&As to foldable `> [!question]-` callouts (0 `<details>`) and replaced all raw `|` inside table-cell math with `\lvert` / `\rvert` (`0` broken table rows). | Fixed |
| P1-3 | `CITATION_MISMATCH` | [glossary.md](glossary.md), [overview.md](overview.md) | Layer 1 `static_audit.py` | Replaced all 120 `file://` URLs with portable Obsidian relative Markdown links. | Fixed |
| P1-4 | `UNCONDENSED_OR_STALE` | [.manifest.json](.manifest.json) | `Studierende.jmp` | Synced new Week 10 dataset via `update_manifest.py` (`NEW_SKIP=0`). | Fixed |
| P1-5 | `POLICY_VIOLATION` | [01_jmp_introduction.md](01_jmp_introduction.md) | `StaPra_Blatt01.pdf` A1d | Removed A1d formula interpretation answer; kept Formula Editor workflow only. | Fixed |
| P1-6 | `POLICY_VIOLATION` | [02_foundations_scales_and_data_collection.md](02_foundations_scales_and_data_collection.md), [jmp_clickpaths.md](jmp_clickpaths.md) | `blatt01.pdf`, `blatt02.pdf` | Purged all `blatt01` A7a/A8/A9e and `blatt02` A1e/A2e leaks (incl. A2e `Select Where` hint); replaced with `BuchNeuauflage.pdf` worked examples (`DAX-Konzerne`, `10 Klassen`, `CustomerData.xlsx`). | Fixed |
| P1-7 | `POLICY_VIOLATION` | [03_summary_statistics.md](03_summary_statistics.md) | `blatt03.pdf` A3/A6b/A7/A10/A12c | Purged all homework leaks; replaced with textbook worked examples (`DAX`, Ex. 2.1.8, 2.1.12, 2.2.2, 2.3.1, `+1000`, Ex. 2.4.1). | Fixed |
| P1-8 | `POLICY_VIOLATION` | [06_hypothesis_testing_foundations.md](06_hypothesis_testing_foundations.md) | `blatt06.pdf` A2b–c, A3b | Rewrote Self-Check Q3 ($z=2.20$ slide example) & Q4 (synthetic $n=12, \mu_0=100, \sigma=10$); 0 homework answers leaked. | Fixed |
| P1-9 | `POLICY_VIOLATION` | [07_t_tests.md](07_t_tests.md) | `blatt07.pdf` A1a–f, A4a, A5b, A6b, A7c | Purged all `blatt07` answers; replaced with verified textbook prototypes (`ExamResults.jmp`, `ActiveComponent.jmp`, `SpanishWines.jmp`) & synthetic Self-Checks. | Fixed |
| P1-10 | `POLICY_VIOLATION` | [09_proportion_and_variance_tests.md](09_proportion_and_variance_tests.md) | `blatt08.pdf` A2b–c, A3b–c | Purged verbatim `blatt08` answers; replaced with verified synthetic values ($B(100,0.03)$, $\sigma_0=3.0$) & textbook `LateArrival.jmp`. | Fixed |
| P1-11 | `SOURCE_ERRATUM` | [09_proportion_and_variance_tests.md](09_proportion_and_variance_tests.md) | [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=230), [p. 235](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=235) | Added `> [!CAUTION] Textbook Errata` callout documenting Book p. 224 (`2·P(Z^2 > z^2)` / `2·P(\chi_1 > z^2)` factor-of-2 & missing-square errors) and Book p. 229 (`p_s` typo for `p_l`). | Fixed |
| P1-12 | `SOURCE_ERRATUM` | [07_t_tests.md](07_t_tests.md) | [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=273) | Added `> [!CAUTION] Textbook Erratum` callout documenting Book p. 267 paired $t$-test box typo (`\mu_0` instead of `0`). | Fixed |
| P1-13 | `SOURCE_ERRATUM` | [02_foundations_scales_and_data_collection.md](02_foundations_scales_and_data_collection.md) | [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=27) | Added `> [!CAUTION] Textbook Erratum` callout documenting Book p. 21 Ex. 1.4.2 quota vs. stratified random sampling contradiction. | Fixed |
| P1-14 | `CITATION_MISMATCH` | [overview.md](overview.md), [04](04_graphical_representations_and_correlation.md), [05](05_normal_distribution_clt_and_confidence_intervals.md) | `BuchMeintrupData.zip` | Pointed `Sauerstoff.jmp` accurately to `BuchMeintrupData.zip` and removed `Fitness.jmp` conflation. | Fixed |
| P1-15 | `CITATION_MISMATCH` | [07_t_tests.md](07_t_tests.md) | `BuchNeuauflage.pdf` Book p. 272 (PDF p. 278) | Separated `ActiveComponent.jmp` ($p=50.86\%$ erroneous independent test) cleanly from `Job_satisfaction.jmp`. | Fixed |
| P1-16 | `CITATION_MISMATCH` | [02](02_foundations_scales_and_data_collection.md), [04](04_graphical_representations_and_correlation.md), [06](06_hypothesis_testing_foundations.md), [09](09_proportion_and_variance_tests.md) | `JMP_Tabelle_zu_z-Test.jmp`, `BuchNeuauflage.pdf` | Fixed `blatt06` A3 partial solution status, Ch. 02/04/09 example & page citations (incl. Sec. 6.2.4 Book pp. 274 & 276). | Fixed |
| P1-17 | `CROSS_CHAPTER_DRIFT` | [jmp_clickpaths.md](jmp_clickpaths.md), [09](09_proportion_and_variance_tests.md) | Weeks 6–9 test matrix | Relabeled cleanly as **8 Parametric Hypothesis Tests (Weeks 6–9)** numbered `1`–`8`. | Fixed |
| P1-18 | `SCOPE_CREEP_MINOR` | [07_t_tests.md](07_t_tests.md), [glossary.md](glossary.md) | `blatt07.pdf`, Week 10 | Removed ungrounded exam-weight claim and moved `Wilcoxon` cleanly to Chapter 10. | Fixed |
| P1-19 | `SCOPE_CREEP_MINOR` | [01](01_jmp_introduction.md), [02](02_foundations_scales_and_data_collection.md) | `Buch` Sec. 1.1–1.3, `StaPra_Blatt01.pdf` | Trimmed out-of-week concepts (`interval-like scale`, `1/sqrt(n)`, `$z$-scores` / 1-sample tests in Week 1). | Fixed |
| P1-20 | `SCOPE_CREEP_MINOR` | [09_proportion_and_variance_tests.md](09_proportion_and_variance_tests.md), [jmp_clickpaths.md](jmp_clickpaths.md), [glossary.md](glossary.md) | `Buch` Sec. 6.2.4–6.2.5 | Removed ungrounded Levene robustness ranking and fixed 2-sample proportion condition to observed counts $n_i\hat{\pi}_i \le 5$ or $n_i(1-\hat{\pi}_i) \le 5$. | Fixed |
| P1-21 | `OMISSION_MINOR` | [01_jmp_introduction.md](01_jmp_introduction.md), [jmp_clickpaths.md](jmp_clickpaths.md) | `StaPra_Blatt01.pdf` A1e & JMP docs | Added explicit 2-pass `Color or Mark by Column` workflow (`Markers = None` then `Colors = None`). | Fixed |
| P1-22 | `OMISSION_MINOR` | [02_foundations_scales_and_data_collection.md](02_foundations_scales_and_data_collection.md), [glossary.md](glossary.md) | `Buch` Book pp. 9, 20, 23 | Added `Data Imputation`, disproportional strata oversampling, and all 7 missing Sec. 7 *Fachbegriffe*. | Fixed |
| P1-23 | `OMISSION_MINOR` | [03_summary_statistics.md](03_summary_statistics.md), [glossary.md](glossary.md) | `blatt03.pdf`, `Buch` Kap. 2 | Added frequency formulas, grouped mean + JMP `Freq`, and 4 missing Sec. 7 *Fachbegriffe*. | Fixed |
| P1-24 | `OMISSION_MINOR` | [04_graphical_representations_and_correlation.md](04_graphical_representations_and_correlation.md), [glossary.md](glossary.md) | `Buch` Kap. 3 | Added Quantile Boxplot 10%/90%, Pie Chart & weaknesses, $\sqrt{n}$ bins, Pareto 80/20, bar/choropleth pitfalls, `Variability Gauge` options, and 5 missing Sec. 7 terms. | Fixed |
| P1-25 | `OMISSION_MINOR` | [05](05_normal_distribution_clt_and_confidence_intervals.md), [06](06_hypothesis_testing_foundations.md), [07](07_t_tests.md), [glossary.md](glossary.md) | `Kap. 4` p. 12, `Kap. 5` p. 8, `blatt07.pdf` p. 1 | Added `± 1·SE` vs. `± 95%-KI` distinction (`05`), **`Kritischer Wert`** inline & Sec. 7 (`06`), and `blatt07` mandatory 4-step / 1-sentence protocol (`07`). | Fixed |
| P1-26 | `OMISSION_MINOR` | [09](09_proportion_and_variance_tests.md), [jmp_clickpaths.md](jmp_clickpaths.md), [overview.md](overview.md) | `blatt08.pdf`, `Buch` pp. 224–229, 276 | Added 1-sample SD $p=2\min(p_r,p_l)$ + 3-$p$-value map, 1-sample $\chi^2$ equivalence, $F\to$ Pooled/Welch rule, `By`+`Ctrl`-click normality, `Fit Line`, `(for n <= 50)`, `counts <= 5`, and Vernissage/`STA_HUBER` pointers. | Fixed |

### P2 — Advisories (10 Prior Polished · 1 Minor Open)

- **P2-1 through P2-10 (All `Fixed`):** Applied across Chapters `01`–`09`, `jmp_clickpaths.md`, `glossary.md` (125 entries, DIN 5007-1 alphabetical order verified with `0` errors), and `CONDENSE_LOG.md`, plus `01`–`03` nested-bold & `10` table-header polish from the fresh-eyes re-audit.
- **P2-11 (`CLARITY_OR_80_20` — `Open`, non-blocking) — [04](04_graphical_representations_and_correlation.md), [05](05_normal_distribution_clt_and_confidence_intervals.md), [06](06_hypothesis_testing_foundations.md):** A few Section 7 *Fachbegriffe* (`Klassenbreite` in Ch. 04; `Standardnormalverteilung` in Ch. 05; `Praktische Relevanz`, `Signifikanzniveau`, `Statistisch signifikant` in Ch. 06) appear in English in Sections 1–3 rather than also carrying their German parenthetical inline.

---

## 3. Bidirectional Coverage Matrix (`Originals ↔ Study`)

| Original Source (`originals/sem1/STA_DS/`) | Tier | Target Study File(s) | Hash Sync | Visual Pages Verified | Recall / Precision Verdict |
|:-------------------------------------------|:----:|:---------------------|:---------:|:---------------------:|:--------------------------:|
| `Allgemeines/_Statistik_Lehrendendetails.pdf` (4p) + 22 `.md` announcements (incl. Dec 7–12 exam posts) | Tier 1 | [overview.md](overview.md), [DEADLINES.md](../../DEADLINES.md), Ch. 01, 03, 07, 08, 10 | OK | — | `PASS` |
| `Woche 1.../StaPra_Blatt01.pdf` (1p), `IntroJMP_THI_Oct26.jrn`, `JMP lernen*.md` | Tier 1 | [01_jmp_introduction.md](01_jmp_introduction.md), [jmp_clickpaths.md](jmp_clickpaths.md) | OK | p. 1 | `PASS` |
| `Woche 2.../blatt01.pdf` (4p), `blatt02.pdf` (2p), `FENSTER.docx` | Tier 1 | [02_foundations_scales_and_data_collection.md](02_foundations_scales_and_data_collection.md), [jmp_clickpaths.md](jmp_clickpaths.md) | OK | — | `PASS` |
| `Woche 3.../blatt03.pdf` (3p), `blatt04.pdf` (2p) | Tier 1 | [03_summary_statistics.md](03_summary_statistics.md), [jmp_clickpaths.md](jmp_clickpaths.md) | OK | — | `PASS` |
| `Woche 4.../AL_Europa.jmp` (+ `blatt05.pdf` A3a–b) | Skip / Tier 1 | [04_graphical_representations_and_correlation.md](04_graphical_representations_and_correlation.md), [jmp_clickpaths.md](jmp_clickpaths.md) | OK | — | `PASS` |
| `Woche 5.../Statistik Normalverteilung und Fehlerbalken (Kap. 4).pdf` (16p), `blatt05.pdf` (1p) | Tier 1 | [05_normal_distribution_clt_and_confidence_intervals.md](05_normal_distribution_clt_and_confidence_intervals.md) | OK | pp. 14, 15 | `PASS` |
| `Woche 6.../Statistik Grundlagen der Hypothesentests (Kap. 5).pdf` (14p), `blatt06.pdf` (1p) | Tier 1 | [06_hypothesis_testing_foundations.md](06_hypothesis_testing_foundations.md) | OK | — | `PASS` |
| `Woche 7.../blatt07.pdf` (2p) | Tier 1 | [07_t_tests.md](07_t_tests.md), [jmp_clickpaths.md](jmp_clickpaths.md) | OK | — | `PASS` |
| `Woche 8.../Statistik Aufbau statistischer Studien.pdf` (12p), `FallstudieRaucher.pdf` (2p), `Streaming.pdf` (2p) | Tier 1 | [08_statistical_studies_and_imrad.md](08_statistical_studies_and_imrad.md) | OK | — *(rendered in condense)* | `PASS` |
| `Woche 9.../blatt08.pdf` (2p), `WorldTradeCenter.pdf` (3p) | Tier 1 | [09_proportion_and_variance_tests.md](09_proportion_and_variance_tests.md), [jmp_clickpaths.md](jmp_clickpaths.md) | OK | — | `PASS` |
| `Woche 10.../Nichtparametrische Tests und Äquivalenztests.pdf` (18p), `blatt09.pdf` (2p), `Studierende.jmp` | Tier 1 / Skip | [10_nonparametric_and_equivalence_tests.md](10_nonparametric_and_equivalence_tests.md), [jmp_clickpaths.md](jmp_clickpaths.md) | OK | Slides pp. 5, 6, 9, 13, 14, 15 + `blatt09` pp. 1–2 | `PASS` |
| `Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (330p) | Tier 3 (`lookup_only`) | Targeted lookups in Ch. 01–04, 07, 09, 10 | OK | PDF pp. 18, 50, 56, 230, 235, 236, 273, 280, 286 | `PASS` (3 `SOURCE_ERRATUM` flagged; Abb. 1.3.1 cleared) |
| 18 remaining `.jmp`/`.xlsx`/`.xls`/`.zip`/stub files | Skip | Indexed in Roadmaps & `overview.md` | OK | — | `PASS` |

---

## 4. Computational & Third-Party Truth Ledger (Layer 3)

| Check ID | Claim Audited | Method (Python / Third Source) | Authoritative Reference / Result | Ruling |
|:---------|:--------------|:-------------------------------|:---------------------------------|:-------|
| C-1 | `BuchNeuauflage.pdf` book p. 224 (PDF p. 230): `p = 2·P(Z^2 > z^2)` & `2·P(\chi_1 > z^2)` | Python + visual PNG (`BuchNeuauflage-230.png`) | At $z=0.5$, $P(Z^2>0.25)=0.6171$, book yields $1.2342 > 1$; exact identity is $p = P(\chi_1^2 > z^2) = 2\cdot P(Z > \lvert z \rvert)$ | `SOURCE_ERRATUM` (documented in Ch. 09) |
| C-2 | `BuchNeuauflage.pdf` book p. 229 (PDF p. 235): `p = 2·min(p_r, p_s)` | Visual PNG (`BuchNeuauflage-235.png`) | Subscript typo `p_s` instead of previously defined `p_l` | `SOURCE_ERRATUM` (documented in Ch. 09) |
| C-3 | `BuchNeuauflage.pdf` book p. 267 (PDF p. 273): paired $t$-test `t = (\bar{d}-\mu_0)/(s/\sqrt{n})` | Visual PNG (`BuchNeuauflage-273.png`) | Copy-paste typo `\mu_0` instead of `0` in summary box (Book p. 269 & `blatt07` correct) | `SOURCE_ERRATUM` (documented in Ch. 07) |
| C-4 | `BuchNeuauflage.pdf` book p. 12 (PDF p. 18, Abb. 1.3.1): `pdftotext` read `"ungeordnete Kategorien"` under Ordinalskala | Visual PNG (`BuchNeuauflage-018.png`) | Visually reads **`geordnete Kategorien`** (gray patch hides `"un"` from PDF text layer) | `CLEARED (FALSE POSITIVE)` |
| C-5 | `BuchNeuauflage.pdf` book p. 21 (PDF p. 27, Ex. 1.4.2): Quota sampling draws SRS inside cells | `search_web` (sampling methodology references) | SRS inside cells = proportional stratified random sampling (requires sampling frame); quota sampling is non-probability | `SOURCE_ERRATUM` (documented in Ch. 02) |
| C-6 | `05` QQ-plot curves (`Exp1`, `C-Exp1`, `t-dist`, `uniform`) | Visual PNG (`Kap_4-14.png`, `Kap_4-15.png`) + Python | JMP Horizontal layout uses X=Data, Y=Normal Quantile; fixed & re-verified on `05` L103–107 | `FIXED & CONFIRMED` |
| C-7 | `08` & `jmp_clickpaths.md`: JMP 19 Sample Size menu path | `search_web` (`jmp.com`) + `BuchNeuauflage.pdf` pp. 214–215 | Replaced retired menu with `DOE > Sample Size Explorers > Power > ...` | `FIXED & CONFIRMED` |
| C-8 | `09`: JMP `Two Sample Test for Proportions` method | Visual PNG (`BuchNeuauflage-286.png`) + `search_web` (`jmp.com`) | Corrected to **Adjusted Wald Test** (Agresti–Caffo) | `FIXED & CONFIRMED` |
| C-9 | `07`: `Job_satisfaction.jmp` vs. `ActiveComponent.jmp` independent $p$-value | Python exact Welch & paired $t$-test (`df=9`, `nu=17.9582`) | Paired 1-sided $p=0.00289$; indep Welch 1-sided $p=0.02319$ (2-sided $0.04638$) — separated cleanly from `ActiveComponent.jmp` ($p=50.86\%$) | `FIXED & CONFIRMED` |
| C-10 | `Kap. 5` p. 13 sample sizes ($\sigma=2, \alpha=5\%, \text{Power}=80\%$: $d=1\to n=34$, $d=2\to n=10$) | Python exact 2-sided non-central $t$ power quadrature | $d=1$: $n=33\to 0.7954$, **$n=34\to 0.8078$**; $d=2$: $n=9\to 0.7480$, **$n=10\to 0.8031$** | `CONFIRMED` |
| C-11 | `Kap. 6.4` p. 8 Music study realized power ($d=2, s=3.6, n=27/\text{grp}$ & $n\approx 90/\text{grp}$) | Python exact 2-sample non-central $t$ power quadrature | $n=27/\text{grp} \to 0.5174$ ($\approx 50\%$); Power 95% requires $n=86/\text{grp}$ ($\approx 90$) | `CONFIRMED` |
| C-12 | `Buch` p. 44 (Fig. 2.1.5) `TourDeFrance.jmp` 10% Trimmed Mean (`183` via `ceil`) | Visual PNG (`BuchNeuauflage-050.png`) + `search_web` (`jmp.com`) | JMP screenshot displays `10% Trimmed Mean: 183`, matching Meintrup's $k=\lceil 21\cdot 0.1\rceil=3$ | `CONFIRMED` |
| C-13 | `09` & `jmp_clickpaths.md`: JMP `Test Std Dev` & `Unequal Variances` labels | Visual PNG (`BuchNeuauflage-236.png`, `-280.png`) + `search_web` (`jmp.com`) | `Test Standard Deviation` shows `Min PValue`, `Prob < ChiSq`, `Prob > ChiSq`; `Unequal Variances` exact row label is **`F Test 2-sided`** | `CONFIRMED` |
| C-14 | `Buch` p. 111 `Shift-Click ▼ Graph Builder > Parallel Axis Merging > Never` + `LateArrival` $\chi^2=z^2$, `B(120, 0.02)`, WTC RR | `search_web` (`jmp.com`) + Python exact math | Shift+Red Triangle exposes `Parallel Axis Merging`; `LateArrival` $z=2.5234, z^2=6.3678$; WTC $\text{RR}=2.1919$ | `CONFIRMED` |
| C-15 | Week 10 Wilcoxon & TOST math + Ch. 09 synthetic binomial + Obsidian strict YAML & table-pipe integrity | Python exact math + `yaml.safe_load` + regex audit | `Citations.jmp` $z=-2.54601$; `Supermarkets.jmp` $t_1=-9.34, t_2=7.07$; `Resistance.jmp` $t_1=-2.129, t_2=1.741$; $B(100,0.03)$ $P(S\le 6)=0.9688$; `YAML_ERRORS=0`, `TABLE_MATH_PIPE_ERRORS=0` | `CONFIRMED` |

---

## 5. Audit History (Append-Only)

| Timestamp | Scope | Mode | Verdict | P0 / P1 / P2 (Before → After) | Summary |
|:----------|:------|:-----|:-------:|:-----------------------------:|:--------|
| `2026-12-12 08:55` | Full Course | Audit | `FAIL` | `13 / 26 / 10 → 13 / 26 / 10` | Initial full 5-layer audit (12 visual PDF pages, 14 Layer 3 checks); caught 5 factual/JMP defects, stale Dec 11/12 exam rules, 6 newly synced Moodle files (incl. Week 10 & Dec 18 Gruppe 3 JMP exam), 1 misclassified lecture `.jrn`, 6 homework-leak policy violations, 3 textbook errata, and 138 Obsidian static lint hits |
| `2026-12-12 09:20` | Full Course (Ch. 01–10 + Rollups) | Audit+Fix | `PASS` | `13 / 26 / 10 → 0 / 0 / 1` | Remediated all 13 P0, 26 P1, and 10 P2 defects (plus Week 10 incremental condense & `IntroJMP_THI_Oct26.jrn` Tier-1 reclassification), fixed 6 fresh-eyes re-audit catches (strict YAML quoting, table-cell `\lvert...\rvert` math pipes, `07` textbook prototypes & *Faustregel*, `09` Sec. 6.2.4 page range, residual `blatt02` A2e hint), and confirmed `PASS` across `static_audit.py` (`0/0/0`) and all 4 fresh-eyes re-auditors |
