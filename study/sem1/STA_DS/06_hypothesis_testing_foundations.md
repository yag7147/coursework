---
course: STA_DS
semester: sem1
chapter: 06
title: Foundations of Hypothesis Testing
german_title: "Woche 6: Hypothesentests"
exam_relevance: high
status: up_to_date
last_condensed: 2026-12-12
tags:
  - sta_ds
  - sem1
---

# 06 — Foundations of Hypothesis Testing (Woche 6: Hypothesentests)

> **Sources:** [Statistik Grundlagen der Hypothesentests (Kap. 5).pdf](../../../originals/sem1/STA_DS/Woche%206%EF%BC%9A%20Hypothesentests/Statistik%20Grundlagen%20der%20Hypothesentests%20%28Kap.%205%29.pdf) (pp. 1–14; visually verified), [blatt06.pdf](../../../originals/sem1/STA_DS/Woche%206%EF%BC%9A%20Hypothesentests/blatt06.pdf) (p. 1); Dataset: `JMP_Tabelle_zu_z-Test.jmp`
> **Exam Relevance:** `Very High (Core Logic Behind Every Test in Chapters 6–10)` | **Last Condensed:** `2026-12-12`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

Week 6 introduces the universal logic of **statistical hypothesis testing** (**statistische Hypothesentests**), demonstrated on the **one-sample $z$-test** (population $\sigma$ known). Every test sets up a **null hypothesis** (**Nullhypothese**, $H_0$ — the skeptic's status quo, ALWAYS containing equality $=, \le, \ge$) against an **alternative hypothesis** (**Alternativhypothese**, $H_a$ or $H_1$ — what we aim to prove, strictly $\neq, >, <$), chosen **before** looking at the data. Three mathematically equivalent decision rules—**acceptance region / CI** (**Annahmebereich**), **test statistic $z$** (**Teststatistik**) compared against a **critical value** (**Kritischer Wert**), and **$p$-value** (**$p$-Wert**)—always yield the exact same decision (*"If $p$ is low, $H_0$ must go"*). Crucially, **"not rejecting $H_0$" NEVER proves $H_0$**, and **statistical significance** ($p < \alpha$) is NOT the same as **practical relevance** ($d$)—which is why sample size $n$ must be planned beforehand from $\alpha$, **Power** ($1-\beta$), relevant difference $d$, and spread $\sigma$.

```mermaid
flowchart LR
    A["1. Check Assumptions (SRS, Normal / ZGWS)"] --> B["2. Set H_0, H_a, Sidedness & alpha (Before Data!)"]
    B --> C["3. Compute Test Statistic z & p-Value (or CI)"]
    C --> D{"p < alpha ?"}
    D -- Yes --> E["Reject H_0 (Significant at alpha) -> State in Plain Words"]
    D -- No --> F["Do NOT Reject H_0 (No Evidence Against H_0; NOT Proven!)"]
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets:**
> - **Hypothesis Setup Rules:**
>   - $H_0$ (*Position des Skeptikers*): "no effect / no difference"; **ALWAYS contains equality** ($=, \le, \ge$).
>   - $H_a$ ($= H_1$, *Forschungshypothese*): what we want to demonstrate; **never contains equality** ($\neq, >, <$).
>   - **Sidedness MUST be chosen BEFORE viewing the data** (two-sided $\neq$, right-sided $>$, left-sided $<$).
> - **Error Matrix (*Fehler 1. und 2. Art*):**
>   - **Type I Error (*Fehler 1. Art*, prob. $\alpha$, typically 5%):** Rejecting a **true** $H_0$ (false alarm: claiming an effect that doesn't exist).
>   - **Type II Error (*Fehler 2. Art*, prob. $\beta$, target $< 20\%$):** Failing to reject a **false** $H_0$ (missing a real effect).
>   - **Power (*Teststärke*, $1 - \beta$, target $\ge 80\%$):** Probability of correctly detecting a real effect when $H_a$ is true.
> - **Three Equivalent Decision Rules ($z$-Test, $\sigma$ known):**
>   With $z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}$:
>   1. **Acceptance region (*Annahmebereich*):**
>      - Two-sided: $\left[\mu_0 - z_{1-\alpha/2}\frac{\sigma}{\sqrt{n}};\; \mu_0 + z_{1-\alpha/2}\frac{\sigma}{\sqrt{n}}\right]$ (reject if $\bar{x}$ falls outside).
>      - Right-sided ($H_a: \mu > \mu_0$): $\left(-\infty;\; \mu_0 + z_{1-\alpha}\frac{\sigma}{\sqrt{n}}\right]$ (reject if $\bar{x}$ exceeds upper bound).
>      - Left-sided ($H_a: \mu < \mu_0$): $\left[\mu_0 - z_{1-\alpha}\frac{\sigma}{\sqrt{n}};\; +\infty\right)$ (reject if $\bar{x}$ falls below lower bound).
>   2. **Test statistic vs. critical value (*Kritischer Wert*):** Reject $H_0$ if $|z| > z_{1-\alpha/2}$ (two-sided: $1.960$ at $5\%$, $2.576$ at $1\%$), $z > +z_{1-\alpha}$ (right-sided: $+1.645$ at $5\%$, $+2.326$ at $1\%$), or $z < -z_{1-\alpha}$ (left-sided: $-1.645$ at $5\%$, $-2.326$ at $1\%$).
>   3. **$p$-Value:** Reject $H_0$ iff $p < \alpha$.
> - **Statistical Significance $\neq$ Practical Relevance (`Kap. 5, pp. 12–14`):** Both sample-size extremes are dangerous—**too huge $n$** (e.g., $n = 1{,}000{,}000$) turns a meaningless $0.001\text{ mm}$ shift into $p < 0.001$, whereas **too small $n$** (*zu kleines $n$*) yields poor Power so a genuine, practically important effect goes undetected! Plan $n$ in advance via $\alpha$, Power $1-\beta$, relevant difference $d$, and $\sigma$ (depends on the signal-to-noise ratio $d/\sigma$).

---

## 3. Full Self-Contained Explanation

### 3.1 Formulating $H_0$ and $H_a$ (**Hypothesen aufstellen**) `[Kap. 5, pp. 1–3, 8]`

The three primary population parameters tested in `STA_DS` are mean $\mu$, proportion $\pi$, and standard deviation $\sigma$. For each test direction, the boundary between acceptance and rejection is the **critical value** (**Kritischer Wert**):

| Test Direction | Null Hypothesis $H_0$ | Alternative $H_a$ ($= H_1$) | **Kritischer Wert** ($\alpha = 5\%$ / $1\%$) | $p$-Value Formula ($z$-Test) |
|:---------------|:----------------------|:----------------------------|:--------------------------------------------:|:-----------------------------|
| **Two-sided** (*zweiseitig*) | $\mu = \mu_0$ | $\mu \neq \mu_0$ | $\pm z_{0.975} = \pm 1.960$ / $\pm 2.576$ | $p = 2\cdot P(Z > \lvert z \rvert)$ |
| **Right-sided** (*rechtsseitig*) | $\mu \le \mu_0$ | $\mu > \mu_0$ | $+z_{0.95} = +1.645$ / $+2.326$ | $p = P(Z > z)$ |
| **Left-sided** (*linksseitig*) | $\mu \ge \mu_0$ | $\mu < \mu_0$ | $-z_{0.95} = -1.645$ / $-2.326$ | $p = P(Z < z)$ |

*Trade-off:* A one-sided test puts all $\alpha = 5\%$ into one tail (lower critical threshold $1.645$ vs. $1.960 \implies$ higher sensitivity/power in that direction), **but** is completely blind to effects in the opposite direction! When in doubt, specify a two-sided test up front.

### 3.2 Type I Error, Type II Error & Power (**Fehler 1. und 2. Art, Teststärke**) `[Kap. 5, pp. 4–5]`

| Decision \ Reality | **$H_0$ is True** | **$H_a$ is True** |
|:-------------------|:------------------|:------------------|
| **Do not reject $H_0$** (*$H_0$ nicht verwerfen*) | **Correct** (Prob. $= 1 - \alpha$) | **Type II Error** (*Fehler 2. Art*, Prob. $= \beta < 20\%$) — missed real effect |
| **Reject $H_0$** (*$H_0$ verwerfen*) | **Type I Error** (*Fehler 1. Art*, Prob. $= \alpha$, usually $5\%$) — false positive | **Correct = Power** (*Teststärke*, Prob. $= 1 - \beta \ge 80\%$) |

- **Trade-off (*Zielkonflikt*):** For fixed $n$, lowering $\alpha$ (e.g., from $5\%$ to $1\%$) makes rejecting $H_0$ harder and therefore **increases $\beta$** (lowers Power).
- **Standard Practice:** Fix $\alpha$ (typically $5\%$), then choose sample size $n$ so that **Power $1 - \beta \ge 80\%$** for the smallest practically relevant effect $d$.

### 3.3 The Three Equivalent Decision Rules & The 4-Step Protocol `[Kap. 5, pp. 6–11]`

**Universal 4-Step Hypothesis Testing Protocol (Use on EVERY Exam Problem!):**
1. **Assumptions (*Voraussetzungen*):** Simple random sample? Normal population or $n$ large enough (ZGWS)? ($\sigma$ known $\implies z$-test; $\sigma$ unknown $\implies t$-test in [Chapter 07](07_t_tests.md)).
2. **Hypotheses (*Hypothesen*):** Write $H_0$ and $H_a$ symbolically and in words; state one- vs. two-sided and $\alpha$.
3. **Test Statistic & $p$-Value (*Teststatistik und $p$-Wert*):** Compute $z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}$ and $p$ (and/or acceptance region / CI).
4. **Conclusion (*Ergebnis*):** Compare $p$ vs. $\alpha$ (reject or do not reject $H_0$) and translate into **one plain-language sentence without jargon** referring to the problem context.

**Worked Structure (Body Temperature Example `[Kap. 5, pp. 6–8]`):**
- Setup: $H_0: \mu = 37$ vs. $H_a: \mu \neq 37$, $\alpha = 5\%$, $n = 25$, $\bar{x} = 36.78$, $\sigma = 0.5$ known $\implies \text{SE} = 0.5/\sqrt{25} = 0.1$.
- **Method 1 (Acceptance Region / Annahmebereich):** $37 \pm 1.96 \cdot 0.1 = [36.804;\, 37.196]$. Since $\bar{x} = 36.78$ lies outside $\implies$ reject $H_0$.
- **Method 2 (Test Statistic vs. Kritischer Wert):** $z = (36.78 - 37)/0.1 = -2.2$. Since $|z| = 2.2 > 1.96 \implies$ reject $H_0$.
- **Method 3 ($p$-Value):** $p = 2\cdot P(Z > 2.2) = 2 \cdot 0.0139 = 0.0278 < 0.05 \implies$ reject $H_0$.
- *(Note the Courtroom Analogy `[Kap. 5, p. 10]`: Not rejecting $H_0$ = "acquittal for lack of evidence" — it NEVER proves $H_0$ is true! E.g., 55 heads in 100 flips is consistent with a fair coin $\pi = 0.5$, but equally consistent with $\pi = 0.6$.)*

### 3.4 Power, Sample Size Planning & JMP Execution `[Kap. 5, pp. 12–14; blatt06, A3]`

- **Four Inputs Determining Sample Size $n$:** $\alpha$ (usually $5\%$), Power $1-\beta$ (usually $\ge 80\%$), **relevant difference $d$**, and **standard deviation $\sigma$**. Only the ratio **$d/\sigma$** matters: cutting $d$ in half (e.g., $d=2\text{ ml} \to 1\text{ ml}$ with $\sigma=2\text{ ml}$) raises required $n$ roughly fourfold ($n=10 \to n=34$) `[Kap. 5, p. 13]`. Conversely, choosing too small an $n$ (*zu kleines $n$*) makes a real effect of size $d$ fail to reach significance `[Kap. 5, p. 12]`.
- **JMP Click-Path for One-Sample $z$-Test (Raw Data):**
  `Analyze > Distribution` → `Y, Columns` → `OK` → `▼ > Test Mean` → enter `Specify Hypothesized Mean` $= \mu_0$ **AND** enter `Enter True Standard Deviation` $= \sigma$ → `OK` `[blatt06, A3a]`.
- **No-Raw-Data JMP Formula-Column Workflow (`blatt06, A3c`):** When you only have summary values ($\bar{x}, \sigma, n, \mu_0, \alpha$) and no raw data table, store those inputs as columns in a 1-row JMP table and add **Formula Editor** columns for:
  - Test statistic: `(:xbar - :mu0) / (:sigma / Sqrt(:n))`
  - Critical value (**Kritischer Wert**): `Normal Quantile(1 - :alpha / 2)` (two-sided) or `Normal Quantile(1 - :alpha)` (one-sided)
  - $p$-Value: `2 * (1 - Normal Distribution(Abs(:z)))` (two-sided), `1 - Normal Distribution(:z)` (right-sided), or `Normal Distribution(:z)` (left-sided)
- **Important JMP Technical Behavior (`Summary Statistics` vs. `Test Mean`):** Even after you enter a known $\sigma$ inside `Test Mean`, JMP's `Summary Statistics` box STILL computes `Lower/Upper 95% Mean` using the **sample $s$** and the **$t_{n-1}$ distribution**! Because $t_{0.975;\,n-1} > z_{0.975} = 1.96$ (and $s$ differs from $\sigma$), JMP's `Summary Statistics` 95%-CI can disagree with a $z$-test conducted with known $\sigma$.

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 ("Not Rejected = Proven True"):** Writing *"Because $p > 0.05$, we proved $H_0$ is true"* loses immediate points. Always say: *"No statistically significant evidence against $H_0$ was found"* (*"keine Hinweise gegen $H_0$"*).
> - **Trap 2 (Choosing Sidedness After Seeing the Data):** Seeing $z = 1.80$ ($p_{\text{2-sided}} = 0.072$, not significant) and switching to one-sided ($p_{\text{1-sided}} = 0.036$) is invalid $p$-hacking! Sidedness must be locked before viewing data `[Kap. 5, p. 9]`.
> - **Trap 3 (Putting the Research Claim in $H_0$):** If a drug aims to *lower* blood pressure below $140$, the claim $\mu < 140$ goes in **$H_a$**, NOT $H_0$! $H_0$ holds the equality ($\mu \ge 140$) `[Kap. 5, p. 3]`.
> - **Trap 4 (Equating Significance with Practical Relevance):** With $n = 1{,}000{,}000$, $p < 0.001$ can occur for a $0.001\text{ mm}$ difference that nobody cares about; conversely, too small $n$ misses truly important effects. Always evaluate effect size and CI against the domain-defined $d$ `[Kap. 5, pp. 12–14]`.
> - **Trap 5 (Forgetting Factor 2 in Two-Sided $p$-Value):** Two-sided $p = 2\cdot P(Z > |z|)$; one-sided has **no** factor of 2.
> - **Trap 6 (JMP `Summary Statistics` CI vs. Known-$\sigma$ $z$-Test):** JMP's `Lower/Upper 95% Mean` always uses sample $s$ and $t_{n-1}$, never the known $\sigma$ and $z$ entered in `Test Mean`.

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do** | `blatt06.pdf` — A1, A2 | Pen, calculator & $z$-table | Full 4-step $z$-test by hand (two-sided & one-sided), computing all 3 decision rules (acceptance region, $z$, $p$-value) at $\alpha = 5\%$ vs. $1\%$, writing plain-language conclusions | No |
| **Must-Do** | `blatt06.pdf` — A3a–A3c | New JMP table (A3a) & `JMP_Tabelle_zu_z-Test.jmp` | `Analyze > Distribution > Test Mean` with `Enter True Standard Deviation`, comparing `Summary Statistics` $s$/$t$-CI vs. $\sigma$/$z$-test, building `Normal Quantile()` & `Normal Distribution()` formula columns when no raw data exist | Partial (`JMP_Tabelle_zu_z-Test.jmp` contains worked formula columns for A2/A3) |
| **Recommended** | `Kap. 5` slides — Quick Checks 1–3 | Self-test (pp. 3, 9, 13–14) | Hypothesis direction, two-sided vs. one-sided decision boundary, significance vs. relevance | Yes (in slides) |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. A two-sided $z$-test at $\alpha = 5\%$ yields $z = 1.80$. What is the decision, and why?
> **Do not reject $H_0$**, because $|z| = 1.80 < 1.96 = z_{0.975}$ (equivalently $p = 2\cdot P(Z > 1.80) = 0.072 > 0.05$). It would only have been significant in a pre-specified right-sided test ($1.80 > 1.645$).

> [!question]- 2. A manufacturer claims mean fill volume is *strictly less than* 500 ml, and you want to test whether the data prove this claim. Write $H_0$ and $H_a$.
> $H_0: \mu \ge 500$ vs. $H_a: \mu < 500$ (left-sided test: what we want to prove goes in $H_a$, equality stays in $H_0$).

> [!question]- 3. Suppose a two-sided $z$-test yields $z = 2.20$. Why does it reject $H_0$ at $\alpha = 5\%$ yet fail to reject $H_0$ at $\alpha = 1\%$?
> Because its critical value (**Kritischer Wert**) increases from $z_{0.975} = 1.960$ ($\alpha = 5\%$) to $z_{0.995} = 2.576$ ($\alpha = 1\%$)—equivalently $p = 0.0278$ lies between $0.01$ and $0.05$. Lowering $\alpha$ demands stronger evidence to guard against a Type I error, widening the acceptance region.

> [!question]- 4. For a synthetic sample ($n = 12$, $\mu_0 = 100$, known $\sigma = 10$), why can JMP's `Summary Statistics` 95%-CI still contain $\mu_0 = 100$ even when `Test Mean` (with `Enter True Standard Deviation = 10`) rejects $H_0$ at $\alpha = 5\%$?
> `Summary Statistics` builds `Lower/Upper 95% Mean` using the sample standard deviation $s$ and the wider $t_{n-1}$ quantile ($t_{0.975;\,11} = 2.201$), whereas `Test Mean` with known $\sigma$ uses $\sigma = 10$ and $z_{0.975} = 1.960$.

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **Alternativhypothese ($H_a / H_1$)** | Alternative hypothesis | Research claim to prove; strictly $\neq, >, <$ |
| **Annahmebereich** | Acceptance region | Interval of $\bar{x}$ where $H_0$ is not rejected (two-sided or one-sided) |
| **Einseitiger / Zweiseitiger Test** | One-sided / Two-sided test | Direction fixed *before* seeing data ($>$ or $<$ vs. $\neq$) |
| **Fehler 1. Art ($\alpha$)** | Type I error | Rejecting a true $H_0$ (false positive); controlled by $\alpha$ (usually 5%) |
| **Fehler 2. Art ($\beta$)** | Type II error | Failing to reject a false $H_0$ (false negative); target $\beta < 20\%$ |
| **Kritischer Wert** | Critical value | Quantile cutoff separating acceptance and rejection regions ($\pm 1.960$ or $\pm 1.645$ at $\alpha = 5\%$) |
| **Nullhypothese ($H_0$)** | Null hypothesis | Skeptic's position ("no effect"); ALWAYS includes equality ($=, \le, \ge$) |
| **Praktische Relevanz ($d$)** | Practical relevance (effect size) | Domain-meaningful difference $d$; distinct from statistical significance! |
| **$p$-Wert** | $p$-value | Prob. under $H_0$ of observing a result at least as extreme; reject $H_0$ if $p < \alpha$ |
| **Signifikanzniveau ($\alpha$)** | Significance level | Pre-specified max Type I error probability (typically 5% or 1%) |
| **Statistisch signifikant** | Statistically significant | $H_0$ rejected ($p < \alpha$); does NOT automatically imply practical importance |
| **Teststärke (Power, $1 - \beta$)** | Statistical power | Prob. of rejecting $H_0$ when $H_a$ is true (target $\ge 80\%$); depends on $\alpha, n, d/\sigma$ |
| **Teststatistik ($z$)** | Test statistic | Standardized distance from $H_0$: $z = (\bar{x} - \mu_0)/(\sigma/\sqrt{n})$ |
