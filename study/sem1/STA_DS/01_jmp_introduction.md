---
course: STA_DS
semester: sem1
chapter: 01
title: Getting Started with JMP
german_title: "Woche 1: JMP kennenlernen"
exam_relevance: core_recipe
status: up_to_date
last_condensed: 2026-12-12
tags:
  - sta_ds
  - sem1
---

# 01 — Getting Started with JMP (Woche 1: JMP kennenlernen)

> **Sources:** [StaPra_Blatt01.pdf](../../../originals/sem1/STA_DS/Woche%201%EF%BC%9A%20JMP%20kennenlernen/StaPra_Blatt01.pdf#page=1) (p. 1), `Woche 1： JMP kennenlernen/IntroJMP_THI_Oct26.jrn` (JMP 19 lecture journal), `Woche 1： JMP kennenlernen/JMP lernen - Videos und One-Page Guides.md`, `Allgemeines/Nachrichten und Ankündigungen/26-10-02 JMP installieren/[152215] David Meintrup.md`, [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=9) (Sec. 1.1, Book p. 3 / PDF p. 9 — lookup only); Datasets: `Fitness.jmp`, `NeurodermitisDataExcel.xlsx`
> **Exam Relevance:** `Core Recipe (STAPRA_DS 70% JMP Exam)` | **Last Condensed:** `2026-12-12`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

Week 1 builds the core **JMP** (*JMP Student Edition 19*) workflow required for every downstream analysis in `STA_DS` and especially for the **strict fail-all** `STAPRA_DS` JMP exam (`70%` of lab grade; **Gruppe 3: Fri 18.12.2026, 13:15, Room K013**). Unlike spreadsheet tools, JMP organizes every **data table** (**Datentabelle**) into typed columns (**Spalten** with explicit `Data Type` and `Modeling Type`) and rows (**Zeilen** = statistical units) governed by **5 fundamental concepts** (`IntroJMP_THI_Oct26.jrn`): Home Window navigation, sequential red-triangle hotspots (`Preferences: Ctrl + K`), object menus (`Rows`, `Cols`, `Tables`), interactive **Dynamic Linking** (**Dynamische Verknüpfung**), and scriptability (`Save Script > To Data Table`). Mastering the 10-step JMP workflow—importing/creating tables, setting column/row properties, writing column formulas, summarizing via `Distribution` / `Tabulate` / `Graph Builder`, and saving reproducible table scripts—turns the JMP exam into fast, repeatable execution.

```mermaid
flowchart LR
    A["Import / Create Table (File > Open)"] --> B["Set Column & Row Properties (Spalten- / Zeileneigenschaften)"]
    B --> C["Create Formulas & Recode (Formel-Editor)"]
    C --> D["Explore via Distribution, Tabulate & Graph Builder"]
    D --> E["Save Results as Table Scripts (Skript in Datentabelle)"]
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets:**
> - **The 3 JMP Modeling Types** (**Skalensymbole**): Blue triangle = **Continuous** (**stetig / quantitativ**), **grüne Treppe** (*green ascending bars*) = **Ordinal** (**ordinal**), red bars = **Nominal** (**nominal**). Click the icon in the Columns panel to change it, or right-click → `Column Info`.
> - **Dynamic Linking** (**Dynamische Verknüpfung**): Clicking a bar, boxplot dot, or scatterplot point selects the underlying row(s) everywhere. Use `Rows > Label/Unlabel` (after setting a label column) to display names of outliers directly inside plots.
> - **Column Formulas** (**Formeln**): `Cols > New Columns` → `Column Properties > Formula` (or right-click header → `Formula`). Use `Statistical > Col Median(:Alter)` for column-wide aggregates (never row-wise `Median()`).
> - **Two-Pass Color & Marker Coding** (**Zeileneigenschaften**): `Rows > Color or Mark by Column...` operates on **one column per call**. To color by one variable and mark by another, run it **twice**: Pass 1 with the Color column and **`Markers = None`**, then Pass 2 with the Marker column and **`Colors = None`** (otherwise Pass 2 overwrites Pass 1!).
> - **High-Speed JMP 19 Shortcuts (`IntroJMP_THI_Oct26.jrn`):** **`Ctrl + K`** (*Preferences* for permanent defaults), **`Alt + Hotspot`** (select multiple red-triangle options in one click), **`Ctrl/Strg + Hotspot`** (broadcast an action across all panels/`By` groups), **`Select Matching Cells`** (right-click a cell to select all identical values), and **`Cols > Standardize Attributes`** (edit properties across multiple columns at once).
> - **Saving Reproducible Work:** Red triangle (`▼`) → `Save Script > To Data Table`, then `File > Save` (exam upload format: `<Nachname>.jmp`).

---

## 3. Full Self-Contained Explanation

### 3.1 Five Fundamental Concepts & the 10-Step JMP Workflow (`IntroJMP_THI_Oct26.jrn`; `Buch 1.1`, Book p. 3)

Prof. Meintrup's Week 1 journal frames JMP around **5 core principles** (`(1)` Home Window → Tables, Dialogs, Reports; `(2)` Sequential hotspots + `Preferences Ctrl + K`; `(3)` Object menus: `Rows`, `Cols`, `Tables` [*summarize, join, split, update*]; `(4)` Interactive **Dynamic Linking**; `(5)` Scripting language) operationalized in **JMP in zehn Schritten**:

| Step | JMP Skill | Exact Menu Click-Path | Exam Purpose |
|:----:|:----------|:----------------------|:-------------|
| 1 | Navigate JMP | Home Window, Data Table panels (Table, Columns, Rows) | Switch cleanly between tables, journals (`.jrn`), and reports |
| 2 | Import / Create Data (*importieren und erzeugen*) | `File > Open` (`.jmp`, `.xlsx`, `.xls`, `.csv`) or `File > New > Data Table` | Check headers in Excel Import Wizard before clicking `Import` |
| 3 | Column & Row Properties | Right-click column → `Column Info` (`Data Type`, `Modeling Type`, `Value Labels`, `Units`, `Value Order`); `Cols > Recode` (data quality & missing values); `Cols > Standardize Attributes`; `Rows > Row Selection > Select Where` / `Select Matching Cells`; `Rows > Color or Mark by Column` | Ensure JMP chooses the right plot/test, cleans categories, and displays human-readable labels |
| 4 | Create Formulas | `Cols > New Columns` → `Column Properties > Formula` (or right-click → `Formula`) | Compute derived variables (e.g., adjusted runtime formulas) |
| 5 | Work Sequentially | Use red triangle (`▼`) hotspots inside each report (`Alt + Hotspot` for multiple options; `Ctrl + Hotspot` to broadcast) | Add fits, options, or summary stats progressively without restarting |
| 6 | Dynamic Linking | Click any point/bar in a graph → inspect highlighted rows in Data Table; `Rows > Label/Unlabel`; `(Local) Data Filter` | Spot, filter, and label outliers across linked views instantly |
| 7 | Analyze Distributions | `Analyze > Distribution` → assign `Y, Columns` → `OK` | Histograms, outlier boxplots, quantiles, and summary statistics |
| 8 | Compute Summary Tables | `Analyze > Tabulate` (or `Tables > Summary` / `Subset`) | Cross-tabulate means, ranges (**Spannweite**), and counts by factors |
| 9 | Build Graphs | `Graph > Graph Builder` (drag variables to `X`, `Y`, `Overlay`, `Wrap`, `Color`) | Bar charts, scatterplots with fitted lines, mosaic plots |
| 10 | Save & Export | `▼ > Save Script > To Data Table`; Journals; `File > Export` (PPT / PDF) | Preserve analyses inside `.jmp` or export presentation pages |

### 3.2 Column Properties, Value Labels & Formulas (**Spalteneigenschaften und Formeln**)

1. **Value Labels** (**Wertbeschriftungen**): Store clean numeric codes (`1`, `2`, `3`) with `Modeling Type = Ordinal`, then open `Column Info > Column Properties > Value Labels` to map codes to display labels (e.g., `1 → "jung"`, `2 → "mittelalt"`, `3 → "alt"`). This enforces logical order without relying on alphabetical text sorting.
2. **Value Order** (**Wertreihenfolge**): If a column already contains text categories, set `Column Info > Column Properties > Value Order` so plots and tables display levels in their meaningful sequence rather than A–Z.
3. **Formulas** (**Formel-Editor**): To compute a column formula such as `korr Laufzeit = Laufzeit + 0.1 · (Median(Alter) − Alter)` `[StaPra_Blatt01, A1d]`:
   - Create a new numeric column via `Cols > New Columns`.
   - Open `Column Properties > Formula`.
   - Select **`Statistical > Col Median(:Alter)`** to compute the **column median** across all rows (whereas `Median(...)` evaluates only within the current row).
4. **Row Labeling** (**Zeilenbeschriftung**): To display a name next to an outlier point in a plot, first right-click the `Name` column header and toggle `Label/Unlabel` (yellow tag icon), then select the outlier row(s) and choose `Rows > Label/Unlabel`.

### 3.3 Core Exploratory Platforms in Week 1

| Analytical Goal (`StaPra_Blatt01` & `IntroJMP_THI_Oct26.jrn`) | Recommended JMP Platform | Key Clicks |
|:--------------------------------------------------------------|:-------------------------|:-----------|
| Histogram & outlier detection for continuous variables | `Analyze > Distribution` | Put continuous columns in `Y, Columns`; click isolated boxplot points to highlight outliers |
| Cross-distribution of two categorical variables (Mosaic Plot) | `Analyze > Fit Y by X` (or `Graph > Graph Builder`) | Put categorical `X, Factor` & `Y, Response` → Contingency Table + Mosaic Plot |
| Scatterplot + fitted regression line (`X` cont vs. `Y` cont) | `Analyze > Fit Y by X` | Assign `X` and `Y` → `▼ > Fit Line` |
| Pareto chart of most frequent categories | `Analyze > Quality and Process > Pareto Plot` | Assign categorical cause column to `Y, Cause` |
| Grouped summary table (Mean & Range / **Spannweite** by 2 factors) | `Analyze > Tabulate` | Drag grouping factors to `Drop zone for rows`, metrics to columns, drag `Mean` and `Range` |
| Grouped bar chart of means | `Graph > Graph Builder` | Drag factor 1 to `X`, metric to `Y`, factor 2 to `Overlay` (or `Group X`), click Bar icon, verify `Summary Statistic = Mean` |

**JMP License & Official Learning Resources:**
- Free **JMP Student Edition** via [www.jmp.com/student](https://www.jmp.com/student) using your `@thi.de` email (`[152215] David Meintrup.md`).
- Short official topic videos & one-page PDF guides: [jmp.com/en/learning-library/all-topics](https://www.jmp.com/en/learning-library/all-topics).

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 (`Median()` vs. `Col Median()` in JMP Formula Editor):** Using `Median(:Alter)` inside a row formula returns the row's own value! Always pick `Statistical > Col Median(:Alter)` (and similarly `Col Mean()`, `Col Std Dev()`) for column-wide aggregates.
> - **Trap 2 (Single-Pass Overwrite in `Color or Mark by Column`):** Running `Rows > Color or Mark by Column` a second time without setting `Colors = None` resets your colors! Always do Pass 1 (`Markers = None`) then Pass 2 (`Colors = None`).
> - **Trap 3 (Missing Column Label Role):** Clicking `Rows > Label/Unlabel` on an outlier only displays the **row number** unless you first assign the `Name` (or ID) column as the **Label** column (right-click column header → `Label/Unlabel`).
> - **Trap 4 (Alphabetical Ordering of Ordinal Categories):** Text categories (`"alt"`, `"jung"`, `"mittelalt"`) sort A–Z by default. Enforce logical order with numeric codes + `Value Labels` or explicit `Value Order`.
> - **Trap 5 (Forgetting to Save Scripts):** Closing a JMP report discards it unless you clicked `▼ > Save Script > To Data Table` and saved the `.jmp` file.

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do** | `StaPra_Blatt01.pdf` — A1a–A1e | `Fitness.jmp` (JMP) | Renaming columns, `Distribution` + outlier labeling, ordinal `Altersklasse` with `Value Labels`, `Col Median()` formula + interpreting `korr Laufzeit`, 2-pass `Color or Mark by Column` | No |
| **Must-Do** | `StaPra_Blatt01.pdf` — A1f–A1j | `Fitness.jmp` (JMP) | Cross-distribution, `Fit Y by X` scatterplot + `Fit Line`, `Tabulate` grouped means & **Spannweite**, `Graph Builder` grouped bar chart, saving scripts to data table | No |
| **Recommended** | `IntroJMP_THI_Oct26.jrn` — Task (1) | `NeurodermitisDataExcel.xlsx` (JMP) | Excel import, Weight/Height regression, Mosaic Plot (`group` × `IgE class`), `Tabulate` & `Graph Builder` comparing `IgE` by `group` & `gender`, PPT export | No |
| **Optional (Skip if Tight)** | `IntroJMP_THI_Oct26.jrn` — Task (2) | `AdverseReactions` (JMP sample data) | Pareto Plot (top 3 reactions), `Distribution` of `Duration` & `Day on Drug`, linear relation check, `Tabulate` & `Graph Builder` (`PBO` vs. `Drug`), PDF export | No |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. What do the three **Skalensymbole** in JMP's Columns panel (blue triangle, **grüne Treppe**, red bars) represent?
> Blue triangle = **Continuous** (**stetig** / quantitative); **grüne Treppe** (green ascending bars) = **Ordinal** (**ordinal**); red bars = **Nominal** (**nominal**).

> [!question]- 2. Why does `Median(:Age)` fail when you want to subtract the dataset's median age inside a JMP column formula, and what should you use instead?
> `Median(:Age)` evaluates row-by-row on a single cell; you must select `Statistical > Col Median(:Age)` to aggregate across the entire column.

> [!question]- 3. How do you color rows by `AgeGroup` AND mark them by `Gender` without the second dialog overwriting the first?
> Run `Rows > Color or Mark by Column` twice: Pass 1 select `AgeGroup` with `Markers = None`, then Pass 2 select `Gender` with `Colors = None`.

> [!question]- 4. What is the difference between `Alt + Hotspot` and `Ctrl/Strg + Hotspot` in JMP report windows?
> `Alt + Hotspot` opens a checkbox dialog to toggle **multiple** red-triangle options at once; `Ctrl/Strg + Hotspot` **broadcasts** a selected option to all open panels/`By` groups simultaneously.

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **Datentabelle** | Data table | Core JMP grid: rows = statistical units, columns = typed variables |
| **Dynamische Verknüpfung** | Dynamic linking | Selecting points in any JMP plot highlights the exact same rows across all plots and tables |
| **Formel-Editor** | Formula Editor | Used in `Cols > New Columns` to build derived variables (`Col Mean`, `Col Median`, etc.) |
| **Grüne Treppe / Skalensymbole** | Green staircase / Modeling-type icons | Blue triangle = Continuous, **grüne Treppe** = Ordinal, red bars = Nominal |
| **Spalteneigenschaften** | Column properties | `Data Type`, `Modeling Type`, `Value Labels`, `Units`, `Value Order`, `Formula` inside `Column Info` |
| **Spannweite** | Range | Max minus min (`Range` statistic in `Analyze > Tabulate`) |
| **Wertbeschriftungen** | Value labels | Mapping numeric codes (e.g., `1, 2, 3`) to display text (`jung`, `mittelalt`, `alt`) |
| **Wertreihenfolge** | Value order | Enforcing logical category order in JMP plots/tables instead of alphabetical sorting |
| **Zeileneigenschaften** | Row states / properties | Color, marker symbol, label, hide, and exclude states (`Rows > Color or Mark by Column`, `Rows > Exclude`) |
