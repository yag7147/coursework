---
course: STA_DS
semester: sem1
chapter: 09
title: Hypothesis Tests for Proportions & Variances
german_title: "Woche 9: Tests für Anteile und Standardabweichungen"
exam_relevance: high
status: up_to_date
last_condensed: 2026-12-12
tags:
  - sta_ds
  - sem1
---

# 09 — Hypothesis Tests for Proportions & Variances (Woche 9: Tests für Anteile und Standardabweichungen)

> **Sources:** [blatt08.pdf](../../../originals/sem1/STA_DS/Woche%209%EF%BC%9A%20Tests%20f%C3%BCr%20Anteile%20und%20Standardabweichungen/blatt08.pdf) (pp. 1–2; visually verified), [WorldTradeCenter.pdf](../../../originals/sem1/STA_DS/Woche%209%EF%BC%9A%20Tests%20f%C3%BCr%20Anteile%20und%20Standardabweichungen/WorldTradeCenter.pdf) (pp. 1–3), [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf) (Sections 6.1.2, 6.1.3, 6.2.4, 6.2.5, Book pp. 222–231 & 272–282 / PDF pp. 228–237 & 278–288 — lookup only); Dataset: `Brauerei.jmp`
> **Exam Relevance:** `Very High (Completes the Full 8-Test Parametric Inference Matrix for Weeks 6–9)` | **Last Condensed:** `2026-12-12`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

Week 9 completes your 8-test parametric inference toolkit (1-sample $z$-test + three $t$-tests + four new proportion/variance tests) by adding: (1) **1-sample proportion test** (approximate $z$-test / equivalent two-sided $\chi^2$-test vs. exact Binomial test), (2) **1-sample standard deviation test** ($\chi^2$-test), (3) **2-sample variance test** ($F$-test + JMP's multi-group variance tests), and (4) **2-sample proportion test** (pooled $z$-test, equivalent two-sided to Pearson's $\chi^2$ via $z^2 = \chi^2$, plus Fisher's exact test for small counts). Two strict exam pitfalls dominate this chapter: **normality is strictly required** for both variance/SD tests (the Central Limit Theorem does **NOT** save $\chi^2$ or $F$ tests!), and **approximate proportion tests fail** when sample counts are too small ($n\pi_0 < 5$ or $n(1-\pi_0) < 5$ for 1-sample; $n_i < 50$ or $n_i\hat{\pi}_i \le 5$ or $n_i(1-\hat{\pi}_i) \le 5$ for 2-sample), forcing the exact Binomial or Fisher test instead.

```mermaid
flowchart TD
    A["What parameter are you testing?"] --> B["Mean mu (Ch. 06-07)"]
    A --> C["Proportion pi (Binary / Categorical)"]
    A --> D["Spread sigma or sigma^2 (Continuous — Strict Normality!)"]
    C --> C1["1 Sample vs pi_0: Approx z / Chi^2 (n*pi_0 >= 5 & n*(1-pi_0) >= 5) OR Exact Binomial S ~ B(n, pi_0)"]
    C --> C2["2 Independent Samples (pi_1 vs pi_2): Pooled z / Pearson Chi^2 (n_i >= 50 & counts > 5) OR Fisher Exact"]
    D --> D1["1 Sample vs sigma_0: Chi^2-Test (DF = n - 1)"]
    D --> D2["2 Independent Samples (sigma_1^2 vs sigma_2^2): F-Test (put larger s^2 in numerator!)"]
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets:**
> - **1-Sample Proportion Test ($H_0: \pi = \pi_0$):**
>   - **Approximate $z$-test** (valid iff $n\pi_0 \ge 5$ AND $n(1-\pi_0) \ge 5$):
>     $$z = \frac{\hat{\pi} - \pi_0}{\sqrt{\frac{\pi_0(1-\pi_0)}{n}}} \sim N(0,1)$$
>     *(Notice $\pi_0$ — NOT $\hat{\pi}$ — sits in the denominator! For a two-sided test, $z^2 \sim \chi^2_1$ gives the exact same $p$-value as Pearson's $\chi^2$ goodness-of-fit test: $p = P(\chi^2_1 > z^2) = 2\cdot P(Z > |z|)$ `[Buch 6.1.2, Book pp. 224–225]`.)*
>   - **Exact Binomial Test** (always valid; **mandatory** when $n\pi_0 < 5$ or $n(1-\pi_0) < 5$, e.g., $n = 100, \pi_0 = 0.03 \implies n\pi_0 = 3.0 < 5$): $S \sim B(n, \pi_0)$; right-sided $p = P(S \ge s) = 1 - P(S \le s - 1)$, left-sided $p = P(S \le s)$, two-sided $p = 2\cdot\min(P(S \ge s), P(S \le s))$.
> - **1-Sample SD Test ($H_0: \sigma = \sigma_0$, STRICT normality required!):**
>   $$\chi^2 = \frac{(n - 1)s^2}{\sigma_0^2} \sim \chi^2_{n-1}$$
>   - Right-sided ($H_a: \sigma > \sigma_0$): $p_r = P(\chi^2_{n-1} > \chi^2_{\text{obs}})$ (JMP: **`Prob > ChiSq`**; reject if $\chi^2_{\text{obs}} > \chi^2_{1-\alpha;\,n-1}$).
>   - Left-sided ($H_a: \sigma < \sigma_0$): $p_l = P(\chi^2_{n-1} < \chi^2_{\text{obs}})$ (JMP: **`Prob < ChiSq`**; reject if $\chi^2_{\text{obs}} < \chi^2_{\alpha;\,n-1}$).
>   - Two-sided ($H_a: \sigma \neq \sigma_0$): **$p = 2\cdot\min(p_r, p_l)$** (JMP: **`Min PValue`**) `[Buch 6.1.3, Book pp. 229–230 / PDF pp. 235–236]`.
> - **2-Sample Variance $F$-Test ($H_0: \sigma_1^2 = \sigma_2^2$, STRICT normality required!):**
>   $$f = \frac{s_1^2}{s_2^2} \sim F_{n_1-1,\; n_2-1}, \qquad \text{ALWAYS place the LARGER variance } s_1^2 \ge s_2^2 \text{ in the numerator!}$$
>   Two-sided $p = 2\cdot P(F_{n_1-1,\,n_2-1} > f)$; reject at $\alpha$ if $f > F_{1-\alpha/2;\; n_1-1,\, n_2-1}$.
> - **2-Sample Proportion Test ($H_0: \pi_1 = \pi_2$):**
>   Requires $n_1, n_2 \ge 50$ AND all 4 observed counts $n_1\hat{\pi}_1, n_1(1-\hat{\pi}_1), n_2\hat{\pi}_2, n_2(1-\hat{\pi}_2) > 5$. Compute **pooled estimator** (**gemeinsamer Schätzer**) $\hat{\pi} = \frac{n_1\hat{\pi}_1 + n_2\hat{\pi}_2}{n_1 + n_2} = \frac{s_1 + s_2}{n_1 + n_2}$, then:
>   $$z = \frac{\hat{\pi}_1 - \hat{\pi}_2}{\sqrt{\hat{\pi}(1-\hat{\pi})\left(\frac{1}{n_1} + \frac{1}{n_2}\right)}} \sim N(0,1)$$
>   **Algebraic Identity (`Buch 6.2.5`, `blatt08 A9`):** For a two-sided 2-sample proportion test, **Pearson's $\chi^2 = z^2$** (exact equivalence; $\chi^2_1$ distribution)!

> [!CAUTION]
> **Textbook Errata (`BuchNeuauflage.pdf` — Visually & Computationally Verified):**
> 1. **Book p. 224 (PDF p. 230):** For the 1-sample two-sided $\chi^2$ proportion test, the textbook erroneously prints $p = 2\cdot P(Z^2 > z^2)$ and $p = 2\cdot P(\chi_1 > z^2)$ (off by a factor of 2 and missing the square on $\chi_1^2$ — at $z = 0.5$ this would give $p = 1.234 > 1$!). The exact identity is **$p = P(\chi^2_1 > z^2) = 2\cdot P(Z > |z|)$**.
> 2. **Book p. 229 (PDF p. 235):** For the 1-sample two-sided SD test, the textbook prints $p = 2\cdot\min(p_r, p_s)$ with a subscript typo (`p_s` instead of the previously defined left-tail $p$-value **$p_l$**).

---

## 3. Full Self-Contained Explanation

### 3.1 Master Reference Table — The 4 New Tests (`Buch 6.1.2, 6.1.3, 6.2.4, 6.2.5`)

| Test | Assumptions | Formula & Null Distribution | Exact JMP Click-Path |
|:-----|:------------|:----------------------------|:---------------------|
| **1-Sample Proportion** (*Einstichproben-Anteilswert*) | Bernoulli SRS; for approx $z$ / $\chi^2$: $n\pi_0 \ge 5$ and $n(1-\pi_0) \ge 5$; exact Binomial needs only Bernoulli SRS | Approx: $z = \dfrac{\hat{\pi} - \pi_0}{\sqrt{\pi_0(1-\pi_0)/n}} \sim N(0,1)$ (2-sided: $z^2 \sim \chi^2_1$)<br>Exact: $S \sim B(n, \pi_0)$ | `Analyze > Distribution` → categorical `Y, Columns` *(optional `Freq`)* → `▼ > Test Probabilities` → enter $\pi_0$ & pick exact one-sided binomial option (or two-sided Pearson / Likelihood Ratio) |
| **1-Sample SD** (*Einstichproben-Standardabweichung*) | SRS + **Strict Normal population** (ZGWS does **NOT** apply!) | $\chi^2 = \dfrac{(n-1)s^2}{\sigma_0^2} \sim \chi^2_{n-1}$ | `Analyze > Distribution` → continuous `Y, Columns` *(optional `By`)* → `▼ > Test Std Dev` → enter $\sigma_0$ → read **`Min PValue`** (2-sided) / **`Prob > ChiSq`** (right) / **`Prob < ChiSq`** (left) |
| **2-Sample Variances** (*$F$-Test für zwei Varianzen*) | 2 independent SRS + **Both populations strictly Normal** (check grouped normality via `Distribution` + `By` + `Ctrl`-click `▼`) | $f = \dfrac{s_1^2}{s_2^2} \sim F_{n_1-1,\; n_2-1}$ with $s_1^2 \ge s_2^2$ | `Analyze > Fit Y by X` → `X, Factor` (group), `Y, Response` (metric) → `▼ > Unequal Variances` → read **`F Test 2-sided`** (+ O'Brien, Brown-Forsythe, Levene, Bartlett) |
| **2-Sample Proportions** (*Zweistichproben-Anteilswert*) | 2 independent Bernoulli SRS; $n_1, n_2 \ge 50$ and all 4 observed counts $n_i\hat{\pi}_i, n_i(1-\hat{\pi}_i) > 5$ (otherwise **Fisher's Exact Test**) | **Gemeinsamer Schätzer** $\hat{\pi} = \dfrac{s_1 + s_2}{n_1 + n_2}$,<br>$z = \dfrac{\hat{\pi}_1 - \hat{\pi}_2}{\sqrt{\hat{\pi}(1-\hat{\pi})\left(\frac{1}{n_1}+\frac{1}{n_2}\right)}} \sim N(0,1)$ | `Analyze > Fit Y by X` → categorical `X, Factor`, categorical `Y, Response` *(optional `Freq`)* → auto-shows **Mosaikdiagramm** (Mosaic Plot) + Contingency Table + `Tests` (Pearson $\chi^2 = z^2$ & **Fisher's Exact Test**) + `▼ > Two Sample Test for Proportions` |

### 3.2 Critical Nuances Tested Directly in `blatt08.pdf` & `Buch 6.1–6.2`

1. **Why a Two-Sided 95%-CI Can Contain $\sigma_0$ While a One-Sided Test Rejects $H_0$:**
   - A **two-sided** 95%-CI splits $\alpha = 5\%$ into $2.5\%$ in each tail ($\chi^2_{0.025}$ and $\chi^2_{0.975}$).
   - A **one-sided** test at $\alpha = 5\%$ puts the entire $5\%$ into **one** tail ($\chi^2_{0.05}$ or $\chi^2_{0.95}$).
   - Therefore, a left-sided test ($H_a: \sigma < \sigma_0$, e.g., $\sigma_0 = 3.0$) can reject $H_0$ at $\alpha = 5\%$ even when the two-sided 95%-CI (e.g., $[2.25;\, 3.04]$) still slightly includes $\sigma_0$ — **NOT a contradiction!** A one-sided $\alpha = 5\%$ test matches a **two-sided 90%-CI** (5% in each tail)!

2. **Why Put the Larger Variance in the Numerator of the $F$-Test?**
   - The $F$-distribution is **not symmetric** and standard tables only print upper-tail quantiles ($F_{0.975;\, df_1,\, df_2} > 1$). Placing $s_1^2 \ge s_2^2$ guarantees $f \ge 1$ so you only ever compare against the upper-tail critical value and compute $p = 2\cdot P(F_{n_1-1,\, n_2-1} > f)$.

3. **Grouped Normality Check & $F$-Test $\to$ $t$-Test Decision Rule (`Buch 6.2.4, Book p. 276`; `blatt08, A6 & A8c`):**
   - To check normality for 2 groups simultaneously in JMP: `Analyze > Distribution` → metric variable into `Y, Columns`, grouping variable into **`By`** → `OK` → **hold `Ctrl` (Windows) / `Cmd` (macOS)** while clicking the red triangle `▼` to apply `Normal Quantile Plot`, `Continuous Fit > Normal`, and `Fitted Normal > Goodness of Fit` to **all groups at once**!
   - When an exercise (`blatt08, A8c`) asks you to choose the 2-sample $t$-test based on the variance test: if the $F$-test rejects $H_0: \sigma_1^2 = \sigma_2^2$ ($p < \alpha$), use **Welch's $t$-test** (`▼ > t Test`, unequal variances); if it does *not* reject equal variances, the exercise framework allows **Pooled $t$-test** (`▼ > Means/Anova/Pooled t`) — while remembering Prof. Meintrup's general recommendation from [Chapter 07](07_t_tests.md) to prefer Welch by default!
   - In JMP's `Unequal Variances` report (`Buch 6.2.4, Book pp. 274 & 276 / PDF pp. 280 & 282`), **`F Test 2-sided`** applies strictly to 2 normal groups, whereas the additional displayed tests (**O'Brien**, **Brown-Forsythe**, **Levene**, and **Bartlett**) also generalize to comparing variances across **more than 2 groups**.

4. **Pearson's $\chi^2$, Fisher's Exact Test & JMP's Adjusted Wald Method (`Buch 6.2.5, Book p. 280 / PDF p. 286`):**
   - In a $2\times 2$ table (`Fit Y by X` — displaying the **Mosaikdiagramm** and Contingency Table), **Pearson's $\chi^2$** equals the squared two-sample $z$-statistic ($z^2 = \chi^2$, identical two-sided $p$-value; e.g., `LateArrival.jmp` yields $z = 2.5234$ and $\chi^2 = z^2 = 6.3678$).
   - **Fisher's Exact Test** computes exact hypergeometric probabilities without any normal/$\chi^2$ approximation—making it the **mandatory fallback** whenever $n_i < 50$ or any observed cell count satisfies $n_i\hat{\pi}_i \le 5$ or $n_i(1-\hat{\pi}_i) \le 5$.
   - Note also that JMP's `Two Sample Test for Proportions` uses a **correction factor** (**Korrekturfaktor** — specifically JMP's **Adjusted Wald Test / Agresti–Caffo** method, visually shown on `Buch` Fig. 6.2.6, Book p. 280 / PDF p. 286), causing tiny numerical differences from the hand-calculated pooled $z$-statistic.

### 3.3 Real-World Reading: `WorldTradeCenter.pdf` (JAMA 2003 Cohort Study)

This 3-page JAMA Research Letter (*Berkowitz et al.*, 2003) illustrates proportion comparisons and observational-study design in real medical publishing:
- **Design:** Prospective/partially retrospective **cohort study** of $n = 187$ enrolled ($n = 182$ analyzed after exclusions/dropouts) pregnant women exposed near the WTC on/after 9/11/2001 vs. $n = 2{,}367$ unexposed private-care pregnant patients at Mount Sinai.
- **Key Statistical Findings:**
  - Mean birth weight ($3203\text{ g}$ vs. $3267\text{ g}$, $p = 0.14$), gestational age ($p = 0.55$), preterm birth ($9.9\%$ vs. $9.2\%$, $p = 0.76$), and low birth weight ($8.2\%$ vs. $6.8\%$, $p = 0.47$) showed **no significant differences**.
  - **IUGR (Intrauterine Growth Restriction)** proportion was significantly higher in the WTC cohort: **15/182 (8.2%) vs. 89/2367 (3.8%)** — unadjusted Relative Risk $= 2.19$ (95%-CI: $[1.30;\, 3.71]$, excludes $1$!); remained significant after controlling for confounders (race, infant sex, maternal age, parity, smoking: adjusted OR $= 1.90$, 95%-CI: $[1.05;\, 3.46]$).
- **Methodological Takeaway:** Notice how the authors explicitly handle **self-referral recruitment bias**, **loss to follow-up (dropouts)**, **confounder adjustment**, and **non-causal wording** (*"apparent association"*, not proof of causation), plus the JAMA *Addendum* on p. 3 showing scientific transparency!

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 (Invoking ZGWS for $\chi^2$ or $F$-Tests):** The Central Limit Theorem applies to **means** (and proportions as means of 0/1 indicators), **NEVER** to variances/SDs! Both the 1-sample $\chi^2$-test and 2-sample $F$-test strictly require **normally distributed populations** (`blatt08, A3a & A6`).
> - **Trap 2 (Using Approximate $z$-Test When $n\pi_0 < 5$):** Even when $n$ looks "large" (e.g., $n = 100$ with $\pi_0 = 0.03 \implies n\pi_0 = 3.0 < 5$), a very small $\pi_0$ makes the binomial distribution strongly skewed so the normal approximation breaks down—you **must** use the exact Binomial test!
> - **Trap 3 (Off-by-One Error in Exact Right-Sided Binomial $p$-Value):** $P(S \ge s) = 1 - P(S \le s - 1)$, **NOT** $1 - P(S \le s)$! Always subtract 1 from the observed count $s$ before looking up the cumulative probability.
> - **Trap 4 (Putting $\hat{\pi}$ Instead of $\pi_0$ in 1-Sample $z$ Denominator):** Under $H_0$, the true proportion is $\pi_0$, so the standard error is $\sqrt{\pi_0(1-\pi_0)/n}$ (NOT $\sqrt{\hat{\pi}(1-\hat{\pi})/n}$).
> - **Trap 5 (Confusing One-Sided Test with Two-Sided 95%-CI):** A one-sided $\alpha = 5\%$ test corresponds to a **two-sided 90%-CI**, NOT a two-sided 95%-CI!
> - **Trap 6 (Using Unpooled SE in 2-Sample Proportion Test):** Under $H_0: \pi_1 = \pi_2 = \pi$, always pool first via **gemeinsamer Schätzer** $\hat{\pi} = (s_1 + s_2)/(n_1 + n_2)$ before computing the denominator $\sqrt{\hat{\pi}(1-\hat{\pi})(1/n_1 + 1/n_2)}$.

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do** | `blatt08.pdf` — A1 | Pen & paper | Master test-selection drill across all parametric tests (3 $t$-tests + 4 new proportion/variance tests) + writing $H_0/H_1$ | No |
| **Must-Do** | `blatt08.pdf` — A2, A3, A4, A5 | Pen, calculator & $z$/$\chi^2$/$F$-tables (Brewery summary table) | Hand calculations of all 4 new tests: approx vs. exact Binomial ($n\pi_0 < 5$ check), 1-sample $\chi^2$ + one-sided vs. 95%-CI reconciliation, 2-sample $F$-test (larger $s^2$ in numerator) & A4b (*unterfüllte Flaschen* comparison), 2-sample pooled $z$-test + executive summary | No |
| **Must-Do** | `blatt08.pdf` — A6, A7, A8, A9 | `Brauerei.jmp` (JMP) | Grouped normality check (`By: Anlage` + `Ctrl`-click), `Test Probabilities` (exact vs. approx), `Test Std Dev` (reading 3 $p$-values), `Unequal Variances` (`F Test 2-sided`) $\to$ Pooled vs. Welch $t$-test choice (A8c), `Fit Y by X` Mosaic + Pearson $\chi^2 = z^2$ + Fisher's exact test | No |
| **Recommended** | `WorldTradeCenter.pdf` — Case Reading | 3-page JAMA paper | Connecting 2-sample proportion comparisons, 95%-CIs for RR/OR, and observational cohort bias/confounding to course concepts | No |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. You test $H_0: \pi \le 0.03$ vs. $H_a: \pi > 0.03$ with $n = 100$ inspected units and observe $s = 7$ defects. Why can't you use the approximate $z$-test, and how do you compute the exact right-sided $p$-value if $P(S \le 6) = 0.9688$?
> Because $n\pi_0 = 100 \times 0.03 = 3.0 < 5$, violating the normal-approximation condition. Using the exact Binomial distribution $S \sim B(100, 0.03)$: $p = P(S \ge 7) = 1 - P(S \le 6) = 1 - 0.9688 = 0.0312 < 0.05 \implies$ reject $H_0$.

> [!question]- 2. Why is checking normality (via QQ-plot & Shapiro-Wilk) far more critical for `Test Std Dev` and `Unequal Variances` (`F Test 2-sided`) than for a $t$-test with $n = 120$?
> Because the Central Limit Theorem (ZGWS) makes $t$-tests for means robust at large $n$, whereas $\chi^2$ and $F$ tests for variances/SDs rely strictly on normal populations even at large $n$.

> [!question]- 3. In a two-sided 2-sample proportion test (`LateArrival.jmp`), you compute $z = 2.5234$ by hand. What Pearson $\chi^2$ value will JMP display in `Fit Y by X`?
> $\chi^2 = z^2 = 2.5234^2 \approx 6.368$ (with $\text{DF} = 1$ and the exact same two-sided $p$-value).

> [!question]- 4. A left-sided $\chi^2$-test for $H_a: \sigma < 3.0$ rejects $H_0$ at $\alpha = 5\%$, yet the two-sided 95%-CI for $\sigma$ is $[2.25;\, 3.04]$. Is there a calculation error?
> **No!** A one-sided test at $\alpha = 5\%$ puts all 5% in the lower tail (matching a two-sided **90%-CI**), whereas a two-sided 95%-CI puts only 2.5% in each tail and is therefore slightly wider.

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **Anteilswert ($\pi$, $\hat{\pi}$)** | Population / Sample proportion | Binary outcome parameter (Bernoulli $B(1,\pi)$); tested via $z$, Binomial, $\chi^2$, or Fisher |
| **Binomialtest (exakt)** | Exact Binomial test | Mandatory for 1-sample proportion when $n\pi_0 < 5$ or $n(1-\pi_0) < 5$ |
| **$\chi^2$-Test für $\sigma$** | Chi-squared test for 1 SD | $\chi^2 = (n-1)s^2/\sigma_0^2 \sim \chi^2_{n-1}$; strictly requires normality |
| **$F$-Test für zwei Varianzen** | Two-sample $F$-test for variances | $f = s_1^2/s_2^2 \sim F_{n_1-1,\,n_2-1}$ ($s_1^2 \ge s_2^2$); strictly requires normality (`F Test 2-sided`) |
| **Fishers exakter Test** | Fisher's exact test | Exact $2\times 2$ test in `Fit Y by X` when $n_i < 50$ or observed cell counts $\le 5$ |
| **Gemeinsamer Schätzer ($\hat{\pi}$)** | Pooled proportion estimator | $(s_1 + s_2)/(n_1 + n_2)$ used in denominator of 2-sample proportion $z$-test |
| **Levene- / Brown-Forsythe-Test** | Additional variance equality tests | Shown alongside `F Test 2-sided` in JMP `Unequal Variances` (also handle $> 2$ groups) |
| **Mosaik-Diagramm** | Mosaic plot | Auto-displayed in `Fit Y by X` for 2 categorical variables alongside Contingency Table |
| **Pearson-$\chi^2$-Test** | Pearson's chi-squared test | Equivalent to two-sided 1- or 2-sample proportion $z$-test via $\chi^2 = z^2$ |
