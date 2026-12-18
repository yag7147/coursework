---
name: study-notes
description: >-
  Build or update Obsidian-ready German study notes in study/<COURSE>/ directly
  from the segmented topic index in study/<COURSE>/_index.md (calling
  course-segment first if the course or new material is not yet segmented). Uses
  Concreteness Fading, Mermaid/SVG illustrations, and non-trivial folded recall
  questions. Use whenever the user asks to create, build, or update study notes
  (use crosslink-notes for standalone cross-linking).
---

# Study Notes Builder

Builds calm, self-contained, interconnected Obsidian notes in `study/<COURSE>/` directly from the segmented topic plan in `study/<COURSE>/_index.md`.

For exact YAML frontmatter, callout types, Mermaid rules, and SVG color/card tokens, read [format-spec.md](./references/format-spec.md).

---

## Step 1: Load the Segmented Index (`study/<COURSE>/_index.md`)

`study/<COURSE>/_index.md` is the primary work queue and source manifest:

1. Read `study/<COURSE>/_index.md`.
2. **If `_index.md` does not exist yet**—or the requested material is not yet listed in its `Segmentierungs-Log`—run the `course-segment` skill (`.agents/skills/course-segment/SKILL.md`) first so the course is cleanly segmented and logged.
3. Select the segment(s) to build:
   - If the user named a specific topic, match that segment entry.
   - If the user asked for *"the next topic(s)"* or to continue the course, pick the next pending `- [ ]` segment(s) in order.
4. Use the segment's exact target filename (`slug.md`) and `Quellen:` list as the authoritative scope for this note.

---

## Step 2: Resolve the Style Exemplar (Closest Match First)

Before drafting, anchor tone, terminology, and visual rhythm to a real existing note using this fallback order:

1. **Same course:** Check `study/<COURSE>/` for existing concept notes (any `.md` file other than `_index.md`) and read one representative note.
2. **Closely related subject:** If `study/<COURSE>/` has no notes yet, list the other course folders in `study/` and read a concept note from the most closely related subject domain (e.g., quantitative/math courses like `STA_DS` ↔ `MA1_DS` ↔ `STA_HUBER`, or CS/coding courses like `PROPRA_DS` ↔ `INF1_DS`) so notation, code usage, and explanation style fit the discipline.
3. **Any existing vault note:** If no closely related course has notes yet, read any existing concept note in `study/` to match the overall vault voice.
4. **Empty vault:** Follow `SKILL.md` and [format-spec.md](./references/format-spec.md) directly.

---

## Execution Mode: Single vs. Batch (3+ Segments)

- **1–2 segments:** Run Steps 3–7 sequentially in the current conversation.
- **3+ segments (or a full course):** Use a two-stage hybrid so every note gets a fresh context window without file collisions:
  1. **Seed (new course only):** If `study/<COURSE>/` has 0 concept notes yet, build **1** foundational segment sequentially first (using Step 2's related-subject fallback) so all remaining segments have a same-course exemplar.
  2. **Parallel fan-out (3–5 subagents at a time):** Invoke one `self` subagent per remaining segment. Each subagent executes **Steps 3–5 only**—reading the same-course exemplar, `format-spec.md`, and its segment's mapped `Quellen:`, and writing **only** `study/<COURSE>/<slug>.md` and `study/<COURSE>/assets/<slug>-*.svg`. Subagents must **not** run Steps 6–7 or edit `_index.md` or sibling notes.
  3. **Single coordinator finish:** After all subagents complete, the coordinator runs **Step 6 (Cross-Linking Pass)** across the entire batch and existing vault notes, and **Step 7 (Update `_index.md` & Validate)** once.

---

## Step 3: Ingest Only the Segment's Mapped Sources (`originals/` is strictly read-only)

Read only the files (and page ranges) listed under the segment's `Quellen:` in `_index.md`:

- **Text PDFs:** Extract with `pdftotext -layout "<file>" -` (use `-f <start> -l <end>` when `_index.md` specifies page ranges for a monolithic script). Never edit or delete anything in `originals/`. Use visual `read_file` only for scanned pages or diagrams that `pdftotext` cannot capture.
- **Office docs & notebooks:** Extract `.pptx`/`.docx` text via Python `zipfile` + XML; for `.ipynb`, extract markdown and code cells only (strip base64 outputs).
- **Code, markdown & datasets:** Read code/markdown directly without dumping raw boilerplate; never read raw binary datasets (`.jmp`, `.xlsx`, `.sav`)—rely on the referencing exercise/lecture descriptions.
- Never fabricate formulas, numbers, or citations. Ground every claim in the extracted source material.

---

## Step 4: Draft the Note

Follow these writing invariants strictly:

- **Language:** Plain, natural **German** prose; keep established English technical terms (e.g., *Power*, *Overfitting*, *Matched Pairs*, *TOST*).
- **Full sentences:** Write clear, flowing paragraphs. Avoid jagged bullet fragments, telegraphic shorthand, or pseudo-code prose. Reserve tables strictly for direct side-by-side comparisons.
- **Impersonal voice (hard rule):** Never address the reader. Do not use *"du"*, *"dir"*, *"dein"*, *"ihr"*, *"euch"*, or *"Stell dir vor"*. Use neutral phrasing (*"man"*, passive constructions, or direct factual statements).
- **Plain, descriptive headings (hard rule):** Never use catchy, dramatic, or question-style headlines. State plainly what the section covers (e.g., `Grenzen des t-Tests`, `Hypothesen und Äquivalenzbereich`, `Entscheidungsübersicht`).
- **Concreteness Fading:** Introduce complex ideas in three beats:
  1. *Concrete situation* (a real problem or limitation),
  2. *Visual or structural representation* (diagram, number line, or intuitive framing),
  3. *Formal definition or equation* (immediately translating each symbol back into plain German).
- **Organic examples:** Include worked examples from slides or exercises inside folded `> [!example]-` callouts only when they genuinely clarify the mechanism. Do not force examples where they add no insight.
- **Non-trivial active recall:** Place 1–3 folded `> [!question]-` callouts at natural checkpoints. Questions must test **transfer, edge cases, counterintuitive traps, or diagnostic judgment**—never obvious definitions or surface-level trivia.

---

## Step 5: Illustrate (Dual Coding, Zero Split-Attention)

Follow [format-spec.md](./references/format-spec.md):

- Use **inline Mermaid** for decision trees, workflows, state transitions, and conceptual hierarchies.
- Use **clean SVG files** in `study/<COURSE>/assets/<course>-<slug>-<name>.svg` (embedded via `![[assets/<course>-<slug>-<name>.svg]]` so filenames stay unambiguous across overlapping courses) for quantitative or geometric intuition where Mermaid is weak (number lines, distributions, confidence intervals, outlier effects, geometric plots).
- Apply **Spatial Contiguity** and check coordinate bounds: label elements directly on the graphic (never use a detached legend box) and verify all text/shapes sit cleanly inside `viewBox` with margin and no overlap.

---

## Step 6: Cross-Linking Pass

Run the `crosslink-notes` skill (`.agents/skills/crosslink-notes/SKILL.md`) across `study/<COURSE>/` (and related courses in `study/`) so newly created notes are naturally linked both forward and backward without link spam or dead links.

---

## Step 7: Update `_index.md` & Validate

1. In `study/<COURSE>/_index.md`, flip each newly built segment from `- [ ] **Titel** (\`slug.md\`)` to `- [x] [[slug|Titel]]` (and clear any `*(Update offen)*` tag on refreshed notes)—keeping its `Quellen:` line and the `Segmentierungs-Log` intact.
2. Check for forbidden second-person phrasing or question-style headings (ignore `\bdu\b` if it is a LaTeX differential inside `$...$` / `$$...$$`):
   ```bash
   grep -inE '\b(du|dich|dir|dein|deine|deinem|deinen|deiner|euch|euer|eure|eurem|euren|eurer|stell dir)\b|^#{2,3} .*\?' study/<COURSE>/<note>.md
   ```
   (Must return no prose/heading matches.)
3. Confirm every embedded `![[assets/...]]` file exists and every `[[wikilink]]` resolves to an existing note in `study/`.
