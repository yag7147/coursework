# Study Notes Format & Visual Specification

Mechanical primitives to keep every note and illustration visually consistent across all courses in vanilla Obsidian (no community plugins required).

---

## 1. YAML Frontmatter

Every concept note begins with minimal frontmatter including both German and English `aliases` for Obsidian hover previews and cross-linking:

```yaml
---
course: STA_DS
topics:
  - Hauptthema 1
  - Hauptthema 2
aliases:
  - Deutscher Begriff
  - English Term
  - Kurzform
sources:
  - originals/sem1/STA_DS/.../file.pdf
---
```

Course Map of Content (`study/<COURSE>/_index.md`):

```yaml
---
course: STA_DS
aliases:
  - STA_DS Index
  - <Kursname> Übersicht
---
```

---

## 2. Fixed Callout Palette

Use only these native Obsidian callout types, with plain descriptive titles:

| Callout | Purpose | Default State |
| :--- | :--- | :--- |
| `> [!abstract] Überblick` | 2–4 sentence orientation at the top of the note | Open |
| `> [!info] <Titel>` | Core definition, formal conditions, or key properties | Open |
| `> [!warning] <Titel>` | Exam traps, misconceptions, or boundary violations | Open |
| `> [!tip] <Titel>` | Practical rules of thumb or software/tool paths (e.g., JMP) | Open |
| `> [!example]- <Titel>` | Organic worked example from slides or exercises | Collapsed (`-`) |
| `> [!question]- <Frage>` | Non-trivial active recall prompt (answer inside body) | Collapsed (`-`) |

---

## 3. MathJax & Tables

- Inline math: `$...$`. Display equations: `$$...$$` on their own lines, preceded or followed by a plain-German explanation of what the terms mean.
- Use German decimal commas inside German prose (`$0{,}05$`, `$5\,\%$`).
- Use Markdown tables sparingly and only for genuine side-by-side comparisons (e.g., parametric vs. nonparametric counterparts).

---

## 4. Mermaid Guidelines

- Use `flowchart TD` or `flowchart LR` for decision trees and workflows.
- Quote all node labels containing parentheses, brackets, or special characters: `A["Label (Info)"]`.
- Keep labels concise and readable; use `<br/>` for clean line breaks inside nodes.

---

## 5. SVG Illustration Standard

Save SVGs to `study/<COURSE>/assets/<course>-<slug>-<name>.svg` (lowercase course prefix so embeds never collide across overlapping courses like `STA_DS` and `STA_HUBER`) and embed with `![[assets/<course>-<slug>-<name>.svg]]`.

Because Obsidian renders embedded `.svg` files as `<img>` elements (which do not inherit theme CSS), always wrap the figure in a soft off-white rounded card so it reads crisply in **both Light and Dark Mode**:

- **Canvas:** `viewBox="0 0 760 <height>"` (typically height `240`–`340`), system sans-serif stack: `font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"`.
- **Card Frame:** `<rect x="2" y="2" width="756" height="<H-4>" rx="12" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>`
- **Typography:**
  - Title: `15px`, `font-weight="600"`, `#0f172a`
  - Subtitle: `12px`, `#475569`
  - Axis/body labels: `11px`–`12.5px`, `#334155` / `#475569`
- **Muted Academic Palette (use 2–3 colors per figure):**
  - Primary / neutral data: `#2563eb` (blue) / `#0284c7` (sky)
  - Valid / equivalent / target band: `#059669` (emerald), soft fill `#ecfdf5`
  - Caution / inconclusive / boundary: `#d97706` (amber)
  - Outlier / rejection / violation: `#dc2626` (red)
  - Axes & guides: `#cbd5e1` / `#94a3b8`
- **Spatial Contiguity:** Place labels directly beside the elements they describe. Never use numbered keys or detached legend boxes.
