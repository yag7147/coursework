---
name: crosslink-notes
description: >-
  Scan study/<COURSE>/ or the entire study/ vault, index all concept notes,
  aliases, and section headings, and weave sensible, restrained, bidirectional
  Obsidian [[wikilinks]] (intra-course and cross-course) so prerequisites and
  related concepts are one hover or click away. Use whenever the user asks to
  cross-link, connect, or link study notes.
---

# Study Notes Cross-Linker

Inspects a course folder (`study/<COURSE>/`) or the entire `study/` vault and adds natural, high-signal Obsidian `[[wikilinks]]` between related concepts—without link spam, broken anchors, or altered tone.

---

## Step 1: Index the Target Scope

Determine scope from the user's request (default: the entire `study/` vault so cross-course connections like `STA_DS` ↔ `MA1_DS` are discovered; narrow to `study/<COURSE>/` only if explicitly requested).

1. List all concept notes (`*.md`, excluding `_index.md`) in scope.
2. For each note, extract:
   - File path & Obsidian note name (slug without `.md`; if two courses share an identical slug, **always** disambiguate with `COURSE/slug` and upgrade any existing bare `[[slug|...]]` links in scope to `[[COURSE/slug|...]]`),
   - Frontmatter `course`, `topics`, and `aliases` (German & English),
   - All `##` section headings (for precise section-level anchors when appropriate).

---

## Step 2: Identify High-Value Connections

Read each note and identify places where a link genuinely accelerates review or refreshes a forgotten prerequisite:

- **Prerequisites & foundations:** A note relies on a concept explained elsewhere (e.g., *Zentraler Grenzwertsatz*, *Normalverteilung*, *Konfidenzintervall*, *Eigenwerte*).
- **Direct counterparts & contrasts:** Related methods that sit side by side (e.g., `t-tests` ↔ `nonparametric-tests` ↔ `equivalence-tests`).
- **Cross-course bridges:** Mathematical, statistical, or programming foundations shared between courses (e.g., `MA1_DS` ↔ `STA_DS`, `INF1_DS` ↔ `PROPRA_DS`).
- **Section-level precision:** When a concept lives inside a specific section of a broader note, prefer `[[slug#Abschnitt|Anzeigetext]]` so Obsidian's hover preview jumps straight to the relevant explanation.

---

## Step 3: Strict Linking Rules (Zero Spam, Zero Breakage)

- **First meaningful mention only:** Link each target concept **at most once per note**, at its first substantive mention in body text.
- **Natural German grammar:** Always use piped display text (`[[slug|grammatikalisch passender Text]]`) so sentences read untouched. Never rewrite calm prose into awkward link lists.
- **Forbidden zones — never insert `[[...]]` inside:**
  - YAML frontmatter,
  - Markdown headings (`#`, `##`, `###`),
  - Callout title lines (`> [!...] <Titel>`),
  - Inline or display MathJax (`$...$`, `$$...$$`),
  - Code blocks or Mermaid diagrams,
  - Existing `[[wikilinks]]` or `![[embeds]]`,
  - Self-links (do not link a note to itself).
- **Safe section anchors:** Avoid `#Heading` anchors when the target heading contains LaTeX (`$...$`) or punctuation like `:` or `/`—link to the note itself (`[[slug|Anzeigetext]]`) instead.
- **Zero dead links:** Only link to notes and `#Heading` anchors verified to exist in Step 1.
- **Restraint:** Do not link generic everyday words (like *Daten*, *Wert*, *Beispiel*). Every link should answer: *"Would hovering over this save time if the reader forgot it?"*
- **No unnecessary "See also" clutter:** Prefer natural inline links inside existing prose. Only add a minimal concluding sentence or reference if two notes are tightly paired and neither mentions the other yet.

---

## Step 4: Apply & Verify

1. Apply targeted edits to each affected note (never touching `originals/` or `_index.md` `Segmentierungs-Log`).
2. Run a quick verification pass over all modified files:
   - Confirm every `[[target]]` and `[[target#Heading]]` resolves to an existing note/heading in `study/`.
   - Confirm no nested brackets (`[[[[`), broken math delimiters, or links inside headings/frontmatter were introduced.
3. Report concisely: total links added, grouped by **intra-course** and **cross-course** connections.
