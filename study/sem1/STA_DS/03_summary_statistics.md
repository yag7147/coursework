---
course: STA_DS
semester: sem1
chapter: 03
title: Summary Statistics (Location, Spread, Quantiles & Shape)
german_title: "Woche 3: Kapitel 2 Statistische Kennzahlen"
exam_relevance: high
status: up_to_date
last_condensed: 2026-12-12
tags:
  - sta_ds
  - sem1
---

# 03 — Summary Statistics: Location, Spread, Quantiles & Shape (Woche 3: Kapitel 2 Statistische Kennzahlen)

> **Sources:** [blatt03.pdf](../../../originals/sem1/STA_DS/Woche%203%EF%BC%9A%20Kapitel%202%20Statistische%20Kennzahlen/blatt03.pdf) (pp. 1–3), [blatt04.pdf](../../../originals/sem1/STA_DS/Woche%203%EF%BC%9A%20Kapitel%202%20Statistische%20Kennzahlen/blatt04.pdf) (pp. 1–2), [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=33) (Chapter 2, Book pp. 27–63 / PDF pp. 33–69 — lookup only); Dataset: `Studienalltag.xlsx`
> **Exam Relevance:** `High (Hand Calculation + JMP Summary Statistics)` | **Last Condensed:** `2026-12-12`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

Week 3 covers every core descriptive statistic needed for hand calculations in the 90-minute `STA_DS` exam and for interpreting JMP's `Analyze > Distribution` output in `STAPRA_DS`. Descriptive measures answer four questions about a sample: **Where is the center?** (**Lagemaße**: mode, median, arithmetic/stratified/geometric/trimmed mean), **Where do specific percentiles and outliers sit?** (**Quantile & Ausreißer**: linear interpolation $q=p(n+1)$, Tukey's $1.5\cdot\text{IQR}$ fences, and $z$-score thresholds), **How wide is the spread?** (**Streuungsmaße**: range, IQR, MAD, variance $s^2$, SD $s$, CV), and **What shape is the distribution?** (**Formmaße**: skewness and excess kurtosis). Knowing **which statistic fits which measurement scale**, how linear transformations $y=ax+b$ affect each measure, and why robust measures (median, IQR, trimmed mean) resist outliers while $\bar{x}$, $s$, and $z$-scores get distorted is the highest-yield exam skill in Chapter 2.

```mermaid
flowchart TD
    A["Inspect Variable Scale (Skala)"] --> B{"Nominal?"}
    B -- Yes --> C["Mode & Frequencies only"]
    B -- No --> D{"Ordinal?"}
    D -- Yes --> E["Mode, Median & Quantiles"]
    D -- No --> F["Quantitative: Mean, SD, IQR, Quantiles, Skewness & Kurtosis"]
    F --> G{"Skewed or Outliers?"}
    G -- Yes --> H["Report Median, Trimmed Mean & IQR (Robust)"]
    G -- No --> I["Report Mean & SD (Classical)"]
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets:**
> - **Frequencies** (**Absolute & Relative Häufigkeit**): For level $a_j$ occurring $f_j$ times out of $n$: relative frequency $r_j = \frac{f_j}{n}$ ($\sum f_j = n$, $\sum r_j = 1$). From a frequency table, $\bar{x} = \sum_{j=1}^k a_j \frac{f_j}{n}$ (`Analyze > Distribution` with `Freq` role).
> - **Quantile Formula (Meintrup & JMP):** Sort data to order statistics $x_{(1)} \le \dots \le x_{(n)}$, compute position $q = p(n+1) = a + f$ ($a \in \mathbb{N}, 0 \le f < 1$), then linearly interpolate:
>   $$c_p = (1 - f)\cdot x_{(a)} + f\cdot x_{(a+1)} \qquad (c_0 = x_{\min},\; c_1 = x_{\max})$$
> - **Two Outlier Rules:**
>   1. **Tukey IQR Criterion (robust):** $\text{IQR} = Q_3 - Q_1$; regular range $[U, O] = [Q_1 - 1.5\cdot\text{IQR},\; Q_3 + 1.5\cdot\text{IQR}]$. Outlier if $x_i < U$ or $x_i > O$.
>   2. **$z$-Score Criterion (non-robust, $s > 0$):** $z_i = \frac{x_i - \bar{x}}{s}$; $|z_i| > 2$ = **unüblich** (*unusual / potential outlier*), $|z_i| > 3$ = **extremer Ausreißer** (*extreme outlier*).
> - **Sample Variance & SD (with $n-1$ DF):** $s^2 = \frac{1}{n-1}\sum_{i=1}^n (x_i - \bar{x})^2 = \frac{1}{n-1}\left(\sum_{i=1}^n x_i^2 - n\bar{x}^2\right)$, $s = \sqrt{s^2}$ ($s^2 = 0 \iff$ all $x_i$ identical), and **Coefficient of Variation** $\text{CV} = \frac{s}{\bar{x}}$.
> - **Linear Transformation Rules ($y = ax + b$):** $\bar{y} = a\bar{x} + b$, $s_y^2 = a^2 s_x^2$, $s_y = |a| s_x$. Notice: adding $+b$ leaves $s$ unchanged but **changes $\text{CV}$**; pure positive scaling ($a > 0, b = 0$) leaves **$\text{CV}$ unchanged**.
> - **Skewness Position Rules (Unimodal):** Right-skewed (**rechtsschief / linkssteil**, $S_F > 0$): $\bar{x} > x_{\text{med}} > x_{\text{mod}}$. Left-skewed (**linksschief / rechtssteil**, $S_F < 0$): $\bar{x} < x_{\text{med}} < x_{\text{mod}}$. Symmetric: $\bar{x} \approx x_{\text{med}} \approx x_{\text{mod}}$.
> - **JMP Click-Path:** `Analyze > Distribution` → `▼ Summary Statistics > Customize Summary Statistics` (tick `Median`, `Trimmed Mean` + **`Enter trimmed mean percent`**, `Geometric Mean`, `CV`, `Skewness`, `Kurtosis`, `Interquartile Range`).

---

## 3. Full Self-Contained Explanation

### 3.1 Frequencies & Measures of Location (**Häufigkeiten und Lagemaße**)

- **Frequency Table** (**Häufigkeitstabelle**, `Buch` Book p. 29): Summarizes categorical or discrete data via **absolute Häufigkeit** ($f_j$, count of level $a_j$; $\sum_j f_j = n$) and **relative Häufigkeit** ($f_j / n$; $\sum_j f_j / n = 1$). In JMP, pass the count column into the **`Freq`** role of `Analyze > Distribution` (`Buch` Book p. 36).

| Measure (**Lagemaß**) | Formula | Valid Scales | Robust? | When to Use |
|:----------------------|:--------|:-------------|:-------:|:------------|
| **Modus / Modalwert** ($x_{\text{mod}}$, *Mode*) | Most frequent level / value (can be **bimodal / multimodal**) | Nominal, Ordinal, Quantitative | Yes | Only valid location measure for nominal data |
| **Median / Zentralwert** ($x_{\text{med}}$ or $\text{Me}$) | Middle value $c_{0.50}$: $x_{((n+1)/2)}$ if $n$ odd; $\frac{1}{2}(x_{(n/2)} + x_{(n/2+1)})$ if $n$ even *(for ordinal data with even $n$, averaging two distinct categories is undefined!)* | Ordinal, Quantitative | **Yes** | Skewed distributions (income, rent, commute times) or outliers; minimizes $\sum \lvert x_i - c \rvert$ |
| **Arithmetisches Mittel** ($\bar{x}$, *Mean*) | Raw: $\bar{x} = \frac{1}{n}\sum_{i=1}^n x_i$<br>Grouped freq: $\bar{x} = \sum_{j=1}^k a_j \frac{f_j}{n}$ | Quantitative *(ordinal only if equal spacing assumed)* | **No** | Symmetric quantitative data; satisfies **Schwerpunkteigenschaft** $\sum_{i=1}^n (x_i - \bar{x}) = 0$ |
| **Arithmetisches Mittel bei Schichtenbildung** (*Stratified Mean*) | For disjoint strata ($\sum_{j=1}^k n_j = n$):<br>$\bar{x} = \frac{1}{n}\sum_{j=1}^k n_j \bar{x}_j = \sum_{j=1}^k \frac{n_j}{n}\bar{x}_j$ | Quantitative (grouped) | No | Combining subgroup means of different sizes $n_j$. Simple average $\frac{1}{k}\sum \bar{x}_j$ is valid **only** when all $n_j$ are equal! |
| **Geometrisches Mittel** ($\bar{x}_g$, *Geometric Mean*) | $\bar{x}_g = \sqrt[n]{x_1 \cdot x_2 \cdots x_n} = \left(\prod_{i=1}^n x_i\right)^{1/n}$ ($x_i > 0$) | Quantitative positive factors | Moderate | Multiplicative growth factors $x_i = B_i / B_{i-1} = 1 + r_i$ (e.g., DAX 2000–2025 $\bar{x}_g = 1.0496 \implies 4.96\%/\text{yr}$, `Buch` Ex. 2.1.12) |
| **Getrimmtes Mittel** ($\bar{x}_{t,\alpha}$, *Trimmed Mean*) | For $\alpha \in [0, 0.5)$ with $n - 2k > 0$, cut $k = \lceil n\cdot \alpha \rceil$ smallest & largest values: $\bar{x}_{t,\alpha} = \frac{1}{n-2k}\sum_{i=k+1}^{n-k} x_{(i)}$ | Quantitative | **Yes** | Compromise between $\bar{x}$ and $x_{\text{med}}$: drops extreme tails while keeping central precision (e.g., `TourDeFrance.jmp`, $n=21, \alpha=10\% \implies k=3$, $\bar{x}_{t,0.1}=183$, `Buch` Ex. 2.1.14) |

### 3.2 Quantiles & Outlier Detection (**Quantile und Ausreißer**)

1. **Order Statistics** (**Ordnungsstatistik**) **& Quantiles:**
   Sort $x_1, \dots, x_n$ into $x_{(1)} \le x_{(2)} \le \dots \le x_{(n)}$ ($x_{(1)} = x_{\min}$, $x_{(n)} = x_{\max}$).
   For any $0 < p < 1$, compute $q = p(n + 1) = a + f$ (integer part $a$, fractional part $0 \le f < 1$) and interpolate:
   $$c_p = (1 - f)\cdot x_{(a)} + f\cdot x_{(a+1)}$$
   Key quartiles: $Q_1 = c_{0.25}$ (**erstes Quartil**), $Q_2 = c_{0.50} = x_{\text{med}}$ (**Median**), $Q_3 = c_{0.75}$ (**drittes Quartil**).

2. **Comparing Tukey IQR vs. $z$-Score Outlier Criteria:**

| Criterion | Formula & Thresholds | Strength | Weakness |
|:----------|:---------------------|:---------|:---------|
| **Tukey IQR Criterion** | $\text{IQR} = Q_3 - Q_1$; $U = Q_1 - 1.5\cdot\text{IQR}$, $O = Q_3 + 1.5\cdot\text{IQR}$. Outlier if $x_i < U$ or $x_i > O$. (Regular span $= 4\cdot\text{IQR}$.) | **Robust** — quartiles are unaffected by extreme values; directly drawn by JMP Outlier Boxplots | Does not separate "mild" vs. "extreme" tiers |
| **$z$-Score Criterion** | For $s > 0$: $z_i = \frac{x_i - \bar{x}}{s}$; **unüblich** if $\lvert z_i \rvert > 2$; **extremer Ausreißer** if $\lvert z_i \rvert > 3$ | Dimensionless; lets you compare scores across different scales | **Self-masking (*Selbstkaschierung*)**: one extreme outlier inflates $\bar{x}$ and $s$, shrinking its own $z$-score! `[Buch 2.3, Ex. 2.3.1]` |

*(Note: $z$-standardization always produces $\bar{z} = 0$ and $s_z = 1$, provable directly via linear transformation $z_i = \frac{1}{s} x_i - \frac{\bar{x}}{s}$.)*

### 3.3 Measures of Spread (**Streuungsmaße**)

| Measure (**Streuungsmaß**) | Formula | Unit | Robust? | Key Exam Notes |
|:---------------------------|:--------|:-----|:-------:|:---------------|
| **Spannweite** ($R$, *Range*) | $R = x_{\max} - x_{\min}$ | Same as $x$ | No | Uses only 2 observations; hyper-sensitive to outliers |
| **Interquartilsabstand** ($\text{IQR}$) | $\text{IQR} = Q_3 - Q_1$ | Same as $x$ | **Yes** | Width of middle 50% of data; standard companion to Median |
| **Mittlere absolute Abweichung** (*MAD*) | Around median: $\text{MAD} = \frac{1}{n}\sum_{i=1}^n \lvert x_i - x_{\text{med}} \rvert$<br>Around mean: $\overline{\text{MAD}} = \frac{1}{n}\sum_{i=1}^n \lvert x_i - \bar{x} \rvert$ | Same as $x$ | Moderate | Always $\text{MAD} \le \overline{\text{MAD}}$ (`Buch` Book p. 50). **Warning:** JMP's `Median Absolute Deviation` is the *median* of $\lvert x_i - x_{\text{med}} \rvert$, NOT the mean! |
| **Stichprobenvarianz** ($s^2$, *Sample Variance*) | $s^2 = \frac{1}{n-1}\sum_{i=1}^n (x_i - \bar{x})^2 = \frac{1}{n-1}\left(\sum_{i=1}^n x_i^2 - n\bar{x}^2\right)$ | Unit$^2$ | No | Denominator $n-1$ (**Freiheitsgrade**) ensures unbiasedness (**Erwartungstreue**); $s^2 = 0 \iff$ all values equal |
| **Standardabweichung** ($s$, *Std Dev*) | $s = \sqrt{s^2}$ | Same as $x$ | No | Special case $n=2$: $s = \frac{R}{\sqrt{2}} = \frac{\lvert x_1 - x_2 \rvert}{\sqrt{2}}$ |
| **Variationskoeffizient** ($\text{CV}$) | $\text{CV} = \frac{s}{\bar{x}}$ (often reported in %) | **Unitless** | No | Compares relative spread across different units or scales; unreliable when $\bar{x} \approx 0$ |

**Linear Transformation Summary ($y = ax + b$):**
- $\bar{y} = a\bar{x} + b$
- $s_y^2 = a^2 s_x^2 \implies s_y = |a| s_x$ (additive shift $b$ leaves variance/SD/IQR/range unchanged!)
- $\text{CV}_y = \frac{|a| s_x}{a\bar{x} + b}$: invariant under pure positive scaling ($a > 0, b = 0$), changes under any nonzero additive shift ($b \neq 0$).

### 3.4 Measures of Shape (**Formmaße: Schiefe und Wölbung**)

1. **Skewness** (**Schiefe**):
   - **Pearson's Skewness** (hand-calculation rule of thumb):
     $$S_P = \frac{3(\bar{x} - x_{\text{med}})}{s}$$
   - **Fisher's Skewness** (exact standard used by JMP, requires $n \ge 3$):
     $$S_F = \frac{n}{(n-1)(n-2)}\sum_{i=1}^n z_i^3 = \frac{n}{(n-1)(n-2)}\sum_{i=1}^n \left(\frac{x_i - \bar{x}}{s}\right)^3$$
   - **Interpretation & Sign Mnemonic:**
     - $S > 0$: **rechtsschief (linkssteil)** — long tail points **right** (positive side); $\bar{x} > x_{\text{med}} > x_{\text{mod}}$ (e.g., German gross income 2024: mean $50{,}250\,\text{€}$ vs. median $43{,}750\,\text{€}$, `Buch` Ex. 2.4.1).
     - $S < 0$: **linksschief (rechtssteil)** — long tail points **left** (negative side); $\bar{x} < x_{\text{med}} < x_{\text{mod}}$.
     - $S \approx 0$: **symmetrisch** — $\bar{x} \approx x_{\text{med}} \approx x_{\text{mod}}$.

2. **Excess Kurtosis** (**Wölbung / Kurtosis**, requires $n \ge 4$):
   Built from the 4th power of $z$-scores (amplifying $|z_i| > 2$ extremes), standardized so the normal distribution has $K = 0$:
   $$K = \frac{n(n+1)}{(n-1)(n-2)(n-3)}\sum_{i=1}^n \left(\frac{x_i - \bar{x}}{s}\right)^4 - \frac{3(n-1)^2}{(n-2)(n-3)}$$
   - $K = 0$: Tail weight matches a Normal distribution.
   - $K > 0$: **Schwere Ränder** (*heavy tails*) — strong tendency for extreme values/outliers (e.g., `Kevlar.jmp` $K = 4.545$, `Buch` Ex. 2.4.4).
   - $K < 0$: **Leichte / dünne Ränder** (*light tails*) — extreme deviations occur less often than in a Normal distribution (e.g., drifting manufacturing process mixture, `ProductionQuality.jmp` $K = -1.168$, `Buch` Ex. 2.4.5).

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 (Averaging Growth Rates Arithmetically):** Taking the arithmetic mean of sequential percentage returns overstates true compound growth! Always convert returns $r_i$ to growth factors $1 + r_i$ and compute the **geometrisches Mittel** (`Buch` Ex. 2.1.12).
> - **Trap 2 (Unweighted Average of Group Means):** Taking $\frac{1}{k}\sum \bar{x}_j$ when subgroup sizes $n_j$ differ gives the **wrong** overall mean. Always weight by $n_j / n$ (`Buch` Sec. 2.1.4).
> - **Trap 3 (JMP's `Median Absolute Deviation` vs. Textbook MAD):** Textbook MAD is the **mean** of $|x_i - x_{\text{med}}|$, whereas JMP's `Median Absolute Deviation` computes the **median** of $|x_i - x_{\text{med}}|$.
> - **Trap 4 (Self-Masking in $z$-Scores):** An extreme outlier can fail $|z_i| > 3$ because it pulls $\bar{x}$ toward itself and inflates $s$ (`Buch` Ex. 2.3.1: salary $110\text{k}$ has $z = 2.96 < 3$). Always check outliers with the robust **Tukey IQR** rule too.
> - **Trap 5 (Mean of Coded Ordinal Scales):** Computing an arithmetic mean on coded ordinal scales (e.g., `1–5` ratings or `A–F` grades) is only meaningful if equal spacing between adjacent categories is assumed (`Buch` Ex. 2.1.8).
> - **Trap 6 (Right-Skewed vs. Left-Steep Terminology):** **Rechtsschief = linkssteil** (tail to the right, $S > 0$). **Linksschief = rechtssteil** (tail to the left, $S < 0$).

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do** | `blatt03.pdf` — A2, A3, A4 | Pen & calculator | Hand computation of mean/median sensitivity, $q=p(n+1)$ quantiles + Tukey fences, range/MAD/variance/SD/CV | No |
| **Must-Do** | `blatt03.pdf` — A5, A6, A7, A9, A10 | Pen & calculator | Stratified mean, linear transformations ($ax+b$ effect on $\bar{x}, s, \text{CV}$), geometric mean on returns, $z$-score comparison + outlier check, Pearson skewness & mean vs. median choice | No |
| **Must-Do** | `blatt04.pdf` — A1, A2, A3, A6 | `Studienalltag.xlsx` (JMP) | Identifying the ordinal column & setting `Value Order`, `Customize Summary Statistics`, missing values in `Miete`, Tukey vs. $z$-score formula column (`(:Miete - Col Mean(:Miete))/Col Std Dev(:Miete)`), `Rows > Exclude`, comparing skewness & negative kurtosis | No |
| **Recommended** | `blatt03.pdf` — A1, A8, A11, A12 | Pen & calculator | Nominal frequencies/mode, trimmed mean, 2 short algebraic proofs ($\sum(x_i-\bar{x})=0$, $z$-score mean 0 & SD 1), ordinal coding assumption | No |
| **Recommended** | `blatt04.pdf` — A4, A5, A7 | `Studienalltag.xlsx` (JMP) | `Tables > Summary` for stratified mean verification, 10% `Trimmed Mean`, unit-scaling check on $\bar{x}, s, \text{CV}$ | No |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. If a constant $+1000$ is added to every observation in a positive sample (`Buch` Sec. 2.3, p. 54), what happens to the mean $\bar{x}$, standard deviation $s$, and coefficient of variation $\text{CV}$?
> $\bar{x}$ increases by $+1000$; $s$ stays **unchanged** (an additive shift does not alter spread); $\text{CV} = s/\bar{x}$ **decreases** sharply because the denominator $\bar{x}$ grows while $s$ stays constant.

> [!question]- 2. For $n = 10$ sorted values (`Buch` Ex. 2.2.2), what positions $q$ give $Q_1$ and $c_{0.80}$ under Meintrup's linear interpolation rule?
> $q = p(n+1)$: for $Q_1$, $q = 0.25 \times 11 = 2.75 \implies 0.25\,x_{(2)} + 0.75\,x_{(3)}$; for $c_{0.80}$, $q = 0.80 \times 11 = 8.8 \implies 0.2\,x_{(8)} + 0.8\,x_{(9)}$.

> [!question]- 3. Why can a clearly extreme outlier (e.g., `110k` among salaries `28k–42k` in `Buch` Ex. 2.3.1) still have $|z_i| < 3$?
> Because $\bar{x}$ and $s$ are non-robust: the extreme outlier pulls $\bar{x}$ upward and dramatically inflates $s$, masking its own $z$-score (**Selbstkaschierung**).

> [!question]- 4. In Germany (2024, `Buch` Ex. 2.4.1), mean gross income is $50{,}250\,\text{€}$ while median income is $43{,}750\,\text{€}$. What is the skewness direction, and why do unions prefer the median while employers often cite the mean?
> Since $\bar{x} > x_{\text{med}}$, income is **rechtsschief (linkssteil)** ($S > 0$). Both figures are correct: the **Median** shows the 50% midpoint unaffected by ultra-high earners, while the **Mean** reflects total economic output per earner.

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **Absolute / Relative Häufigkeit** | Absolute / Relative frequency | $f_j$ ($\sum f_j = n$) and $f_j / n$ ($\sum f_j/n = 1$) in a **Häufigkeitstabelle** |
| **Arithmetisches Mittel** | Arithmetic mean ($\bar{x}$) | Non-robust center for quantitative data; satisfies **Schwerpunkteigenschaft** $\sum (x_i - \bar{x}) = 0$ |
| **Arithmetisches Mittel bei Schichtenbildung** | Stratified / pooled mean | $\bar{x} = \sum \frac{n_j}{n}\bar{x}_j$ for disjoint subgroups |
| **Ausreißergrenzen nach Tukey** | Tukey outlier fences | $[Q_1 - 1.5\cdot\text{IQR},\; Q_3 + 1.5\cdot\text{IQR}]$; basis of Outlier Boxplot |
| **Formmaße** | Measures of shape | Skewness (**Schiefe**) and Kurtosis (**Wölbung**) |
| **Freiheitsgrade** | Degrees of freedom | $n - 1$ in denominator of sample variance $s^2$ |
| **Geometrisches Mittel** | Geometric mean ($\bar{x}_g$) | $n$-th root of product; mandatory for average growth factors/returns |
| **Getrimmtes Mittel** | Trimmed mean ($\bar{x}_{t,\alpha}$) | Mean after dropping $k = \lceil n\alpha\rceil$ values from both ends |
| **Interquartilsabstand (IQR)** | Interquartile range | $Q_3 - Q_1$; robust spread of middle 50% of observations |
| **Lagemaße** | Measures of location / center | Mode, median, arithmetic/stratified/geometric/trimmed mean |
| **Linksschief (rechtssteil)** | Left-skewed ($S < 0$) | Long left tail; $\bar{x} < x_{\text{med}} < x_{\text{mod}}$ |
| **Median (Zentralwert)** | Median ($x_{\text{med}}$, $\text{Me}$, $Q_2$) | Robust 50% quantile ($c_{0.50}$); minimizes $\sum \lvert x_i - c \rvert$ |
| **Mittlere absolute Abweichung (MAD)** | Mean absolute deviation | $\frac{1}{n}\sum \lvert x_i - x_{\text{med}} \rvert$ (distinct from JMP's Median Absolute Deviation!) |
| **Modus (Modalwert)** | Mode ($x_{\text{mod}}$) | Most frequent category/value; only location measure for nominal data |
| **Ordnungsstatistik** | Order statistics | Sorted sample $x_{(1)} \le \dots \le x_{(n)}$ |
| **Quantil / Quartil** | Quantile ($c_p$) / Quartile ($Q_1, Q_2, Q_3$) | Computed via $q = p(n+1)$ with linear interpolation |
| **Rechtsschief (linkssteil)** | Right-skewed ($S > 0$) | Long right tail; $\bar{x} > x_{\text{med}} > x_{\text{mod}}$ |
| **Schiefe (Pearson / Fisher)** | Skewness ($S_P$ / $S_F$) | $S_P = 3(\bar{x}-x_{\text{med}})/s$; $S_F$ uses 3rd power of $z$-scores ($n \ge 3$) |
| **Schwerpunkteigenschaft** | Center-of-gravity property | $\sum_{i=1}^n (x_i - \bar{x}) = 0$ (deviations from arithmetic mean always sum to $0$) |
| **Spannweite** | Range ($R$) | $x_{\max} - x_{\min}$; simple but non-robust |
| **Standardabweichung** | Standard deviation ($s$) | $\sqrt{s^2}$; same unit as original data |
| **Streuungsmaße** | Measures of spread / dispersion | Range, IQR, MAD, variance, standard deviation, CV |
| **Varianz** | Sample variance ($s^2$) | Mean squared deviation from $\bar{x}$ with $n-1$ denominator |
| **Variationskoeffizient (CV)** | Coefficient of variation | $s/\bar{x}$; unitless relative spread (invariant to positive scaling, sensitive to shifts) |
| **Wölbung (Kurtosis)** | Excess kurtosis ($K$) | 4th power of $z$-scores ($n \ge 4$); $K>0$ heavy tails, $K<0$ light tails/drifting process, $K=0$ normal |
| **z-Score / z-Standardisierung** | $z$-score / standardization | $z_i = (x_i - \bar{x})/s$ ($s>0$); mean $0$, SD $1$; $\lvert z \rvert > 2$ unusual, $\lvert z \rvert > 3$ extreme outlier |
