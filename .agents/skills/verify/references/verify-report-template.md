# Verification Report Template (`VERIFY_REPORT.md`)

Save to `study/<semN>/<COURSE>/VERIFY_REPORT.md`. Keep the top section as the **Latest Verification Snapshot** (updated each run) and keep the bottom **Audit History** section **append-only** (never delete prior run entries).

```markdown
---
course: <COURSE>
semester: <sem1>
type: verify_report
verdict: PASS # PASS | PASS_WITH_WARNINGS | FAIL
last_verified: <YYYY-MM-DD>
p0_blockers: 0
p1_majors: 0
p2_advisories: 0
tags:
  - <course_lowercase>
  - <sem1>
  - verification
---

# Verification Audit Report — <COURSE> (<semN>)

> **Verdict:** `<PASS | PASS_WITH_WARNINGS | FAIL>` | **Audited:** `<YYYY-MM-DD HH:MM>` | **Scope:** `<Full Course | Chapter NN>`
> **Defects Open:** `P0: <N>` · `P1: <N>` · `P2: <N>` | **Visual PDF Pages Checked:** `<N>` | **Compute / External Checks:** `<N>`

---

## 1. Scorecard

| Dimension | Status | Notes |
|:----------|:------:|:------|
| **Manifest & Originals Sync** (Layer 1) | `PASS / FAIL` | `<N>` sources matched by SHA-256; `<0>` uncondensed/stale |
| **Recall / Completeness** (`Originals → Study`) | `PASS / FAIL` | Every exam-relevant topic, formula, assumption, exercise & *Fachbegriff* accounted for |
| **Precision / Scope Adherence** (`Study → Originals`) | `PASS / FAIL` | Zero out-of-scope additions or hallucinated exam rules |
| **Math, Code & Objective Truth** (Visual + Layer 3) | `PASS / FAIL` | `<N>` flagged PDF pages visually inspected; `<N>` Python/external checks passed |
| **Citations, Links & Obsidian Render** (Layer 1) | `PASS / FAIL` | All relative paths, `#page=N` bounds, KaTeX, Mermaid & template checks clean |
| **Course-Sum Rollups** (`overview`, `glossary`, capstone, deadlines) | `PASS / FAIL` | Cross-chapter notation, glossary rollup, exam rules & capstone consistent |

---

## 2. Findings

### P0 — Blockers (Must Fix Before Studying)
*(Write `None.` if 0 blockers)*

| ID | Category | Study Location | Original Evidence | Defect & Required Fix | Status |
|:---|:---------|:---------------|:------------------|:----------------------|:------:|
| P0-1 | `FACTUAL_ERROR` | [03_topic.md](03_topic.md) L42 | [Source.pdf](../../../originals/<semN>/<COURSE>/Source.pdf#page=7) | ... | Open / Fixed |

### P1 — Major Defects
*(Write `None.` if 0 majors)*

| ID | Category | Study Location | Original Evidence | Defect & Required Fix | Status |
|:---|:---------|:---------------|:------------------|:----------------------|:------:|
| P1-1 | `SOURCE_ERRATUM` | [02_topic.md](02_topic.md) L88 | [Source.pdf](../../../originals/<semN>/<COURSE>/Source.pdf#page=12) | ... | Open / Fixed |

### P2 — Advisories (Optional Polish)
*(Write `None.` if 0 advisories)*

- **P2-1 (`CLARITY_OR_80_20`) — `<file>`:** ...

---

## 3. Bidirectional Coverage Matrix (`Originals ↔ Study`)

| Original Source (`originals/<semN>/<COURSE>/`) | Tier | Target Study File(s) | Hash Sync | Visual Pages Verified | Recall / Precision Verdict |
|:-----------------------------------------------|:----:|:---------------------|:---------:|:---------------------:|:--------------------------:|
| `<file1.pdf>` | Tier 1 | [01_topic.md](01_topic.md) | OK | pp. 4, 7, 11 | `PASS` |
| `<loesung1.pdf>` | Tier 2 | [01_topic.md](01_topic.md) | OK | — | `PASS` (traps & roadmap only) |
| `<book.pdf>` | Tier 3 | — (`lookup_only`) | OK | — | Verified Tier 3 |

---

## 4. Computational & Third-Party Truth Ledger (Layer 3)

*(Log every Python computation and external `search_web` verification performed, or state `No external escalations required — all claims verified directly against base material and visual renders.`)*

| Check ID | Claim Audited | Method (Python / Third Source) | Authoritative Reference / Result | Ruling |
|:---------|:--------------|:-------------------------------|:---------------------------------|:-------|
| C-1 | `<formula / code / fact>` | Python check / `search_web` | `<exact result or URL>` | `CONFIRMED` / `CONDENSER_ERROR` / `SOURCE_ERRATUM` / `CONVENTION_DIFFERENCE` |

---

## 5. Audit History (Append-Only)

| Timestamp | Scope | Mode | Verdict | P0 / P1 / P2 (Before → After) | Summary |
|:----------|:------|:-----|:-------:|:-----------------------------:|:--------|
| `<YYYY-MM-DD HH:MM>` | Full Course | Audit / Audit+Fix | `PASS` | `0 / 0 / 1 → 0 / 0 / 1` | Initial full 5-layer verification |
```
