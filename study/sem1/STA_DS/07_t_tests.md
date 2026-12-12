---
course: STA_DS
semester: sem1
chapter: 07
title: One-Sample, Paired & Independent Two-Sample t-Tests
german_title: "Woche 7: t-Tests"
exam_relevance: high
status: up_to_date
last_condensed: 2026-12-12
tags:
  - sta_ds
  - sem1
---

# 07 — One-Sample, Paired & Independent Two-Sample t-Tests (Woche 7: t-Tests)

> **Sources:** [blatt07.pdf](../../../originals/sem1/STA_DS/Woche%207%EF%BC%9A%20t-Tests/blatt07.pdf) (pp. 1–2; visually verified), [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf) (Sections 6.1.1, 6.2.1–6.2.3, Book pp. 218–222 & 255–272 / PDF pp. 224–228 & 261–278 — lookup only); Datasets: `Braking.jmp`, `Job_satisfaction.jmp`, `Running_Heats.jmp`, `Gingko.jmp`
> **Exam Relevance:** `Very High (Core Mean-Testing Family in STA_DS & STAPRA_DS)` | **Last Condensed:** `2026-12-12`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

In real-world data, the population standard deviation $\sigma$ is almost never known—so Week 7 replaces the $z$-test with the three workhorse **$t$-tests**: (1) **one-sample $t$-test** (**Einstichproben-$t$-Test**) comparing one group mean $\mu$ to a fixed target $\mu_0$, (2) **paired / dependent two-sample $t$-test** (**$t$-Test für zwei abhängige / gepaarte Stichproben**) comparing two measurements on the **same** statistical units (before/after, same product measured under two conditions) by reducing them to a 1-sample $t$-test on the differences $d_i$, and (3) **independent two-sample $t$-test** (**$t$-Test für zwei unabhängige Stichproben**, defaulting to **Welch's $t$-test** with unequal variances) comparing two separate groups. Picking the wrong $t$-test—especially treating paired data as independent—can destroy statistical power and flip a clearly significant result into non-significance (`Buch 6.2.3, Book p. 272`).

```mermaid
flowchart TD
    A["Testing Mean(s) with Unknown sigma"] --> B{"How many samples?"}
    B -- "1 sample vs fixed target mu_0" --> C["1-Sample t-Test (DF = n - 1): Analyze > Distribution > Test Mean"]
    B -- "2 samples" --> D{"Same subjects / natural pairs?"}
    D -- "Yes (Dependent / Paired)" --> E["Paired t-Test (DF = n - 1 on d_i): Analyze > Specialized Modeling > Matched Pairs"]
    D -- "No (Independent Groups)" --> F["Welch 2-Sample t-Test (DF = nu): Analyze > Fit Y by X > t Test"]
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets:**
> - **Mandatory Reporting Protocol (`blatt07, p. 1` & `Buch 6.1.1, Book p. 218`):**
>   1. Unless specified otherwise, always use **$\alpha = 5\%$**.
>   2. Follow the **4-step workflow**: (1) check assumptions, (2) explicitly state **$H_0$, $H_1$, and test direction** *before* testing, (3) compute test statistic & $p$-value (and CI), (4) summarize the conclusion in **one plain-language sentence without statistical jargon**.
> - **Choosing Between the 3 $t$-Tests (Textbook Prototypes `Buch 6.1.1, 6.2.1–6.2.3`):**
>   - **1-Sample:** 1 group compared to a fixed benchmark $\mu_0$ (e.g., `ExamResults.jmp`: two-sided test of whether the average exam score differs from a fixed target $\mu_0 = 10$).
>   - **Paired (Dependent):** 2 measurements linked per statistical unit (e.g., `ActiveComponent.jmp`: active ingredient amount in mg of the *same* 20 thyroid-medication packages measured before opening and 24 hours after opening). *Faustregel (Teil 2)* (`Buch 6.2.1`, Book p. 258 / PDF p. 264): if the study design **necessarily forces equal sample sizes ($n_1 = n_2$)**, the samples are **dependent (paired)**!
>   - **Independent:** 2 separate groups with no natural pairing, where $n_1$ and $n_2$ need not be equal (e.g., `SpanishWines.jmp`: mean measured alcohol content of cheap vs. expensive Spanish red wines, $n_1 = 37$ vs. $n_2 = 33$).
> - **All Three Formulas & Degrees of Freedom:**
>   1. **1-Sample:** $t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}} \sim t_{n-1}$
>   2. **Paired ($d_i = x_{i,1} - x_{i,2}$ or $x_{i,\text{after}} - x_{i,\text{before}}$):** $t = \frac{\bar{d}}{s_d/\sqrt{n}} \sim t_{n-1}$, 95%-CI: $\bar{d} \pm t_{0.975;\,n-1}\frac{s_d}{\sqrt{n}}$
>   3. **Independent (Welch default):** $t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}} \sim t_\nu$ (Welch–Satterthwaite $\nu$; JMP default `t Test` assumes unequal variances!)
> - **Normality Assumptions by Sample Size `[Buch 6.1.1, Book p. 221 / PDF p. 227]`:**
>   - $n \ge 30$ (or $n_1, n_2 \ge 30$): ZGWS justifies the $t$-test (unless extreme skewness/outliers).
>   - $15 \le n < 30$: Check normality visually (histogram + Normal Quantile Plot) & Shapiro-Wilk; switch to a nonparametric rank test (see [Chapter 10](10_nonparametric_and_equivalence_tests.md)) if strongly violated.
>   - $n < 15$: Only valid if normality is known/plausible; otherwise prefer a nonparametric rank test ([Chapter 10](10_nonparametric_and_equivalence_tests.md)).
>   - **Paired $t$-test key detail:** Normality is checked on the **differences $d_i$**, NOT on the two raw columns separately!
> - **JMP Data Shape Rule:** `Matched Pairs` needs **wide format** (2 columns: `before`, `after`); `Fit Y by X` needs **long / stacked format** (`Group | Value`)—convert via `Tables > Stack`! `[blatt07, A5b & A7a]`.

---

## 3. Full Self-Contained Explanation

### 3.1 Master Comparison Table of All Three $t$-Tests

| Feature | 1-Sample $t$-Test | Paired (Dependent) $t$-Test | Independent 2-Sample $t$-Test (Welch) |
|:--------|:------------------|:----------------------------|:--------------------------------------|
| **German Name** | **Einstichproben-$t$-Test** | **$t$-Test für zwei abhängige Stichproben** | **$t$-Test für zwei unabhängige Stichproben** |
| **Hypotheses (2-sided / right / left)** | $H_0: \mu = \mu_0$ ($\le, \ge$)<br>$H_a: \mu \neq \mu_0$ ($>, <$) | With $\delta = \mu_1 - \mu_2$ (or $\mu_{\text{after}} - \mu_{\text{before}}$):<br>$H_0: \delta = 0$ ($\le, \ge$)<br>$H_a: \delta \neq 0$ ($>, <$) | $H_0: \mu_1 = \mu_2$ ($\le, \ge$)<br>$H_a: \mu_1 \neq \mu_2$ ($>, <$) |
| **Test Statistic** | $t = \dfrac{\bar{x} - \mu_0}{s/\sqrt{n}}$ | $t = \dfrac{\bar{d}}{s_d/\sqrt{n}}$ | $t = \dfrac{\bar{x}_1 - \bar{x}_2}{\sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}}$ |
| **Degrees of Freedom** | $n - 1$ | $n - 1$ ($n$ = number of **pairs**) | Welch–Satterthwaite $\nu$ (usually non-integer):<br>$\nu = \dfrac{\left(\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}\right)^2}{\frac{(s_1^2/n_1)^2}{n_1 - 1} + \frac{(s_2^2/n_2)^2}{n_2 - 1}}$ |
| **Assumptions** | SRS + Normal population (or $n \ge 30$) | Dependent SRS pairs + Normal **differences $d_i$** (or $n \ge 30$) | Two independent SRS + Both populations normal (or $n_1, n_2 \ge 30$) |
| **JMP Click-Path** | `Analyze > Distribution` → `Y, Columns` → `▼ > Test Mean` (leave True SD blank!) | `Analyze > Specialized Modeling > Matched Pairs` → put both columns in `Y, Paired Response` (or compute `d` column + `Distribution > Test Mean` with `0`) | (First `Tables > Stack` if wide!) `Analyze > Fit Y by X` → `X, Factor` (group), `Y, Response` (metric) → `▼ > t Test` (`Means and Std Deviations`) |

> [!CAUTION]
> **Textbook Erratum (`BuchNeuauflage.pdf`, Book p. 267 / PDF p. 273):** The gray paired $t$-test summary box prints $t = (\bar{d} - \mu_0)/(s/\sqrt{n})$ with a copy-paste typo ($\mu_0$ instead of $0$ for the standard zero-difference hypothesis $H_0: \delta = 0$). Book p. 269 (PDF p. 275) and `blatt07.pdf` p. 1 correctly use $t = \bar{d}/(s_d/\sqrt{n})$.

### 3.2 Welch vs. Pooled Two-Sample $t$-Test (**Ungleiche vs. gleiche Varianzen**) `[Buch 6.2.2, Book pp. 265–266 / PDF pp. 271–272]`

- **Welch's $t$-Test (JMP `▼ > t Test`, *Assuming unequal variances*):** Requires **no** assumption that $\sigma_1 = \sigma_2$. Prof. Meintrup explicitly recommends **always using Welch's $t$-test by default** rather than relying on a variance pre-test (`Moser & Stevens 1992`), because pre-testing variances brings no benefit when equality is not already known a priori!
- **Pooled $t$-Test (JMP `▼ > Means/Anova/Pooled t`, *Assuming equal variances*):** Only when $\sigma_1 = \sigma_2$ is genuinely known/assumed. Uses the **pooled variance estimator** (**Gemeinsamer Schätzer**):
  $$s_p^2 = \frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}, \qquad t = \frac{\bar{x}_1 - \bar{x}_2}{s_p\sqrt{\frac{1}{n_1} + \frac{1}{n_2}}} \sim t_{n_1 + n_2 - 2}$$
  *(Note: `blatt08, A8c` checks `Unequal Variances` first and then picks the matching $t$-test—be ready to recognize both `t Test` = Welch and `Means/Anova/Pooled t` = Pooled in JMP!)*

### 3.3 Why Pairing Matters So Much (`ActiveComponent.jmp`) `[Buch 6.2.3, Book pp. 270–272 / PDF pp. 276–278]`

When two measurements come from the same statistical unit (e.g., `ActiveComponent.jmp`: measuring active ingredient concentration on the same pharmaceutical units at two time points), baseline values can vary substantially **between units** even when every single unit shifts in the same direction.
- A **paired $t$-test** subtracts out each unit's baseline ($d_i = x_{i,1} - x_{i,2}$), removing between-unit variation so $s_d$ is small and statistical power is high (yielding a clearly significant result in `ActiveComponent.jmp`).
- Mistakenly running an **independent two-sample $t$-test** discards the pairing, pools the large between-unit variation into $s_1$ and $s_2$, inflates the denominator, and can destroy significance (in `ActiveComponent.jmp`, the erroneous independent $t$-test jumps all the way to **$p = 50.86\%$**!).

### 3.4 Reading JMP's Three $p$-Values Correctly!

Every JMP $t$-test report prints **three** $p$-values—picking the wrong row is one of the easiest ways to lose exam points:

| JMP Output Line | Direction Tested | Match to $H_a$ |
|:----------------|:-----------------|:---------------|
| **`Prob > \|t\|`** | Two-sided | $H_a: \mu \neq \mu_0$ or $\mu_1 \neq \mu_2$ |
| **`Prob > t`** | Right-sided (upper tail) | $H_a: \mu > \mu_0$ or $\text{Difference} > 0$ |
| **`Prob < t`** | Left-sided (lower tail) | $H_a: \mu < \mu_0$ or $\text{Difference} < 0$ |

> **Critical Sign Check in JMP!** In `Fit Y by X > t Test` and `Matched Pairs`, **ALWAYS check the exact subtraction order printed at the top of the report** (e.g., `Group B - Group A` or `nachher - vorher`)! If JMP subtracted `Group B - Group A` instead of `Group A - Group B`, the sign of $t$ flips and `Prob > t` vs. `Prob < t` swap roles!

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 (Wrong Subtraction Direction in JMP `Matched Pairs` / `Fit Y by X`):** Always verify whether JMP reports `nachher - vorher` or `vorher - nachher` before reading `Prob > t` vs. `Prob < t`!
> - **Trap 2 (Treating Paired Data as Independent):** Running `Tables > Stack` + `Fit Y by X` on before/after or matched-unit data is a serious methodological error that inflates variance and masks real effects (as seen in `ActiveComponent.jmp`!).
> - **Trap 3 (Checking Normality on Raw Columns Instead of Differences $d_i$):** For a paired $t$-test, the assumption is that the **differences $d_i$** are normal (or $n \ge 30$)—the individual `before` and `after` columns do NOT need to be normal!
> - **Trap 4 (Entering True SD in `Test Mean`):** For a 1-sample **$t$-test**, leave `Enter True Standard Deviation` **BLANK** in JMP; entering a number forces a $z$-test instead!
> - **Trap 5 (Claiming Equality From a Non-Significant $t$-Test):** A large $p$-value (e.g., $p = 0.35$) does **NOT** "confirm" that two groups have equal means—it only means no statistically significant difference was detected. Proving equality requires an **equivalence test** (**Äquivalenztest**, see [Chapter 10](10_nonparametric_and_equivalence_tests.md)).
> - **Trap 6 (Misidentifying Type I vs. Type II Error Criticisms):** When a test fails to reject $H_0$ ("no effect") and a proponent insists a real effect *does* exist, they are accusing you of a **Type II error** (**Fehler 2. Art**, $\beta$: failing to detect a true effect), NOT a Type I error.

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do** | `blatt07.pdf` — A1, A2 | Pen & calculator ($t_{0.95;\,9}=1.833$, $t_{0.975;\,9}=2.262$) | Selecting among all 3 $t$-tests + writing $H_0/H_1$; full hand calculation of paired $t$-test ($d_i, \bar{d}, s_d, t$, critical value, 95%-CI) | No |
| **Must-Do** | `blatt07.pdf` — A3, A4 | `Braking.jmp` (JMP) | Unit-conversion formula columns (`* 0.3048`), one-sided 1-sample $t$-test (`Test Mean`) + normality check, paired $t$-test (`Matched Pairs`) + 95%-CI | No |
| **Must-Do** | `blatt07.pdf` — A5, A7 | `Job_satisfaction.jmp`, `Gingko.jmp` (JMP) | `Matched Pairs` vs. wrong independent test via `Tables > Stack` (comparing paired vs. independent $p$-values); stacking wide independent data + boxplots + Welch $t$-test + error-type critique | No |
| **Recommended** | `blatt07.pdf` — A6 | `Running_Heats.jmp` (JMP) | Independent 2-sample $t$-test + interpreting a test result without falsely claiming equality | No |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. You measure sprint times of 12 athletes before and after a 6-week training program. Which $t$-test applies, and what are its degrees of freedom?
> **Paired (dependent) two-sample $t$-test** (**$t$-Test für zwei abhängige Stichproben**) because both measurements come from the same athlete; $\text{DF} = n - 1 = 11$ (where $n$ is the number of pairs).

> [!question]- 2. In JMP `Matched Pairs`, you test $H_a: \mu_{\text{after}} > \mu_{\text{before}}$, and JMP's report header says `before - after`. Which $p$-value line must you read?
> **`Prob < t`**, because $\mu_{\text{after}} > \mu_{\text{before}} \iff \mu_{\text{before}} - \mu_{\text{after}} < 0$! Always verify the subtraction direction at the top of the report first.

> [!question]- 3. Why does Prof. Meintrup recommend Welch's $t$-test (`t Test`) over the Pooled $t$-test (`Means/Anova/Pooled t`) when comparing two independent groups?
> Welch's $t$-test does not require equal population variances ($\sigma_1 = \sigma_2$), uses Welch–Satterthwaite degrees of freedom $\nu$, and avoids the drawbacks of variance pre-testing (`Moser & Stevens 1992`).

> [!question]- 4. A software vendor still insists their new algorithm cuts runtime after your controlled benchmark yields $p = 0.42$ (fail to reject $H_0$). Which statistical error are they accusing you of committing?
> A **Type II error** (**Fehler 2. Art**, $\beta$): failing to reject $H_0$ when a real effect allegedly exists.

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **Abhängige / Gepaarte Stichproben** | Dependent / Paired samples | Linked observations per unit (before/after, same batch); use `Matched Pairs` |
| **Äquivalenztest** | Equivalence test | Required to actually *prove* equality (a non-significant $t$-test never proves equality; see [Ch. 10](10_nonparametric_and_equivalence_tests.md)) |
| **Einstichproben-$t$-Test** | One-sample $t$-test | Compares $\mu$ to fixed $\mu_0$ with unknown $\sigma$; $\text{DF} = n - 1$ |
| **Gemeinsamer Schätzer (Pooled $s_p^2$)** | Pooled variance estimator | Used only if $\sigma_1 = \sigma_2$ is assumed; $\text{DF} = n_1 + n_2 - 2$ |
| **Unabhängige Stichproben** | Independent samples | Two separate groups with no pairing; use `Fit Y by X > t Test` |
| **Welch-Satterthwaite-Freiheitsgrade ($\nu$)** | Welch–Satterthwaite DF | Usually non-integer DF used by Welch's $t$-test for unequal variances |
