---
course: STA_DS
semester: sem1
chapter: 04
title: Graphical Representations & Correlation
german_title: "Woche 4: Kapitel 3 Graphische Darstellungen"
exam_relevance: high
status: up_to_date
last_condensed: 2026-12-12
tags:
  - sta_ds
  - sem1
---

# 04 — Graphical Representations & Correlation (Woche 4: Kapitel 3 Graphische Darstellungen)

> **Sources:** `Woche 4： Kapitel 3 Graphische Darstellungen/AL_Europa.jmp`, [blatt05.pdf](../../../originals/sem1/STA_DS/Woche%205%EF%BC%9A%20Normalverteilung%20und%20Konfidenzintervalle/blatt05.pdf#page=1) (A3a–b correlation tasks), [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=71) (Chapter 3, Book pp. 65–113 / PDF pp. 71–119 — lookup only)
> **Exam Relevance:** `High (Graph Selection + Correlation + JMP Graph Builder)` | **Last Condensed:** `2026-12-12`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

Week 4 teaches how to match the **right chart** to the **number and measurement scale of variables** (univariate, bivariate, multivariate) and how to quantify bivariate association via **covariance** (**Kovarianz**), **Pearson's correlation** ($r$), and **Spearman's rank correlation** ($\rho$). The single biggest principle of Chapter 3 is that **summary statistics and plots must ALWAYS be viewed together**: six radically different scatterplots — linear, outlier-driven, clustered, and curved — can all share the exact same correlation $r = 0.7$! In JMP, `Analyze > Distribution`, `Analyze > Fit Y by X`, `Analyze > Multivariate Methods > Multivariate`, `Analyze > Quality and Process > Variability/Attribute Gauge Chart`, and `Graph > Graph Builder` cover every chart from histograms and boxplots to Pareto/pie/mosaic plots, variability charts, choropleth maps (`AL_Europa.jmp`), bubble plots, and parallel plots.

```mermaid
flowchart TD
    A["How many variables & what scales?"] --> B["1 Variable (Univariate)"]
    A --> C["2 Variables (Bivariate)"]
    A --> D["3+ Variables (Multivariate)"]
    B --> B1["Continuous: Histogram & Outlier Boxplot"]
    B --> B2["Discrete: Stick Plot (Needle) or Dot Plot"]
    B --> B3["Categorical: Bar, Pareto, Pie, 1D Mosaic"]
    C --> C1["2 Continuous: Scatterplot + Pearson r / Spearman rho"]
    C --> C2["1 Cat + 1 Cont: Grouped Boxplot / Bar / Variability Chart"]
    C --> C3["2 Categorical: Contingency Table + 2D Mosaic Plot"]
    D --> D1["Heatmap / Map (Landkarte), 3D Scatter, Matrix, Bubble, Parallel Plot"]
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets:**
> - **Histogram vs. Bar Chart:** Histogram bars touch (**stetige Variable**, rule of thumb $\approx\sqrt{n}$ bins; JMP `Histogram Options > Show Percents` / `Set Bin Width`); bar chart bars have gaps (**kategoriale Variable**, fixed categories).
> - **Outlier Boxplot vs. Quantile Boxplot in JMP:** Default **Outlier Boxplot** draws whiskers only to the furthest data point inside Tukey's fences $[Q_1 - 1.5\,\text{IQR},\; Q_3 + 1.5\,\text{IQR}]$, plots outliers individually, shows the **Mittelwertsraute** (*mean diamond* = $\bar{x}$ + 95%-CI), and marks the **rote Klammer** (*shortest half* = shortest interval containing 50% of data). A **Quantile Boxplot** extends whiskers strictly to $\min$ and $\max$ and displays **7 quantiles total** (adding the **10% and 90% quantiles** to the 5-number summary).
> - **Pearson's $r$ vs. Spearman's $\rho$:**
>   - **Pearson's $r$:** $r_{XY} = \frac{s_{XY}}{s_X s_Y} \in [-1, 1]$ measures **only linear** association between two **quantitative** variables; invariant to linear scaling $z = ay + b$ (sign flips if $a < 0$); sensitive to outliers.
>   - **Spearman's $\rho$:** Pearson's $r$ computed on **ranks** (averaged ranks for ties); measures **any monotonic** association; works for **quantitative AND ordinal** variables; robust to outliers and nonlinear monotonic curves.
> - **Correlation $\neq$ Causality:** $r_{XY} = r_{YX}$ is symmetric and directionless — a high $r$ can reflect reverse causality, a hidden **Confounder**, or coincidence.
> - **Never Trust $r$ Without a Scatterplot:** Exact parabola $y = (x-5)^2$ yields $r \approx 0$ `[Buch 3.2.1, Book p. 85]`, while a single outlier or two separate clusters can manufacture $r = 0.7$ `[Buch 3.3.4, Fig. 3.3.8]`.

---

## 3. Full Self-Contained Explanation

### 3.1 Master Chart Selection Matrix (By Variable Count & Scale)

| Scope | Variable Types | Best Plot(s) (**German Term**) | Exact JMP Click-Path (`BuchNeuauflage.pdf` Ch. 3) |
|:------|:---------------|:-------------------------------|:--------------------------------------------------|
| **Univariate** | 1 Continuous | **Histogramm** ($\approx\sqrt{n}$ bins; log-transform skewed positive data) & **Outlier-/Quantil-Boxplot** | `Analyze > Distribution` → `Y, Columns`; `▼ > Histogram Options > Show Percents / Set Bin Width`; `▼ > Quantile Box Plot` |
| **Univariate** | 1 Discrete Quantitative | **Stabdiagramm** (*Stick plot*) or **Dot Plot** (preserves individual points & $n$) | `Graph > Graph Builder`: **Stabdiagramm** = `X` + `Y` (freq) → `Bar` icon → **`Bar Style > Needle`**; **Dot Plot** = `X` **only** (no `Y`) → `Points` → **`Jitter Side > Positive`** |
| **Univariate** | 1 Categorical | **Balkendiagramm**, **Pareto-Diagramm** (80/20 rule: left axis count, right axis cumulative %), **Kreisdiagramm** (*Pie chart*), 1D **Mosaik-Diagramm** | `Graph > Graph Builder` (Bar / Pie / Mosaic icon); `Analyze > Quality and Process > Pareto Plot` (`Y, Cause`) |
| **Bivariate** | 2 Continuous | **Streudiagramm** (*Scatterplot*; toggle off default `Smoother`) + Pearson $r$ / Spearman $\rho$ + **Dichteellipsen** | `Graph > Graph Builder` (`X`, `Y`); `Analyze > Multivariate Methods > Multivariate` |
| **Bivariate** | 1 Categorical + 1 Continuous | Grouped **Boxplots**, **Balkendiagramm** (low info density — hides spread/outliers!), **Variabilitätsdiagramm** | `Graph > Graph Builder` (`X` cat, `Y` cont, Boxplot/Bar); `Analyze > Quality and Process > Variability/Attribute Gauge Chart` (`Y, Response`, multi-level `X, Grouping`; `▼ Variability Gauge > Show Box Plots / Show Group Means / Show Grand Mean`) |
| **Bivariate** | 2 Categorical | **Kontingenztabelle / Vierfeldertafel** (4 values/cell: count, total%, col%, row%) + 2D **Mosaik-Diagramm** | `Analyze > Fit Y by X` (`X, Factor`, `Y, Response`) or `Graph > Graph Builder` (Mosaic icon) |
| **Multivariate** | 2 Cat + 1 Cont / Geographic | **Heatmap** or **Landkarte / Choroplethenkarte** (e.g., `AL_Europa.jmp` with `Wrap` by year) | `Graph > Graph Builder`: `Country → Map Shape`, metric `→ Color`, optional time `→ Wrap` (or `Group X`/`Group Y` + `Color` + Heatmap icon) |
| **Multivariate** | 3+ Continuous (+ Cat) | **3D-Streudiagramm**, **Streudiagramm-Matrix**, **Bubble Plot** (X, Y, Size, Color, optional **`Time`** animation), **Parallel Plot** | `Graph > Scatterplot 3D`, `Graph > Scatter Plot Matrix`, `Graph > Bubble Plot`, `Graph > Graph Builder`: drag **all vars together onto `X`** → Parallel Plot icon → **`Shift-Click ▼ Graph Builder > Parallel Axis Merging > Never`** |

### 3.2 Reading Key Plots & Their Known Weaknesses

1. **Outlier Boxplot vs. Quantile Boxplot** `[Buch 3.1.1, Book pp. 68–70]`:
   - Box spans $[Q_1, Q_3]$ (width = $\text{IQR}$, middle 50%); center line = Median ($Q_2$).
   - **Outlier Boxplot whiskers (*Antennen*):** End at the furthest **observed point** still inside $[Q_1 - 1.5\,\text{IQR},\; Q_3 + 1.5\,\text{IQR}]$. Includes **Mittelwertsraute** ($\bar{x}$ + 95%-CI) and **rote Klammer** (*Shortest Half*).
   - **Quantile Boxplot:** Whiskers extend strictly to $\min$ and $\max$, with extra ticks marking the **10% and 90% quantiles** (7 quantiles displayed).
2. **Pie Chart (**Kreisdiagramm / Tortendiagramm**) Weaknesses** `[Buch 3.1.3, Book pp. 77–78]`:
   - Small proportions become unreadable, clarity collapses beyond 4–5 categories, similar slice angles are hard to compare visually, and 3D pie effects distort area perception. Prefer bar charts, Pareto charts, or mosaic plots.
3. **Bar Chart of Means & Choropleth Map Pitfalls:**
   - A bar chart showing only group means has **low information density** (*geringe Informationsdichte*, `Buch` Book p. 91) — it hides sample size $n$, spread, skewness, and outliers (prefer grouped boxplots or variability charts).
   - A **Choroplethenkarte** (*Choropleth Map*) suffers from **area distortion**: geographically large, sparsely populated regions visually dominate smaller dense regions (`Buch` Book p. 104, `US2016.jmp`).
4. **Variability Chart (**Variabilitätsdiagramm**)** `[Buch 3.2.2, Book pp. 93–97]`:
   - Splits total spread into **within variation** (*innerhalb der Gruppen*), **between variation** (*zwischen den Gruppen*), and **variation over time** (*über die Zeit*), displaying individual points/boxplots alongside a separate subgroup standard-deviation panel.
5. **2D Mosaic Plot (**Mosaik-Diagramm**)** `[Buch 3.2.3, Book pp. 97–99]`:
   - Column widths reflect marginal shares of $X$; stacked tile heights reflect conditional shares of $Y$ given $X$. Equal heights across columns signal independence.
6. **Parallel Plot (**Parallelkoordinaten-Diagramm**)** `[Buch 3.3.3, Book pp. 109–111]`:
   - Parallel lines between adjacent vertical axes signal **strong positive correlation**; many crossing lines signal a **weak or negative correlation** (e.g., `SpanishWines.jmp` shows many crossings even at $r = +0.4168$, while a clean symmetric X-pattern indicates strong negative correlation).

### 3.3 Covariance, Pearson's $r$, and Spearman's $\rho$ (**Kovarianz und Korrelation**)

1. **Sample Covariance (**Stichproben-Kovarianz**):**
   $$s_{XY} = \frac{1}{n-1}\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})$$
   - Quadrants I & III relative to $(\bar{x}, \bar{y})$ contribute positively; II & IV negatively; $s_{XX} = s_X^2$.
   - **Limitation:** Unit-dependent — magnitude cannot be interpreted directly.

2. **Pearson's Correlation Coefficient (**Korrelationskoeffizient nach Pearson**):**
   $$r_{XY} = \frac{s_{XY}}{s_X \cdot s_Y} = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^n (x_i - \bar{x})^2}\sqrt{\sum_{i=1}^n (y_i - \bar{y})^2}} \in [-1, 1]$$
   - Dimensionless and symmetric ($r_{XY} = r_{YX}$).
   - $|r_{XY}| = 1 \iff$ exact non-constant linear relationship $y = ax + b$ ($a \neq 0$). $r_{XY} = 0 \implies$ **unkorreliert** (no *linear* relationship — nonlinear relations can still be exact!).
   - Under linear transformation $z = ay + b$ ($a \neq 0$): $r_{XZ} = +r_{XY}$ if $a > 0$, $r_{XZ} = -r_{XY}$ if $a < 0$.
   - In JMP's `Multivariate` scatterplot matrix, **Dichteellipsen** (*density ellipses*) appear circular when $r \approx 0$ and elongated as $|r| \to 1$.

3. **Spearman's Rank Correlation (**Rangkorrelationskoeffizient nach Spearman**, $\rho$):**
   - **Recipe:** Rank all $x_i$ (averaged ranks for ties), rank all $y_i$, then compute Pearson's $r$ on the rank vectors.
   - Detects any **monotonic** relationship, handles **ordinal** data, and resists extreme outliers.
   - **JMP Click-Path:** `Analyze > Multivariate Methods > Multivariate` → `Y, Columns` → `OK` → `▼ Multivariate > Nonparametric Correlations > Spearman's ρ` (and `▼ > Covariance Matrix` for $s_{XY}$).

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 (Whisker Length in Outlier Boxplots):** Whiskers stop at the **furthest actual observation inside** $[Q_1 - 1.5\,\text{IQR},\; Q_3 + 1.5\,\text{IQR}]$ — NOT at the theoretical fence values!
> - **Trap 2 ("$r = 0$ Means Independent"):** False! $r = 0$ means only **no linear relationship** (`y = (x-5)^2` gives $r = -0.0955$). Always inspect the scatterplot!
> - **Trap 3 (Interpreting Covariance Magnitude):** Covariance scales with units; only $r_{XY} \in [-1, 1]$ measures standardized linear strength.
> - **Trap 4 (Concluding Causality from High $r$):** High $r$ never proves $X \to Y$ (could be $Y \to X$, a **Confounder**, or pure chance).
> - **Trap 5 (Misreading Crossing Lines in a Parallel Plot):** Many crossing lines indicate a **weak OR negative** correlation — NOT automatically a strong negative correlation!
> - **Trap 6 (Using Pearson $r$ on Ordinal Data or Severe Outliers):** Prefer **Spearman's $\rho$** (a big gap between $r$ and $\rho$ flags nonlinearity or outliers).

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do** | `blatt05.pdf` — A3a, A3b | `Sauerstoff.jmp` *(inside `BuchMeintrupData.zip`)* (JMP) | `Analyze > Multivariate Methods > Multivariate`, interpreting signs of Pearson's $r$, computing & comparing `Spearman's ρ` vs. Pearson's $r$ | No |
| **Must-Do** | `Woche 4` interactive exploration | `AL_Europa.jmp` (JMP) | Choropleth maps (`Graph Builder > Map Shape` + `Color` + `Wrap` by year), grouped boxplots, and multivariate views of European unemployment | No |
| **Recommended** | `StaPra_Blatt01.pdf` — A1g, A1i | `Fitness.jmp` (JMP) | Scatterplot with regression line (`Fit Y by X > Fit Line`) & grouped bar charts (`Graph Builder`) | No |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. You have 1 categorical variable (`Plant`) and 1 continuous variable (`Yield`), and you want to see both subgroup distributions and compare standard deviations across production lines. Which JMP plot is purpose-built for this?
> A **Variabilitätsdiagramm** (*Variability Chart*) via `Analyze > Quality and Process > Variability/Attribute Gauge Chart`, which shows individual points/boxplots alongside a separate standard-deviation panel.

> [!question]- 2. Two variables satisfy $y = (x - 5)^2$ (`Buch` Sec. 3.2.1, p. 85). Roughly what is Pearson's $r$, and why?
> $r \approx 0$ ($r = -0.0955$) because Pearson's $r$ measures **only linear** correlation; the negative and positive slopes on the two halves of the parabola cancel out.

> [!question]- 3. In a JMP Parallel Plot, what do parallel lines vs. many crossing lines between two adjacent axes tell you?
> Parallel lines indicate **strong positive correlation**; many crossing lines indicate a **weak or negative correlation** (with a clean symmetric X-crossing signaling strong negative correlation).

> [!question]- 4. How does a JMP Quantile Boxplot differ from the default Outlier Boxplot?
> The **Outlier Boxplot** stops whiskers at the furthest data points inside Tukey's $1.5\cdot\text{IQR}$ fences and marks outliers as dots (plus Mean Diamond & red shortest-half bracket); the **Quantile Boxplot** extends whiskers strictly to $\min$ and $\max$ and displays **7 quantiles** (adding the **10% and 90% quantiles**).

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **Balkendiagramm** | Bar chart | Gapped bars for categorical variables (low info density if showing only group means) |
| **Choroplethenkarte / Landkarte** | Choropleth map | Geographic regions colored by a metric (`Graph Builder > Map Shape`; watch area distortion) |
| **Dichteellipse** | Density ellipse | Oval in JMP Multivariate scatterplots: circular $\approx$ weak $r$, elongated $\approx$ strong $r$ |
| **Dot Plot** | Dot plot | Discrete univariate plot (`Graph Builder`: `X` only + `Jitter Side > Positive`) preserving individual points & $n$ |
| **Histogramm / Klassenbreite** | Histogram / Bin width | Touching bars for 1 continuous variable ($\approx\sqrt{n}$ bins; shape depends on **Klassenbreite**) |
| **Kontingenztabelle / Vierfeldertafel** | Contingency table / 2×2 table | Cross-tabulation of 2 categorical variables (counts, total%, row%, col%) |
| **Korrelationskoeffizient (Pearson $r$)** | Pearson correlation coefficient | $r_{XY} = s_{XY}/(s_X s_Y) \in [-1,1]$; dimensionless measure of **linear** association |
| **Kovarianz** | Sample covariance ($s_{XY}$) | Unstandardized linear co-movement; unit-dependent |
| **Kreisdiagramm (Tortendiagramm)** | Pie chart | Univariate categorical chart; avoid for $>4\text{–}5$ levels, small/similar slices, or 3D |
| **Mittelwertsraute** | Mean diamond | Diamond inside JMP Outlier Boxplot showing $\bar{x}$ and 95%-CI |
| **Mosaik-Diagramm** | Mosaic plot | Area-proportional visual display of a contingency table (1D or 2D) |
| **Outlier-Boxplot / Quantil-Boxplot** | Outlier boxplot / Quantile boxplot | Whiskers inside $1.5\cdot\text{IQR}$ fences + outlier dots vs. whiskers strictly to min/max + 10%/90% quantiles |
| **Parallel Plot** | Parallel coordinates plot | Multivariate plot: parallel lines $\implies +r$, many crossing lines $\implies$ weak or negative correlation |
| **Pareto-Diagramm** | Pareto chart | Categorical bar chart sorted descending + cumulative percentage line (80/20 rule) |
| **Rangkorrelationskoeffizient (Spearman $\rho$)** | Spearman rank correlation | Pearson $r$ on ranks; captures any **monotonic** relation (quantitative or ordinal) |
| **Rote Klammer (Shortest Half)** | Red bracket (shortest half) | Shortest interval containing 50% of observations in JMP Outlier Boxplot |
| **Stabdiagramm** | Stick plot | Thin vertical needles for discrete quantitative counts (`Graph Builder > Bar > Bar Style: Needle`) |
| **Streudiagramm (-Matrix)** | Scatterplot (matrix) | Visualizes 2 (or pairwise $p$) continuous variables; mandatory check alongside $r$ |
| **Unkorreliert** | Uncorrelated ($r_{XY} = 0$) | Zero *linear* association (nonlinear relationship may still exist!) |
| **Variabilitätsdiagramm** | Variability chart | Multi-level grouped plot separating within-, between-, and over-time variation |
