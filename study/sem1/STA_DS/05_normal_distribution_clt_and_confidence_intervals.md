---
course: STA_DS
semester: sem1
chapter: 05
title: Normal Distribution, Central Limit Theorem & Confidence Intervals
german_title: "Woche 5: Normalverteilung und Konfidenzintervalle"
exam_relevance: high
status: up_to_date
last_condensed: 2026-12-12
tags:
  - sta_ds
  - sem1
---

# 05 — Normal Distribution, Central Limit Theorem & Confidence Intervals (Woche 5: Normalverteilung und Konfidenzintervalle)

> **Sources:** [Statistik Normalverteilung und Fehlerbalken (Kap. 4).pdf](../../../originals/sem1/STA_DS/Woche%205%EF%BC%9A%20Normalverteilung%20und%20Konfidenzintervalle/Statistik%20Normalverteilung%20und%20Fehlerbalken%20%28Kap.%204%29.pdf) (pp. 1–16; visually verified), [blatt05.pdf](../../../originals/sem1/STA_DS/Woche%205%EF%BC%9A%20Normalverteilung%20und%20Konfidenzintervalle/blatt05.pdf#page=1) (p. 1)
> **Exam Relevance:** `Very High (Core Theory + Hand Calculations + JMP Normality & CI)` | **Last Condensed:** `2026-12-12`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

Week 5 bridges descriptive statistics to **statistical inference** (**Statistische Inferenz**). Three core engines do all the work: (1) the **normal distribution** (**Normalverteilung**, $N(\mu, \sigma^2)$) with $z$-standardization and the 68–95–99.7 rule, (2) the **Central Limit Theorem** (**Zentraler Grenzwertsatz, ZGWS**), which proves that sample means $\bar{X}$ are approximately normal around $\mu$ with much smaller spread $\text{SE} = \sigma/\sqrt{n}$ regardless of how the individual values are distributed, and (3) **confidence intervals** (**Konfidenzintervalle, KI**) & **error bars** (**Fehlerbalken**), which quantify how precisely $\bar{x}$ estimates $\mu$ (switching from $z$ to $t$ whenever $\sigma$ is unknown). Finally, you learn the **4-step normality check** (histogram/boxplot, skewness/kurtosis, Normal Quantile Plot shapes, and Shapiro-Wilk test) required before applying almost every parametric test in Weeks 6–9.

```mermaid
flowchart LR
    A["Individual Values X (Mean mu, SD sigma)"] --> B["If X ~ N(mu, sigma^2): Single-Value 95% Range = mu +/- 1.96 * sigma (SD)"]
    A --> C["Any Distribution + Large n (ZGWS): X_bar ~ approx N(mu, sigma^2/n)"]
    C --> D["Mean Precision: +/- 1*SE or 95%-CI (x_bar +/- z*sigma/sqrt(n) or t*s/sqrt(n))"]
    D --> E["Link to Testing: Does 95%-CI contain claimed mu_0?"]
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets:**
> - **Normal Density & Standardization:** $X \sim N(\mu, \sigma^2)$ with $f(x) = \frac{1}{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$, symmetric around $\mu$, **inflection points** (**Wendepunkte**) at $\mu \pm \sigma$. Standardize via $z = \frac{x - \mu}{\sigma} \sim N(0,1)$.
> - **Memorize Key Normal Quantiles & 68–95–99.7 Rule:**
>   - $\mu \pm 1\sigma$: **68.27%** ($\approx 68\%$) | $\mu \pm 1.645\sigma$: **90%** | $\mu \pm 1.96\sigma$: **95%** | $\mu \pm 2\sigma$: **95.4%** | $\mu \pm 2.576\sigma$: **99%** | $\mu \pm 3\sigma$: **99.73%**.
> - **Central Limit Theorem (ZGWS) & Standard Error:** Sample mean $\bar{X}$ of $n$ independent observations has $\bar{X} \approx N\!\left(\mu,\; \frac{\sigma^2}{n}\right)$ with **Standardfehler** $\text{SE} = \frac{\sigma}{\sqrt{n}}$. To **halve** SE, multiply $n$ by **$4$**; to divide SE by $k$, multiply $n$ by **$k^2$** `[Kap. 4, pp. 7–8, 16]`.
> - **Three Error-Bar Types (`Kap. 4`, p. 12 — Always Label!):**
>   - **$\pm \text{SD}$** (spread of *individual* observations; does NOT shrink with $n$).
>   - **$\pm 1\cdot\text{SE}$** (precision of $\bar{x}$; roughly **half as wide** as a 95%-CI).
>   - **$\pm 95\%\text{-KI}$** ($\approx \pm 2\cdot\text{SE}$, exact: $\bar{x} \pm t_{0.975;\,n-1}\frac{s}{\sqrt{n}}$; precision of $\mu$ estimate).
> - **Frequentist Meaning of 95% Confidence:** $\mu$ is **fixed**; the **interval is random**. Across many repeated samples, ~95% of computed 95%-CIs cover $\mu$ (19 out of 20) `[Kap. 4, p. 11]`.
> - **JMP Normal Functions (Formula Editor):**
>   - Value $\to$ Probability: `Normal Distribution(x, mu, sigma)` $= P(X \le x)$
>   - Probability $\to$ Value: `Normal Quantile(p, mu, sigma)` $= c_p$ (omit `mu, sigma` for $N(0,1)$).

---

## 3. Full Self-Contained Explanation

### 3.1 The Normal Distribution (**Normalverteilung**) `[Kap. 4, pp. 1–5]`

- **Parameters:** $\mu$ shifts the bell curve left/right; $\sigma$ stretches/compresses it horizontally (and lowers the peak so total area remains $1$).
- **Four Defining Properties:**
  1. Symmetric around $\mu$: $\text{Mean} = \text{Median} = \text{Mode} = \mu$.
  2. **Inflection points** (**Wendepunkte**) at $\mu \pm \sigma$ (curvature changes sign — $\sigma$ is visually readable directly from the curve).
  3. Support is $(-\infty, +\infty)$; tails approach $0$ asymptotically.
  4. **Area under curve = Probability** (no elementary antiderivative $\to$ always compute via $z$-table or JMP).

**Two-Step Hand Calculation Recipe (`blatt05, A1–A2`):**
1. **Find $P(X \le x)$ or $P(X \ge x)$:** Standardize $z = \frac{x - \mu}{\sigma}$ (or $z = \frac{\bar{x} - \mu}{\sigma/\sqrt{n}}$ for a sample mean!). Look up $\Phi(z) = P(Z \le z)$ in the $N(0,1)$ table (or `Normal Distribution(x, mu, sigma)`). For upper tail, compute $1 - \Phi(z)$.
2. **Find cutoff $x$ for probability $p$ (Quantile):** Look up $z_p$ with $\Phi(z_p) = p$ (use symmetry $z_{1-p} = -z_p$ for $p < 0.5$), then un-standardize: $x = \mu + z_p \cdot \sigma$ (or `Normal Quantile(p, mu, sigma)`).

### 3.2 Sample Means & Central Limit Theorem (**Zentraler Grenzwertsatz, ZGWS**) `[Kap. 4, pp. 6–8]`

Regardless of how individual values $X_i$ are distributed (*"Egal, wie die Einzelwerte verteilt sind"*), the sample mean $\bar{X} = \frac{1}{n}\sum_{i=1}^n X_i$ of $n$ independent observations is approximately normal:
$$\bar{X} \;\approx\; N\!\left(\mu,\; \frac{\sigma^2}{n}\right), \qquad \text{SE} = \frac{\sigma}{\sqrt{n}}$$

**ZGWS Sample-Size Rules of Thumb (**Daumenregeln**) `[Kap. 4, p. 7]`:**

| Shape of Individual Data | Practical Minimum $n$ for ZGWS |
|:-------------------------|:-------------------------------|
| Nearly normal (*fast normal*) | $n \ge 5$ often suffices |
| Moderately skewed (*mäßig schief*, typical continuous measurements) | $n \ge 30$ (classic benchmark) |
| Strongly skewed (*sehr schief*, e.g., waiting times) | $n \ge 100$ (safe side) |

*(Classic elevator example `[Kap. 4, p. 6]`: with individual weight $\sigma = 12\text{ kg}$, 33.9% of single riders exceed $80\text{ kg}$, but for a 9-person average $\text{SE} = 12/\sqrt{9} = 4\text{ kg}$, only 10.6% of 9-person groups average over $80\text{ kg}$!)*

### 3.3 Confidence Intervals & Error Bars (**Konfidenzintervalle und Fehlerbalken**) `[Kap. 4, pp. 9–13, 15]`

| Error Bar / Interval Type | Formula | What It Shows & Width Comparison |
|:--------------------------|:--------|:---------------------------------|
| **$\pm \text{SD}$** (or 95% single-value range) | $\bar{x} \pm s$ (95% range: $\mu \pm 1.96\,\sigma$) | Spread of **individual observations** (does NOT shrink with $n$) |
| **$\pm \text{SE}$** | $\bar{x} \pm \frac{s}{\sqrt{n}}$ (or $\frac{\sigma}{\sqrt{n}}$) | Precision of $\bar{x}$ — roughly **half the width** of a 95%-CI! |
| **Mean 95%-CI ($\sigma$ known)** | $\bar{x} \pm z_{1-\alpha/2}\cdot \frac{\sigma}{\sqrt{n}}$ | $90\%: \pm 1.645$, $95\%: \pm 1.96$, $99\%: \pm 2.576$ (higher confidence $\implies$ wider interval) |
| **Mean 95%-CI ($\sigma$ unknown — practice!)** | $\bar{x} \pm t_{1-\alpha/2;\,n-1}\cdot \frac{s}{\sqrt{n}}$ | Automatically shown in `Analyze > Distribution` → `Summary Statistics` as **`Lower 95% Mean`** & **`Upper 95% Mean`** (`Std Err Mean` $= s/\sqrt{n}$) |

- **Replacing $\sigma$ by $s$:** Estimating $\sigma$ from the sample adds extra uncertainty, so $z$ becomes the heavier-tailed **$t$-distribution** (**$t$-Verteilung**) with $n - 1$ degrees of freedom (e.g., for $n = 70$, $t_{0.975;\,69} = 1.995$ vs. $z_{0.975} = 1.96$ `[Kap. 4, p. 11]`).
- **Preview of Hypothesis Testing `[Kap. 4, p. 15]`:** If a claimed value $\mu_0$ lies **inside** the 95%-CI, there is no contradiction with the data; if $\mu_0$ lies **outside**, the data speak against the claim (significant at $\alpha = 5\%$).

### 3.4 Checking Normality: The 4-Step Protocol (**Normalverteilung prüfen**) `[Kap. 4, pp. 13–15; blatt05, A3c]`

Always assess normality using **all four checks together** in `Analyze > Distribution`:

1. **Histogram & Boxplot:** Roughly symmetric and bell-shaped? Is $\text{Median} \approx \text{Mean}$?
2. **Skewness & Kurtosis:** Close to $0$? Rule of thumb: for **$n \le 50$**, $|S_F| \le 1$ and $|K| \le 1$.
3. **Normal Quantile Plot (**Quantildiagramm / QQ-Plot**):** `▼ > Normal Quantile Plot`. Points should hug the diagonal straight line with only random scatter within the dashed confidence bands. In JMP's horizontal `Distribution` layout used throughout Prof. Meintrup's slides (**X-axis = Sample Data, Y-axis = Normal Quantile**, visually verified on `Kap. 4`, pp. 14–15):
   - **Right-skewed (*rechtsschief*, `Exp1`):** Concave-down **arch / bow** curving *above* the diagonal in the middle (steep rise on the left, flattens out to the right).
   - **Left-skewed (*linksschief*, `C-Exp1`):** Concave-up **arch / bow** curving *below* the diagonal in the middle (flattens on the left, steep rise on the right).
   - **Heavy tails (*schwere Ränder*, `t-dist`):** **S-shape** where the **left tail sits ABOVE** the diagonal, the **middle rises steeply**, and the **right tail sits BELOW** the diagonal (extreme values pull far outward horizontally).
   - **Light tails (*leichte Ränder*, `uniform`):** **Reverse S-shape** where the **left tail dips BELOW** the diagonal, the **middle is flatter**, and the **right tail rises ABOVE** the diagonal (truncated ends stay compressed horizontally).
4. **Goodness-of-Fit Test (**Anpassungstest**):** `▼ > Continuous Fit > Normal`, then `▼ Fitted Normal > Goodness of Fit` → **Shapiro-Wilk W Test** ($H_0$: data come from a Normal distribution). A **small $p$-value** (`Prob<W` $< 0.05$) speaks **against** normality (e.g., *Weinpreise* $p = 0.006$); a large $p$-value (e.g., *Körpergröße* $p = 0.50$) gives no objection to normality.

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 (Confusing Individual Spread with Mean Precision):** For $n = 25$ people, the 95%-CI for the *mean* is $\sqrt{25} = 5$ times narrower than the 95% range for *individual* values — NOT 25 times narrower! `[Kap. 4, pp. 12–13; blatt05, A2]`.
> - **Trap 2 (Wrong Sample-Size Scaling for SE):** Cutting $\text{SE}$ by a factor of $3$ (e.g., from $3$ to $1$) requires multiplying $n$ by $3^2 = 9$, NOT $3$ `[Kap. 4, p. 8]`.
> - **Trap 3 (Wrong Interpretation of 95%-CI):** Never say *"There is a 95% probability that $\mu$ lies in $[5.90, 7.26]$."* $\mu$ is fixed! Say: *"The method produces intervals that cover the true $\mu$ in 95% of repeated samples."*
> - **Trap 4 (Unlabeled Error Bars):** Plotting error bars without stating whether they show $\pm \text{SD}$, $\pm \text{SE}$, or $\pm 95\%\text{-KI}$ is a major error — $\pm\text{SD}$ shows data spread, $\pm\text{SE}$ is ~half the width of $\pm 95\%\text{-KI}$ `[Kap. 4, p. 12]`.
> - **Trap 5 (Upper Tail in `Normal Distribution`):** `Normal Distribution(x, mu, sigma)` always returns the **left** tail $P(X \le x)$. For $P(X \ge x)$ (`blatt05, A1a`), always compute `1 - Normal Distribution(x, mu, sigma)`.

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do** | `blatt05.pdf` — A1, A2 | $z$-table / JMP Formula Editor | Computing upper/lower normal probabilities & quantiles (`Normal Distribution` / `Normal Quantile`); contrasting individual probability vs. sample-mean ($n=25$) probability via ZGWS | No |
| **Must-Do** | `blatt05.pdf` — A3c, A3d *(A3a–b mapped in [Ch. 04](04_graphical_representations_and_correlation.md))* | `Sauerstoff.jmp` *(inside `BuchMeintrupData.zip`)* (JMP) | Full 4-step normality protocol (`Normal Quantile Plot`, `Continuous Fit > Normal > Goodness of Fit`), comparing individual 95% range ($\bar{x} \pm 1.96 s$) vs. JMP's 95%-CI for the mean (`Lower/Upper 95% Mean`) | No |
| **Recommended** | `Kap. 4` slides — Quick Checks 1–3 | Self-test (pp. 5, 8, 12–13) | 68–95–99.7 mental math, $\sqrt{n}$ scaling of SE, 5× narrowing of mean CI | Yes (in slides) |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. A study achieves $\text{SE} = 4$ with $n = 15$ measurements. How many measurements are needed to reduce $\text{SE}$ to $2$?
> $n = 4 \times 15 = 60$. Because $\text{SE} = \sigma/\sqrt{n}$, halving $\text{SE}$ requires quadrupling $n$.

> [!question]- 2. When comparing two groups in a bar chart, how do $\pm\text{SD}$, $\pm\text{SE}$, and $\pm 95\%\text{-KI}$ error bars differ?
> $\pm\text{SD}$ shows how widely **individual observations** spread; $\pm\text{SE}$ and $\pm 95\%\text{-KI}$ show how **precisely the mean $\mu$** is estimated, with $\pm 95\%\text{-KI}$ roughly twice as wide as $\pm\text{SE}$. Always label which bar is plotted!

> [!question]- 3. In JMP's horizontal Normal Quantile Plot (`X = Data, Y = Normal Quantile`), what do **heavy tails** (`t-dist`) look like relative to the diagonal line?
> An **S-curve** whose **left tail sits ABOVE** the diagonal line, **middle rises steeply**, and **right tail sits BELOW** the line.

> [!question]- 4. Why does JMP use a $t$-quantile (e.g., $1.995$ at $n=70$) rather than $1.96$ for `Lower/Upper 95% Mean`?
> Because the true population $\sigma$ is unknown and replaced by the sample estimate $s$, introducing extra uncertainty accounted for by the heavier-tailed $t_{n-1}$ distribution.

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **Anpassungstest (Shapiro-Wilk)** | Goodness-of-fit test (Shapiro-Wilk) | Tests $H_0$: data are normal; small `Prob<W` rejects normality |
| **Fehlerbalken** | Error bars | Must always state whether $\pm\text{SD}$, $\pm\text{SE}$, or $\pm 95\%\text{-KI}$ |
| **Konfidenzintervall (KI)** | Confidence interval (CI) | Random interval estimating $\mu$; 95% of repeated intervals cover fixed $\mu$ |
| **Normalverteilung** | Normal distribution $N(\mu, \sigma^2)$ | Bell curve; symmetric, inflection points at $\mu \pm \sigma$, 68–95–99.7 rule |
| **Quantildiagramm (QQ-Plot)** | Normal Quantile Plot | JMP horizontal (`X = Data, Y = Normal Quantile`): straight line = normal, bow = skewed, S = heavy/light tails |
| **Standardfehler (SE)** | Standard error ($\sigma/\sqrt{n}$ or $s/\sqrt{n}$) | Standard deviation of the sample mean $\bar{X}$ (`Std Err Mean` in JMP) |
| **Standardnormalverteilung** | Standard normal distribution $N(0,1)$ | Result of $z = (x - \mu)/\sigma$; quantiles $\pm 1.645, \pm 1.96, \pm 2.576$ |
| **$t$-Verteilung** | Student's $t$-distribution ($t_{n-1}$) | Heavier-tailed replacement for $N(0,1)$ when $\sigma$ is unknown and estimated by $s$ |
| **Wendepunkte** | Inflection points | Located at $\mu \pm \sigma$ on any Normal density curve |
| **Zentraler Grenzwertsatz (ZGWS)** | Central Limit Theorem (CLT) | $\bar{X}$ is approx. $N(\mu, \sigma^2/n)$ for large $n$ regardless of individual data shape |
