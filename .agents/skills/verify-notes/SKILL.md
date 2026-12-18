---
name: verify-notes
description: >-
  Run a comprehensive three-layer verification on study notes in study/<COURSE>/:
  (1) formatting, placement, links, and source mapping; (2) rigorous factual
  accuracy against raw materials in originals/; and (3) readability, pedagogy,
  recall-question difficulty, and tone ("vibes"). Use whenever the user asks to
  verify, audit, check, or review study notes.
---

# Study Notes Verifier

Audits one note, a course, or the entire `study/` vault across three distinct layers. By default, this skill is **read-only and diagnostic**—it reports findings clearly and only edits notes if the user asks to verify *and fix*.

Reference [format-spec.md](../study-notes/references/format-spec.md) and [study-notes/SKILL.md](../study-notes/SKILL.md) as the baseline specification.

---

## Scope & Execution Mode

- **1–2 notes:** Run all three layers sequentially in the current conversation.
- **3+ notes (or a full course):** Run Layer 1 mechanical checks across the batch first, then fan out **3–5 parallel `research` subagents** (one per note) to execute Layer 2 (re-reading `originals/`) and Layer 3 with a fresh context window, and aggregate their findings into one report.

---

## Layer 1: Formatting, Sources & Placement (Mechanical)

Verify every syntactic and structural invariant:

1. **Placement & Index Sync:**
   - File lives at `study/<COURSE>/<slug>.md` with a lowercase English hyphenated filename.
   - `study/<COURSE>/_index.md` lists it as `- [x] [[slug|Titel]]` with a matching `Quellen:` line, and every source file appears in `Segmentierungs-Log`.
2. **Frontmatter & Sources:**
   - Valid YAML with `course`, `topics`, bilingual `aliases`, and `sources`.
   - Every path in `sources` exists in `originals/` and matches the segment's mapped files in `_index.md` (no missing exercise sheets, slides, or datasets).
3. **Hard Mechanical Bans:** Run (ignoring `\bdu\b` when it is a LaTeX differential inside `$...$` / `$$...$$`):
   ```bash
   grep -inE '\b(du|dich|dir|dein|deine|deinem|deinen|deiner|euch|euer|eure|eurem|euren|eurer|stell dir)\b|^#{2,3} .*\?' study/<COURSE>/<note>.md
   ```
   Confirm zero prose/heading matches (no second-person address, no question-style headings).
4. **Obsidian Primitives & Assets:**
   - Callouts use only the fixed palette (`abstract`, `info`, `warning`, `tip`, `example-`, `question-`), with `example` and `question` collapsed (`-`).
   - Every `![[assets/...]]` exists on disk and is unambiguous across `study/`; SVGs are valid XML, use the theme-safe off-white card (`#f8fafc`), label elements directly (no detached legend box), and keep all coordinates/labels cleanly inside `viewBox` without clipping or overlap.
   - Mermaid blocks have valid syntax and quoted labels where special characters appear.
   - MathJax delimiters (`$...$`, `$$...$$`) are balanced and use German decimal commas in prose.
   - Every `[[wikilink]]` (and any `#Heading` anchor) resolves unambiguously to an existing note/heading in `study/`—zero dead links and zero ambiguous bare `[[slug]]` links when two courses share a filename.

---

## Layer 2: Factual Rigor & Grounding Against `originals/`

Re-extract and inspect the mapped source files in `originals/` (`pdftotext -layout` for PDFs, direct reads for code/markdown—never modify `originals/`) and audit the note line by line:

1. **Formulas, Hypotheses & Conditions:** Check every equation, sign, inequality, degree of freedom, sample-size threshold (e.g., $n \ge 30$, $n \ge 20$), and prerequisite (e.g., symmetry vs. normality, metric vs. ordinal) directly against the source.
2. **Numbers & Worked Examples:** Independently verify every cited dataset name, sample size, test statistic, p-value, confidence interval, and manual calculation (including exercise derivations). Flag any hallucinated, rounded-wrong, or misquoted figure.
3. **Coverage & Omissions:** Check that no exam-relevant concept, caveat, edge case, or tool workflow (e.g., JMP menu paths) from the mapped sources was silently dropped, and that no ungrounded claims were invented.
4. **Recall Question Accuracy:** Verify that every folded `> [!question]-` answer is mathematically and conceptually airtight.

---

## Layer 3: Readability, Pedagogy & Tone ("Vibes")

Compare the note against a strong exemplar in the same course (or closest related course in `study/`) and evaluate the between-the-lines reading experience:

1. **Voice & Flow:** Reads calmly from top to bottom in plain German with full, natural sentences. Flag choppy bullet-point soup, pseudo-code shorthand, stiff academic prose, or chatty/cutesy/catchy phrasing (including dramatic callout titles).
2. **Concreteness Fading:** Complex ideas progress naturally from concrete intuition → visual/structural representation → formal notation, with every symbol immediately translated into plain German. Flag "formalism-first" walls of equations.
3. **Visual Value:** Every Mermaid diagram and SVG genuinely clarifies something faster than text and stays uncluttered (Spatial Contiguity). Flag decorative, cramped, or redundant graphics—or dense sections that clearly beg for a visual.
4. **Organic Examples:** Worked examples illuminate the mechanism naturally. Flag examples that feel forced, bloated, or disconnected from the explanation.
5. **Recall Question Difficulty:** Every `> [!question]-` must test transfer, edge cases, misconceptions, or diagnostic judgment. **Flag any easy, obvious, or definition-trivia questions immediately.**
6. **Cross-Linking Restraint:** Natural inline `[[wikilinks]]` appear on first meaningful mention of prerequisites or related concepts—neither missing obvious vault links nor over-linking common words.

---

## Output Format

Present a concise, actionable report per note:

1. **Scorecard:** `PASS` / `WARN` / `FAIL` for **Layer 1 (Format & Sources)**, **Layer 2 (Factual Rigor)**, and **Layer 3 (Readability & Vibes)**.
2. **Findings grouped by severity:**
   - **Blocker (Factual / Broken):** Wrong formula, misquoted number, missing core concept, broken link/asset, or forbidden phrasing.
   - **Polish (Vibes / Pedagogy):** Too-easy recall question, choppy paragraph, catchy title, forced example, or missing visual/cross-link.
   Each finding cites the exact file, section/line, and a concrete fix.
3. If the user asked to **verify and fix**, apply all fixes cleanly and re-run Layer 1 validation.
