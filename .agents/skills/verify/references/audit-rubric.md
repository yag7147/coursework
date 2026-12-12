# Adversarial Coursework Verification Rubric (V&V Specification)

This rubric defines the exact ground truth, traceability rules, third-party verification rules, and pass/fail gates for `/verify`. The single overriding goal is **absolute adherence to base course material** — zero missed exam-relevant content (*100% Recall*) and zero ungrounded out-of-scope content (*100% Precision*) — backed by objective mathematical/technical verification whenever correctness is in doubt.

---

## 1. Authority Hierarchy (Scope vs. Objective Truth)

Never confuse **what is in scope** with **what is objectively true**:

| Question | Governing Authority | Rule |
|:---------|:--------------------|:-----|
| **What topics, theorems, methods, tools, or exercises are in scope?** | `originals/<sem>/<COURSE>/` + `AGENTS.md` / SPO / MHB / Moodle announcements | **Absolute.** Never add topics, formulas, or methods from general knowledge or other universities. |
| **Which notation or convention is used on the exam?** | The lecturer's `tier1` slides/scripts in `originals/<sem>/<COURSE>/` | **Absolute.** E.g., $0 \in \mathbb{N}$ vs. $0 \notin \mathbb{N}$, sample variance denominator $n$ vs. $n-1$, one-sided vs. two-sided table conventions, exact German *Fachbegriffe*. |
| **Is a mathematical formula, statistical condition, code behavior, or technical fact objectively true?** | Objective Truth: local computational verification (Python) + authoritative third-party references (`search_web`: official Python/NumPy/Pandas/JMP docs, NIST/Wolfram/ISO/RFC, standard textbooks) | **Backstop only.** Used strictly to catch condenser errors and verify suspected lecturer slide typos — **never** to expand scope. |

### Discrepancy Ruling Matrix (Base Material vs. Objective Truth)

| Scenario | Classification | Severity | Required Action |
|:---------|:---------------|:--------:|:----------------|
| Original slide is correct; condensed chapter has wrong sign, index, condition, or definition | `FACTUAL_ERROR` | **P0** | Must fix condensed chapter to match the original exactly. |
| Original slide uses a legitimate alternative convention (e.g., $\frac{1}{n}$ vs $\frac{1}{n-1}$, $0 \in \mathbb{N}$) and condensed chapter used a different one | `FACTUAL_ERROR` | **P0** | Must fix condensed chapter to match the **lecturer's** convention (optionally add a 1-line warning about the alternative convention). |
| Original slide itself contains a verified objective typo/error (confirmed via Python computation or authoritative third source) and condensed chapter blindly copied it OR silently altered it without disclosure | `SOURCE_ERRATUM` | **P1** | Keep the exact slide citation AND add an explicit `> [!CAUTION] Slide Erratum` callout stating: (1) what the slide writes on p. X, (2) the objectively verified form, and (3) what to verify with the lecturer / watch for on the exam. |
| Condensed chapter includes a correct theorem/formula/library/tip that **never appeared** in `originals/` or MHB/SPO | `SCOPE_CREEP_HIGH` (or `MINOR`) | **P0 / P1** | Remove it (or trim to a single clearly labeled prerequisite sentence only if strictly required to understand an in-scope concept). |

---

## 2. Bidirectional Traceability Protocol

Every audited chapter and companion file is checked in **both** directions:

### Direction A — Recall Audit (`Originals → Study`: "Did we miss ANYTHING needed?")
For every `tier1` and `tier2` file mapped to the chapter (and across the entire course):
1. **Page-by-Page / Cell-by-Cell Walk:** Walk every page of every PDF (via `extract_pdf.py`) and every cell of every `.ipynb` (via `extract_ipynb.py`), plus every `.md` Moodle announcement/section summary.
2. **Mandatory Coverage Checklist:** Verify that every single exam-relevant item in the original appears accurately in `study/`:
   - All **definitions** and exact **German *Fachbegriffe*** (must appear both inline in Section 3 and in Section 7 + master `glossary.md`).
   - All **theorems, formulas, identities, and algorithms**, **including every assumption, domain restriction, and boundary condition** (e.g., $n \ge 30$, independence, known vs. unknown $\sigma$, $x > 0$, convergence radii, Big-O conditions).
   - All **diagrams, curves, plots, and decision trees** that convey exam-testable relationships (e.g., VWL supply/demand shifts, OSI encapsulation, CPU pipeline, JMP output interpretation).
   - All **tool procedures** (exact JMP menu click-paths, Python/NumPy/Pandas/Bash commands & gotchas taught in slides/notebooks).
   - All **exercise tasks** in problem sheets (`Blatt`, `Übung`, `Aufgabe`) accounted for in Section 5's Exercise Roadmap (without solving them!), and all **Tier 2** solutions checked for tested recipes/traps & `Solution Available?` accuracy.
   - All **announcements, scope cuts (*nicht klausurrelevant*), exam rules, allowed aids (*Hilfsmittel*), and deadlines** reflected in `overview.md` and `study/DEADLINES.md`.
3. **Permissible Omissions (NOT defects):** Course logistics banter, title/agenda slides, duplicate motivational anecdotes, redundant intermediate arithmetic steps of a long lecture example (unless the method itself is unique), and explicit lecturer statements marking a slide *nicht klausurrelevant* (though noting *"Excluded from exam per Slide X"* in Section 2/4 is best practice).
4. **Tier Misclassification Sanity Check (Course-Sum Level):** Inspect the list of `tier3` and `skip` files in `.manifest.json` to confirm no actual exam-relevant lecture slide, formula sheet, or exercise PDF was accidentally classified as `skip` or `tier3`.

### Direction B — Precision Audit (`Study → Originals`: "Did we sneak ANYTHING out of scope?")
Walk every heading, formula, bullet, table row, diagram, code snippet, and self-check Q&A in the condensed chapter:
1. **Provenance Grounding:** Every substantive claim must trace to a specific source file + page/cell in `originals/<sem>/<COURSE>/` (or `AGENTS.md` / SPO / MHB for exam metadata).
2. **Anti-Hallucination & Anti-Scope-Creep Filter:**
   - **Flag as `SCOPE_CREEP_HIGH` (P0):** Introducing an entire theorem, test, distribution, algorithm, library function, BWL ratio, or VWL model not taught in `originals/` (e.g., adding Mann-Whitney U, Welch's t-test, Jordan normal form, `scipy.optimize`, or extra accounting ratios not in the lecturer's slides).
   - **Flag as `SCOPE_CREEP_MINOR` (P1):** Adding ungrounded exam-weight predictions (*"frequently asked on exams"* when the lecturer never said that), extra edge-case formulas not in slides, or unmentioned CLI flags/JMP options.
   - **Allowed (NOT scope creep):** Plain-English intuition sentences directly explaining an in-scope concept, structural synthesis (tables/flowcharts organizing in-scope items), and explicitly labeled `> [!CAUTION] Slide Erratum` callouts.

---

## 3. Mandatory Visual Verification Rule (Math, Tables & Diagrams)

`pdftotext` silently drops superscripts, bars (`\bar{x}`), hats (`\hat{p}`), roots, matrix brackets, fractions, inequality directions, and axis labels.

Therefore, during `/verify`:
- **Never trust `pdftotext` alone** on any page that:
  1. Appears in `VISUAL_REVIEW_PAGES` from `extract_pdf.py` AND contains a formula, table, proof, distribution, plot, or diagram referenced in the chapter, OR
  2. Contains a suspected `FACTUAL_ERROR` or `SOURCE_ERRATUM`.
- Render those exact pages to PNG using `/home/yannick/Coursework/.agents/skills/condense/scripts/render_pages.sh` into `<Artifact Directory Path>/scratch/verify_renders/<COURSE>/` and inspect them directly with `read_file`.
- Compare **character-for-character**: signs (`+`/`-`), strict vs. non-strict inequalities (`<` vs `\le`), subscripts/superscripts, hats/bars/tildes, summation limits, denominators ($n$ vs $n-1$), and arrow directions in diagrams.

---

## 4. Computational & Third-Party Truth Verification (Layer 3)

Run Layer 3 checks **targetedly** whenever any of the following triggers fire:
1. Any non-trivial formula, derivative, integral, series rule, complex-number identity, or ODE solution in `MA1_DS`.
2. Any test statistic, degrees of freedom, confidence interval, distribution parameter, or probability identity in `STA_DS`.
3. Any Python/NumPy/Pandas/SQL/Bash behavior, IEEE-754 / two's-complement / base conversion, Boolean logic identity, OSI/TCP-IP protocol fact, or cryptographic property in `INF1_DS` / `PROPRA_DS`.
4. Any financial/accounting ratio (e.g., *Kapitalwert*, *Rentabilität*, *Break-Even*) or macroeconomic identity in `BWLVWL_DS`.
5. Any suspected typo or ambiguity in the lecturer's original slide (`SOURCE_ERRATUM` candidate).

### How to Execute Layer 3
- **Computational check (preferred for math/stats/CS/finance):** Run a small read-only Python verification script in the sandbox (`python3` or `study/sem1/PROPRA_DS/.venv/bin/python` if NumPy/Pandas is needed):
  - Math: spot-check identities, derivatives/integrals numerically via finite differences / Simpson's rule, complex arithmetic, matrix/algebraic identities.
  - Stats: verify variance/CI/test-statistic formulas on concrete synthetic datasets and compare against known exact values.
  - CS/Python: run binary/hex/two's-complement conversions, Boolean truth tables, and dry-run representative non-destructive Python/NumPy/Pandas expressions.
  - Finance/BWL: verify ratio and NPV formulas on concrete numbers.
- **External web check (`search_web`):** Use authoritative primary sources only (official Python/NumPy/Pandas/JMP documentation, RFC/ISO/IEEE standards, NIST/Wolfram MathWorld, Gabler Wirtschaftslexikon for German BWL/VWL *Fachbegriffe*). Log every query, authoritative URL, and ruling in the **Third-Party Verification Ledger** of `VERIFY_REPORT.md`.

---

## 5. Severity Taxonomy & Pass/Fail Gate

### Severity Levels

| Severity | Categories | Meaning |
|:---------|:-----------|:--------|
| **P0 — BLOCKER** | `FACTUAL_ERROR`, `CRITICAL_OMISSION`, `SCOPE_CREEP_HIGH`, `UNCONDENSED_OR_STALE`, `BROKEN_EXAM_RULE` | **Must be fixed before studying.** Directly risks learning something wrong, missing exam material, or wasting time on out-of-scope topics. |
| **P1 — MAJOR** | `OMISSION_MINOR`, `SCOPE_CREEP_MINOR`, `CITATION_MISMATCH`, `SOURCE_ERRATUM`, `CROSS_CHAPTER_DRIFT`, `TEMPLATE_OR_RENDER_BUG`, `POLICY_VIOLATION` | **Should be fixed.** Compromises trust, traceability, cross-chapter consistency, Obsidian usability, or academic-integrity rules. |
| **P2 — ADVISORY** | `CLARITY_OR_80_20` | **Optional polish.** Does not block a `PASS`. |

### Strict Verdict Rules (Enforced by `record_verification.py`)
- **`PASS`**: `P0 == 0` **AND** `P1 == 0`.
- **`PASS_WITH_WARNINGS`**: `P0 == 0` **AND** `1 <= P1 <= 2` (ONLY if none of the P1s are `SOURCE_ERRATUM` or `POLICY_VIOLATION`, and every P1 is explicitly documented in `VERIFY_REPORT.md`).
- **`FAIL`**: `P0 >= 1` **OR** `P1 >= 3` **OR** any unresolved `SOURCE_ERRATUM` / `POLICY_VIOLATION`.
