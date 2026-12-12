---
name: verify
description: >-
  ONLY activate when the user explicitly invokes the `/verify` command syntax
  (e.g., `/verify STA_DS`, `/verify STA_DS 03`, `/verify STA_DS --fix`,
  `/verify --all`, or `/verify status`). Do NOT auto-trigger during casual
  discussion. Runs a bulletproof 5-layer verification audit comparing the full
  sum of condensed study material in study/sem<N>/<COURSE>/ against raw base
  materials in originals/sem<N>/<COURSE>/ and objective computational or
  third-party truth when needed.
---

# `/verify` — Bulletproof Coursework Verification & Accuracy Audit Skill

Audits condensed study material in `study/sem<N>/<COURSE>/` for **absolute adherence to base material** (zero missed exam topics, zero out-of-scope creep, zero formula/code/citation errors) using a 5-layer defense-in-depth V&V pipeline:
1. **Layer 1 — Deterministic Static Audit** (`scripts/static_audit.py`): SHA-256 sync, orphan/missing files, relative link & PDF `#page=N` bounds, YAML/template conformance, KaTeX/Mermaid/`pdftotext` artifacts, Python AST syntax, glossary/overview/capstone integrity, anti-homework-solution guard.
2. **Layer 2 — Fresh-Eyes Bidirectional Audit** (independent `research` subagents): Clean-context adversarial walk in **both** directions (`Originals → Study` recall + `Study → Originals` precision/anti-scope-creep) plus whole-course sum consistency.
3. **Layer 3 — Visual Math/Diagram Inspection & Objective Truth Backstop**: Coordinator renders flagged PDF pages to PNG (`render_pages.sh` + `read_file`), runs local Python numerical/symbolic/code checks, and queries authoritative third-party sources (`search_web`) when verifying suspect claims or lecturer slide errata.
4. **Layer 4 — Strict Severity Gate & Verdict**: Enforces `P0` / `P1` / `P2` taxonomy (`PASS` requires `0 P0` and `0 P1`).
5. **Layer 5 — Persistent Audit Trail & Optional Remediation Loop**: Writes `VERIFY_REPORT.md` + SHA-256 verification snapshot in `.manifest.json`; with `--fix`, surgically patches defects and **re-verifies** touched chapters until `PASS`.

---

## Invocation Syntax

| Command | Action |
|:--------|:-------|
| `/verify <COURSE>` | Full 5-layer audit of `<COURSE>` (default `sem1`). Read-only on chapter content; writes `VERIFY_REPORT.md` and `.manifest.json["verification"]`. |
| `/verify <COURSE> <chapter>` | Deep audit of one specific chapter (e.g., `/verify STA_DS 03` or `03_hypothesentests.md`) plus its mapped sources and rollup links. |
| `/verify <COURSE> --fix` | Full audit, then surgically fixes verified `P0`/`P1` defects (preserving `originals/` read-only), logs remediation in `CONDENSE_LOG.md`, and **re-verifies** touched chapters until `PASS`. |
| `/verify --all` | Audits the entire sum of all condensed courses under `sem1` (add `--sem semN` for other semesters); skips uncondensed courses with a clean `NOT_CONDENSED` status. |
| `/verify status` | Fast read-only deterministic check (`static_audit.py --all`) showing `PASS`/`FAIL` static health and `VERIFIED`/`STALE`/`UNVERIFIED`/`NOT_CONDENSED` deep-verify state across all courses; writes nothing. |

---

## Hard Rules

1. **Strict Manual Trigger:** Only run when explicitly invoked via `/verify ...`.
2. **`originals/` is strictly read-only.** Never modify, move, rename, or delete anything inside `originals/`.
3. **Read-Only on Study Chapters by Default:** Unless `--fix` is specified (or the user explicitly approves applying fixes after seeing the report), `/verify` ONLY writes `study/<sem>/<COURSE>/VERIFY_REPORT.md` and updates `.manifest.json["verification"]`.
4. **Base Material = Scope & Convention Authority; Third Sources = Correctness Backstop Only:** Read [references/audit-rubric.md](./references/audit-rubric.md) before every audit. Never use third-party web sources to add out-of-scope topics. Distinguish `FACTUAL_ERROR` vs. `CONVENTION_DIFFERENCE` vs. `SOURCE_ERRATUM`.
5. **Independent Fresh Eyes Mandatory:** Always delegate Layer 2 reading/auditing to fresh `research` subagents (clean context — never reuse a subagent that wrote the notes).
6. **Never Rubber-Stamp Math or Diagrams:** Visually inspect rendered PNGs (`render_pages.sh` → `read_file`) for every escalated `NEEDS_VISUAL_CHECK` page before issuing `PASS`.
7. **Zero-Tolerance Pass Gate:** Never claim `PASS` if any `P0` or `P1` remains unresolved (`record_verification.py` enforces this in code).

---

## 5-Layer Execution Procedure

### Stage 0 — Scope & Layer 1 Deterministic Static Audit
- For `/verify status`, run and report the output, then stop without writing anything:
  ```bash
  python3 /home/yannick/Coursework/.agents/skills/verify/scripts/static_audit.py --all --sem sem1
  ```
- For `/verify <COURSE>` (or `<COURSE> <chapter>`), run:
  ```bash
  python3 /home/yannick/Coursework/.agents/skills/verify/scripts/static_audit.py --course <COURSE> --sem sem1 [--chapter <chapter>] --json
  ```
- For `/verify --all`, run `static_audit.py --all --sem sem1 --json` and iterate Stages 1–5 over every course where `study_files_count > 0` (report courses with `status == "NOT_CONDENSED"` cleanly in the summary table).
- If a targeted `<COURSE>` has `status == "NOT_CONDENSED"`, stop and tell the user to run `/condense <COURSE>` first.
- Read [references/audit-rubric.md](./references/audit-rubric.md) and [references/subagent-prompt.md](./references/subagent-prompt.md), plus `study/<sem>/<COURSE>/.manifest.json`.

### Stage 1 — Layer 2 Fresh-Eyes Parallel Subagent Fan-Out
Spawn independent `research` subagents in parallel (do **not** poll — stop calling tools and wait for their messages):
1. **Per-Chapter Auditors** (Prompt A in [references/subagent-prompt.md](./references/subagent-prompt.md)):
   - Spawn one fresh `research` subagent per chapter (or batch at most 2 small chapters per subagent if a course has >8 chapters so context stays sharp and nothing gets skimmed).
   - Provide each subagent with the exact chapter path, all mapped `originals/` paths from `.manifest.json`, and the course's exam contract from `AGENTS.md` / `overview.md`.
2. **Course-Sum Auditor** (Prompt B in [references/subagent-prompt.md](./references/subagent-prompt.md)) — *run on full-course audits*:
   - Spawns in parallel to audit cross-chapter notation consistency, `overview.md`, `glossary.md`, the exam capstone (`jmp_clickpaths.md`, `exam_cookbook.md`, `cheatsheet_A4.md`, `formulas_and_methods.md`, `formulas_and_diagrams.md`), `study/DEADLINES.md`, Moodle announcements, and `.manifest.json` `tier3`/`skip` classifications.

### Stage 2 — Layer 3 Visual Verification & Objective Truth Backstop (Coordinator)
Once all Layer 2 subagents report back, consolidate every finding and process every escalation:
1. **Mandatory Visual Inspection (`NEEDS_VISUAL_CHECK`):**
   - For every escalated PDF page (plus any page tied to a suspected formula/diagram defect), render to PNG in scratch:
     ```bash
     /home/yannick/Coursework/.agents/skills/condense/scripts/render_pages.sh "<pdf_path>" <start_p> <end_p> "<Artifact Directory Path>/scratch/verify_renders/<COURSE>" 175
     ```
   - Inspect every rendered PNG with `read_file` and compare symbol-for-symbol against the condensed chapter's LaTeX/Mermaid.
2. **Computational Verification (Math / Stats / Code / Finance):**
   - For every `NEEDS_EXTERNAL_OR_COMPUTE_CHECK` item involving formulas, identities, statistical tests, binary/logic conversions, Python/NumPy/Pandas snippets, or BWL/VWL ratios, run a targeted read-only Python assertion script (`python3` or `study/sem1/PROPRA_DS/.venv/bin/python`) to verify numerically/symbolically.
3. **Authoritative Third-Party Verification (`search_web`):**
   - For any remaining suspect factual claim, tool/API behavior (Python/NumPy/Pandas/JMP), protocol/standard (OSI/IEEE-754/crypto), German *Fachbegriff* definition, or potential lecturer slide typo, query authoritative references via `search_web`.
   - Apply the **Discrepancy Ruling Matrix** in `audit-rubric.md` (`FACTUAL_ERROR` vs. `CONVENTION_DIFFERENCE` vs. `SOURCE_ERRATUM`) and log every check in the Third-Party Verification Ledger.

### Stage 3 — Deduplicate Findings & Compute Strict Verdict
1. Merge Layer 1 (static), Layer 2 (fresh-eyes bidirectional + course-sum), and Layer 3 (visual + compute + external) findings.
2. Drop any false positive disproven by visual inspection or Layer 3 computation (note why it was cleared).
3. Classify every confirmed finding strictly as `P0`, `P1`, or `P2`.
4. Determine verdict:
   - `PASS`: `P0 == 0` and `P1 == 0`
   - `PASS_WITH_WARNINGS`: `P0 == 0` and `1 <= P1 <= 2` (and zero `SOURCE_ERRATUM` or `POLICY_VIOLATION`)
   - `FAIL`: otherwise.

### Stage 4 — Remediation Loop (ONLY when `--fix` is passed)
If `--fix` was requested and `P0 + P1 > 0`:
1. Surgically patch every verified `P0` and `P1` defect in `study/<sem>/<COURSE>/` using `edit_file` (never touch `originals/`; never paste solved homework answers; for verified lecturer slide typos, add an explicit `> [!CAUTION] Slide Erratum` callout preserving both the slide citation and the verified correction).
2. If any `UNCONDENSED_OR_STALE` manifest issue was fixed, update `.manifest.json` via `/home/yannick/Coursework/.agents/skills/condense/scripts/update_manifest.py` and append a brief remediation entry to `CONDENSE_LOG.md`.
3. **Mandatory Re-Verification Pass:** Re-run `static_audit.py` AND re-audit every edited chapter with a fresh `research` subagent (plus visual check if math was edited) to prove zero regressions and recompute final `P0`/`P1`/`P2` counts. (Cap automatic fix loops at 2 passes; escalate any remaining ambiguity to the user.)

### Stage 5 — Write `VERIFY_REPORT.md`, Snapshot `.manifest.json` & Report
1. Write or update `study/<sem>/<COURSE>/VERIFY_REPORT.md` following [references/verify-report-template.md](./references/verify-report-template.md) (updating the top snapshot and **appending** a new row to Section 5 `Audit History`).
2. Record the authoritative SHA-256 verification state in `.manifest.json`:
   ```bash
   python3 /home/yannick/Coursework/.agents/skills/verify/scripts/record_verification.py \
     --course <COURSE> --sem sem1 --verdict <PASS|PASS_WITH_WARNINGS|FAIL> \
     --scope "<full_course|chapter>" --p0 <N> --p1 <N> --p2 <N> \
     --external-checks <N> --visual-pages <N> --notes "<1-line summary>"
   ```
3. Present a concise executive summary to the user with:
   - Overall verdict (`PASS` / `PASS_WITH_WARNINGS` / `FAIL`) and `P0 / P1 / P2` counts
   - Clickable link to `VERIFY_REPORT.md`
   - Every open `P0` / `P1` defect (or confirmation of fixes if `--fix` ran) and whether they want to run `/verify <COURSE> --fix` next.
