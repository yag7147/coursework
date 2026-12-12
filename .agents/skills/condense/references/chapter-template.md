# Standard 8-Section Chapter Template (Obsidian-Ready Markdown)

Every chapter file (`study/sem<N>/<COURSE>/<NN>_<topic>.md`) MUST contain the YAML frontmatter + Metadata Header and all 7 numbered sections below in order. Keep explanations **100% self-contained**, written in **English** with exact **German *Fachbegriffe*** bolded inline on first use.

---

## Formatting & Math Contract

- **Math (KaTeX):** Inline `$...$`, display `$$...$$` on its own line. Escape literal currency `$` in prose as `\$` (never inside backticks). Double-check every root, bar (`\bar{x}`), subscript, and fraction against rendered PNGs when `VISUAL_REVIEW_PAGES` flagged the page.
- **Mermaid diagrams:** Use `flowchart TD` / `flowchart LR` / `sequenceDiagram` / `stateDiagram-v2` only. Quote any node label containing parentheses or brackets: `A["Label (Detail)"]`.
- **Clickable PDF citations (Obsidian split-pane ready):** Link sources with relative Markdown paths + `#page=N` anchors when pointing to PDFs, e.g., `[Kap. 5, p. 9](../../../originals/sem1/STA_DS/Woche%206%EF%BC%9A%20Hypothesentests/Statistik%20Grundlagen%20der%20Hypothesentests%20(Kap.%205).pdf#page=9)` (or short inline text `[Kap. 5, pp. 5–9]` after linking the file in the Sources header).
- **80/20 Rule:** Explain *everything needed to understand and score points* cleanly from first principles; cut lecture banter, motivational fluff, and historical trivia.

---

## Markdown Skeleton

```markdown
---
course: <COURSE>
semester: <sem1>
chapter: <NN>
title: <English Topic Title>
german_title: <Exact German Chapter/Week Title>
exam_relevance: high # high | medium | core_recipe
status: up_to_date
last_condensed: <YYYY-MM-DD>
tags:
  - <course_lowercase>
  - <sem1>
---

# <NN> — <English Topic Title> (<Exact German Chapter/Week Title>)

> **Sources:** [Source 1](../../../originals/<semN>/<COURSE>/<file1.pdf>) (pp. X–Y), [Blatt XX](../../../originals/<semN>/<COURSE>/<blatt_XX.pdf>) (A1–A5)
> **Exam Relevance:** `<High / Medium / Core Recipe>` | **Last Condensed:** `<YYYY-MM-DD>`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

<4–6 crisp sentences giving the complete mental model of this week/chapter. What problem does it solve, how do the pieces connect, and what is the single most important takeaway?>

```mermaid
flowchart LR
    A["Core Concept A (Fachbegriff)"] --> B["Decision / Method B"]
    B --> C["Exam Output / Interpretation C"]
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets:**
> - **Key Definition / Theorem:** ... (**German Fachbegriff**)
> - **Must-Know Formula / Criterion:** $...$ (valid when ...)
> - **Core Procedure / Command / Click-Path:** ...

---

## 3. Full Self-Contained Explanation

### 3.1 <First Core Concept> (**<German Fachbegriff>**)
<Complete, clear explanation from first principles. Define every symbol and boundary condition. No hand-waving.>

### 3.2 <Decision Rule / Method / Comparison>
| Variant / Concept | Formula / Rule | When to Use | Key Distinction |
|:------------------|:---------------|:------------|:----------------|
| **Term A** (*Deutsch A*) | $...$ | ... | ... |
| **Term B** (*Deutsch B*) | $...$ | ... | ... |

**Step-by-Step Recipe (When asked to compute / decide X):**
1. Check assumptions / prerequisites: ...
2. Compute / apply: ...
3. State conclusion / interpret in context: ...

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 (<Short Name>):** Why students lose points here and how to avoid it.
> - **Trap 2 (<Assumption / Sign / Units>):** ...

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do** | `<blatt0X.pdf>` — A1, A2 | `dataset.jmp` / Python | Recipe 3.2 (core exam pattern) | Yes (`loesungen.pdf`) / No |
| **Recommended** | `<blatt0X.pdf>` — A3 | — | Edge case / interpretation | No |
| **Optional (Skip if Tight)** | `<blatt0X.pdf>` — A4 | — | Redundant drill / low exam yield | Yes |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. <Conceptual or diagnostic question 1?>
> Concise 1–2 sentence answer + key **Fachbegriff**.

> [!question]- 2. <Conceptual or diagnostic question 2?>
> Concise 1–2 sentence answer.

> [!question]- 3. <Conceptual or diagnostic question 3?>
> Concise 1–2 sentence answer.

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **<Term 1>** | <English> | <When it appears on the exam> |
| **<Term 2>** | <English> | <Formula / concept link> |
```
