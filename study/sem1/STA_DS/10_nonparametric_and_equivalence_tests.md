---
course: STA_DS
semester: sem1
chapter: 10
title: Nonparametric Tests & Equivalence Tests (TOST)
german_title: "Woche 10: nicht-parametrische Tests und Äquivalenztests"
exam_relevance: high
status: up_to_date
last_condensed: 2026-12-12
tags:
  - sta_ds
  - sem1
---

# 10 — Nonparametric Tests & Equivalence Tests (Woche 10: nicht-parametrische Tests und Äquivalenztests)

> **Sources:** [Nichtparametrische Tests und Äquivalenztests.pdf](../../../originals/sem1/STA_DS/Woche%2010%EF%BC%9A%20nicht-parametrische%20Tests%20und%20%C3%84quivalenztests/Nichtparametrische%20Tests%20und%20%C3%84quivalenztests.pdf) (pp. 1–18; visually verified), [blatt09.pdf](../../../originals/sem1/STA_DS/Woche%2010%EF%BC%9A%20nicht-parametrische%20Tests%20und%20%C3%84quivalenztests/blatt09.pdf) (pp. 1–2; visually verified), [[155670] David Meintrup.md](../../../originals/sem1/STA_DS/Allgemeines/Nachrichten%20und%20Ank%C3%BCndigungen/26-12-08%20Infos%20zu%20Freitag%2011.12.%20und%20Montag%2014.02/%5B155670%5D%20David%20Meintrup.md); Dataset: `Studierende.jmp`
> **Exam Relevance:** `High (STA_DS Theory Exam 01.02.2027)` · **Explicitly EXCLUDED from `STAPRA_DS` JMP Practical Exam (18.12.2026)** per `[155670]` | **Last Condensed:** `2026-12-12`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

Week 10 closes two critical gaps left by classical $t$-tests. First, when sample sizes are small ($n < 30$) and normality is doubtful, skewed, outlier-contaminated, or data are ordinal, **nonparametric rank tests** (**nichtparametrische Tests**) replace raw measurements with **ranks** (**Ränge**) so extreme outliers lose their leverage — giving an exact counterpart for every $t$-test (**Wilcoxon Vorzeichen-Rangtest** for 1-sample and paired quantitative symmetric data; **Wilcoxon-Rangsummentest / Mann-Whitney-U** for 2 independent quantitative or ordinal samples). Second, because a non-significant $t$-test **never** proves equality, proving practical equality requires flipping the hypotheses and running an **equivalence test** (**Äquivalenztest** via **TOST** — *Two One-Sided $t$-Tests*) against a pre-specified **equivalence margin** (**Äquivalenzgrenze**, $\varepsilon$). At significance level $\alpha = 5\%$, TOST proves equivalence if and only if both one-sided tests satisfy $p < \alpha$ — equivalently, the **90% confidence interval** $(1 - 2\alpha)$ lies completely inside $[-\varepsilon;\; +\varepsilon]$ (or $[\mu_0 - \varepsilon;\; \mu_0 + \varepsilon]$).

```mermaid
flowchart TD
    A["What is your research goal?"] --> B["Prove a Difference (Unterschied zeigen)"]
    A --> C["Prove Practical Equality (Gleichheit zeigen)"]
    B --> B1{"Normal plausible or n >= 30?"}
    B1 -- Yes --> B2["Classical t-Test (1-Sample / Paired / Welch)"]
    B1 -- "No (small n, outliers, skewed, ordinal)" --> B3{"Sample structure?"}
    B3 -- "1 Sample or Paired (quantitative + symmetric)" --> B4["Wilcoxon Vorzeichen-Rangtest (Signed-Rank)"]
    B3 -- "2 Independent (any dist, incl. ordinal)" --> B5["Wilcoxon-Rangsummentest (Mann-Whitney-U)"]
    C --> C1["Fix epsilon BEFORE data -> Run TOST (Equivalence Test)"]
    C1 --> C2{"max(p_1, p_2) < alpha? (90%-CI inside [-eps, +eps])"}
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets (`STA_DS` Theory Exam — Excluded from Dec 18 JMP Practical Exam):**
> - **1-to-1 Nonparametric Counterparts (`Slides`, p. 5):**
>   - **1-Sample $t$-test** $\leftrightarrow$ **Wilcoxon-Vorzeichen-Rangtest** (*Signed-Rank*, Sec. 6.1.4) — requires **quantitative** data + **symmetric** distribution!
>   - **Paired $t$-test** $\leftrightarrow$ **Wilcoxon-Vorzeichen-Rangtest auf Differenzen** (Sec. 6.2.6) — requires **quantitative** pairs + **symmetric** differences $D = A - B$!
>   - **Independent 2-Sample $t$-test** $\leftrightarrow$ **Wilcoxon-Rangsummentest = Mann-Whitney-U** (Sec. 6.2.7) — **NO distributional assumption** and **valid for ordinal data**!
> - **Signed-Rank Statistic (`Slides`, pp. 5–6):** Compute $d_k = x_k - \text{Me}_0$, rank $|d_k|$ (averaged ranks for ties), attach signs to get $s_k$ ($0$ if $d_k = 0$), and sum:
>   $$w = \frac{1}{2}\sum_{k=1}^n s_k \qquad \text{(approx. } t = \frac{w}{\sqrt{\operatorname{var}(w)}} \sim t_{n-1} \text{ for } n \ge 20\text{)}$$
> - **Rank-Sum Statistic (`Slides`, p. 9):** Pool both independent samples ($n = n_1 + n_2$), rank jointly (averaged ranks for ties), sum ranks of the (smaller) first sample $t_1$ (checksum $t_1 + t_2 = \frac{n(n+1)}{2}$). For $n_1, n_2 \ge 10$:
>   $$E(T_1) = \frac{n_1(n+1)}{2}, \quad \operatorname{var}(T_1) = \frac{n_1 n_2 (n+1)}{12}, \quad z = \frac{t_1 - E(T_1) \pm \frac{1}{2}}{\sqrt{\operatorname{var}(T_1)}} \sim N(0,1)$$
> - **Equivalence Test — TOST (`Slides`, pp. 13–14):** Set $\varepsilon$ **before** viewing data. Hypotheses flip: $H_0: |\mu - \mu_0| \ge \varepsilon$ vs. $H_a: |\mu - \mu_0| < \varepsilon$. Run two one-sided $t$-tests ($t_1$ against $\mu_0 + \varepsilon$, $t_2$ against $\mu_0 - \varepsilon$).
>   $$\text{Equivalent at level } \alpha \iff \max(p_1, p_2) < \alpha \iff (1 - 2\alpha)\text{-CI} \subset [\mu_0 - \varepsilon;\; \mu_0 + \varepsilon]$$
>   At $\alpha = 5\%$, check the **`90%-CI`** (NOT the 95%-CI!).

---

## 3. Full Self-Contained Explanation

### 3.1 When the $t$-Test Fails & Why Ranks Work (`Slides`, pp. 1–4, 11)

- **The Small-$n$ Normality Dilemma:** For $n \ge 30$, the Central Limit Theorem (**ZGWS**) protects the $t$-test (caution still needed for ordinal scales). For small $n$, checking normality via histograms, QQ-plots, skewness/kurtosis, or Shapiro-Wilk has very low power — precisely where normality matters most!
- **Why Outliers Cripple $t$-Tests:** Extreme outliers inflate the sample standard deviation $s$, inflating $\text{SE} = s/\sqrt{n}$ and shrinking $t$, which can mask a real effect (`Bulbs.jmp`, $n=20$, Kurtosis $3.3$, 2 outliers: $t$-test $p = 0.083$ vs. Signed-Rank $p = 0.029$, `Slides`, pp. 6–7).
- **Rank Transformation:** Replacing raw values (e.g., `3, 5, 6, 8, 9, 11, 12, 72`) with ranks (`1, 2, 3, 4, 5, 6, 7, 8`) strips `72` of its leverage — it is simply "rank 8" whether it equals `72` or `720`.
- **Trade-off (*Was es kostet*, `Slides`, p. 11):** (1) When data truly are normal, nonparametric tests lose slightly in Power compared to $t$-tests (when normality fails or outliers exist, nonparametric tests are markedly superior); (2) conclusions refer to **medians / location shifts** rather than arithmetic means (*Aussage über Mediane statt Mittelwerte*); (3) **Rule of thumb:** Pick the test **before** analyzing — never run both and cherry-pick the smaller $p$-value!

### 3.2 Wilcoxon Signed-Rank Test (**Wilcoxon-Vorzeichen-Rangtest**, 1-Sample & Paired) (`Slides`, pp. 5–8)

Tests the **Median** ($\text{Me}$) against $\text{Me}_0$ (1-sample) or the median of paired differences $\text{Me}_D$ against $0$ ($D = A - B$). Under symmetry, $\text{Me} = \mu$ (and $\text{Me}_D = 0 \iff \mu_1 = \mu_2$).

**4-Step Hand Recipe (`Slides`, p. 5):**
1. Compute differences $d_k = x_k - \text{Me}_0$ (or $d_k = a_k - b_k$ for paired samples).
2. Sort absolute differences $|d_k|$ from smallest to largest and assign **averaged ranks** (**gemittelte Ränge**) for ties (note: in Prof. Meintrup's slide convention on p. 5, zero differences $d_k = 0$ participate in the initial rank numbering, e.g., three zeros take averaged rank $2$, then receive signed rank $s_k = 0$).
3. Attach the sign of $d_k$ ($+, -, 0$) to each rank to obtain signed ranks $s_k$.
4. Compute the test statistic:
   $$w = \frac{1}{2}\sum_{k=1}^n s_k$$
   *(When there are no zero differences, $w = R_+ - \frac{n(n+1)}{4}$, where $R_+$ is the sum of positive ranks `[blatt09, A1b]`. Values of $w$ close to $0$ support $H_0$.)*

- **$p$-Value:**
  - **Exact (small $n$):** Enumerate all $2^n$ equally likely sign patterns under $H_0$; two-sided $p = 2\cdot\min(p_r, p_l)$ (e.g., `CarTires.jmp`, $n=10$ cars, skewness $0.42 \approx$ symmetric: $w = -22.5$, exact $p = 0.0215$).
  - **Approximate ($n \ge 20$):** $t = \frac{w}{\sqrt{\operatorname{var}(w)}} \approx t_{n-1}$.
- **Strict Assumptions:** (1) Random sample (or dependent random pairs), (2) **quantitative** variable (differences $d_k$ must be meaningful — **NOT valid for ordinal data!**), (3) **symmetric** distribution (of $X$ or of $D$).
- **JMP Click-Path:** `Analyze > Distribution` → `Y, Columns` (for paired: first create formula column `Difference = A - B`) → `▼ > Test Mean` → enter $\text{Me}_0$ (or `0`) and check **`Wilcoxon Signed Rank`** (`Slides`, p. 6; `blatt09`, A4–A5).

### 3.3 Wilcoxon Rank-Sum Test (**Wilcoxon-Rangsummentest = Mann-Whitney-U**, 2 Independent) (`Slides`, pp. 9–10)

Compares two **independent** samples of sizes $n_1$ and $n_2$ ($n = n_1 + n_2$) with **zero distributional assumptions** — works for skewed, outlier-heavy, and **ordinal** data (e.g., 1–5 course ratings, `Slides`, pp. 10–11; `Citations.jmp`: 12 Marketing [median `10.5`] vs. 14 Statistics [median `21.5`] articles with outliers 72 & 59 → pooled $t$-test $p = 0.24$, Wilcoxon approx $p = 0.011$, exact $p = 0.009$).

**Step-by-Step Hand Recipe (`Slides`, p. 9):**
1. Combine all $n = n_1 + n_2$ observations into one sorted list and assign ranks $1, \dots, n$ (averaged ranks for ties).
2. Sum the ranks belonging to each group: $t_1$ (first/smaller group) and $t_2$. **Mandatory checksum:** $t_1 + t_2 = \frac{n(n+1)}{2}$.
3. Compute $p$-value:
   - **Exact (small $n$):** Count how many of the $\binom{n}{n_1}$ equally likely rank assignments yield a rank sum at least as extreme as $t_1$ (`JMP Pro: Exact Tests`).
   - **Approximate ($n_1, n_2 \ge 10$):** Use **continuity correction** (**Stetigkeitskorrektur**) $\pm\frac{1}{2}$ (shrinks $|t_1 - E(T_1)|$ toward $0$: $-\frac{1}{2}$ if $t_1 > E(T_1)$, $+\frac{1}{2}$ if $t_1 < E(T_1)$):
     $$E(T_1) = \frac{n_1(n+1)}{2}, \qquad \operatorname{var}(T_1) = \frac{n_1 n_2 (n+1)}{12}, \qquad z = \frac{t_1 - E(T_1) \pm \frac{1}{2}}{\sqrt{\operatorname{var}(T_1)}} \sim N(0,1)$$
- **JMP Click-Path:** `Analyze > Fit Y by X` → `X, Factor` (group), `Y, Response` (metric or numeric ordinal code) → `▼ > Nonparametric > Wilcoxon Test` (`Slides`, p. 9; `blatt09`, A6a).

### 3.4 Equivalence Tests — TOST (**Äquivalenztests**, Sec. 6.3) (`Slides`, pp. 12–17)

*"Not knowing something is false does not prove it is true"* (`Slides`, p. 12 — e.g., Brewery fill volume $p = 0.13$ does NOT prove old and new lines fill equally). To **prove practical equality**, reverse the hypotheses:

- **Equivalence Margin (**Äquivalenzgrenze**, $\varepsilon > 0$):** Largest deviation still deemed practically irrelevant — a **domain decision fixed BEFORE data collection** by experts, never chosen from the data.
- **Flipped Hypotheses (1-Sample; analogously for paired $\delta$ or independent $\mu_1 - \mu_2$ around $0$):**
  $$H_0: |\mu - \mu_0| \ge \varepsilon \quad (\text{not equivalent}) \qquad \text{vs.} \qquad H_a: |\mu - \mu_0| < \varepsilon \quad (\text{equivalent})$$
- **TOST Decomposition (*Two One-Sided $t$-Tests*, `Slides`, p. 13):**
  1. **Test 1 (*nicht zu groß* — left-sided):** $H_0: \mu \ge \mu_0 + \varepsilon$ vs. $H_a: \mu < \mu_0 + \varepsilon$, with $t_1 = \frac{\bar{x} - (\mu_0 + \varepsilon)}{s/\sqrt{n}}$.
  2. **Test 2 (*nicht zu klein* — right-sided):** $H_0: \mu \le \mu_0 - \varepsilon$ vs. $H_a: \mu > \mu_0 - \varepsilon$, with $t_2 = \frac{\bar{x} - (\mu_0 - \varepsilon)}{s/\sqrt{n}}$.
  - **Decision:** Conclude equivalence iff **BOTH** one-sided tests reject at $\alpha$: $p_1 < \alpha$ **AND** $p_2 < \alpha \iff \max(p_1, p_2) < \alpha$.
  - **Assumptions:** Identical to the corresponding $t$-test (normal distribution or $n \ge 30$).
- **Exact CI Shortcut (`Slides`, p. 14):** TOST rejects at level $\alpha \iff$ the **$(1 - 2\alpha)$-CI** lies completely inside $[\mu_0 - \varepsilon;\; \mu_0 + \varepsilon]$ (or $[-\varepsilon;\; +\varepsilon]$). At $\alpha = 5\%$, each one-sided test puts $5\%$ in one tail $\implies$ **$90\%$-CI** ($1 - 2(0.05) = 0.90$)!

**The Four Possible Equivalence vs. Difference Outcomes (`Slides`, pp. 14–17):**

| Case | 90%-CI vs. $0$ (or $\mu_0$) and $[-\varepsilon, +\varepsilon]$ (or $[\mu_0-\varepsilon, \mu_0+\varepsilon]$) | Interpretation | Slide Example |
|:----:|:-------------------------------------------------------------------------------------------------------|:---------------|:--------------|
| **1** | Contains $0$ (or $\mu_0$) **AND** completely inside equivalence zone | **Äquivalent, nicht verschieden** (*Equivalent, no difference*) | `Resistance.jmp` ($\mu_0=50\,\Omega$, $\varepsilon=0.6\,\Omega$, 90%-CI $[49.42; 50.46]$), `Supermarkets.jmp` ($\varepsilon=0.50\,\text{€}$, 90%-CI $[-0.17; 0.03]$) |
| **2** | Excludes $0$ (or $\mu_0$) **AND** completely inside equivalence zone | **Verschieden — und doch äquivalent** (*Statistically different, practically irrelevant*; typical at large $n$) | Quick Check 5 ($\varepsilon=0.5\text{ mg}$, 90%-CI $[0.2; 0.4]$) |
| **3** | Contains $0$ (or $\mu_0$) **AND** extends outside equivalence zone | **Keine Aussage möglich** (*Inconclusive — sample too small!*) | `Restaurant.jmp` ($n=25/\text{grp}$, $\varepsilon=10\,\text{€}$, 90%-CI $[-17.7; 2.9]$, $t$-test $p=0.23$, TOST $p=0.337$) |
| **4** | Excludes $0$ (or $\mu_0$) **AND** lies outside / crosses outside equivalence zone | **Verschieden, nicht äquivalent** (*Different & not proven equivalent*) | Large real effect beyond $\varepsilon$ |

- **JMP Click-Paths (`Slides`, pp. 14–15; `blatt09`, A5c & A6c):**
  - **1-Sample / Paired (on `Difference` column):** `Analyze > Distribution` → `Y, Columns` → `▼ > Test Equivalence` (enter `Target` $= \mu_0$ or `0`, `Difference considered practically zero` $= \varepsilon$).
  - **2 Independent Samples:** `Analyze > Fit Y by X` → `X, Factor`, `Y, Response` → `▼ > Equivalence Test` (enter practical difference threshold $\varepsilon$).

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 (Thinking Signed-Rank Has "No Assumptions"):** False! The **Wilcoxon-Vorzeichen-Rangtest** drops normality, but STILL requires **quantitative** data (to form differences) and a **symmetric** distribution! Only the **Wilcoxon-Rangsummentest** has no distributional assumption and accepts **ordinal** data.
> - **Trap 2 (Using a 95%-CI for a 5% Equivalence Test):** At $\alpha = 5\%$, TOST matches the **`90%-CI`** ($1 - 2\alpha$), NOT the 95%-CI! Using a 95%-CI corresponds to $\alpha = 2.5\%$ per one-sided test.
> - **Trap 3 (Setting $\varepsilon$ After Seeing the Data):** Choosing the equivalence margin $\varepsilon$ post-hoc invalidates the test; $\varepsilon$ MUST be set by domain experts **before** data collection.
> - **Trap 4 (Running Both $t$-Test and Wilcoxon and Picking the Smaller $p$-Value):** Explicitly forbidden (*p*-hacking)! Decide the test up front from design, scale, and sample size (`Slides`, p. 11).
> - **Trap 5 (Confusing "Not Equivalent" with "Different"):** In Case 3 (`Restaurant.jmp`: $t$-test $p = 0.23$, TOST $p = 0.34$), **neither** difference **nor** equivalence is proven — the study simply lacked enough observations!
> - **Trap 6 (Scope Boundary for Dec 18 JMP Practical Exam):** Week 10 topics are **excluded** from the Dec 18 `STAPRA_DS` JMP exam (`[155670]`), but are **fully examinable** in the `STA_DS` theory exam (01.02.2027)!

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do (`STA_DS`)** | `blatt09.pdf` — A1, A2, A3 | Pen & calculator | Hand computation of exact Signed-Rank ($w$, $2^n$ subsets) & Rank-Sum ($t_1, E(T_1), \binom{n}{n_1}$); outlier effect on $t$-test vs. rank invariance; 5 core true/false conceptual checks | No |
| **Must-Do (`STA_DS`)** | `blatt09.pdf` — A4, A5, A6 | `Studierende.jmp` (JMP) | `Test Mean` (`Wilcoxon Signed Rank` vs. $t$-test on skewed vs. symmetric data), `Difference` formula + `Test Equivalence` (Target 0) + 4-case classification, `Fit Y by X > Nonparametric > Wilcoxon Test` on ordinal `Sport Stufe` & `Equivalence Test` | No |
| **Recommended** | Week 10 slides — Quick Checks 1–5 | Self-test (pp. 3, 7, 10–11, 16–17) | Paired normality target, outlier inflation of $s$, ordinal test choice, Case 3 inconclusive, Case 2 different-yet-equivalent | Yes (in slides) |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. Why can you use the Wilcoxon Rank-Sum Test (Mann-Whitney-U) on 1–5 ordinal ratings from two independent groups, whereas the Wilcoxon Signed-Rank Test is invalid for ordinal data?
> The **Wilcoxon-Rangsummentest** only compares ordering across pooled observations and makes no distributional assumption; the **Wilcoxon-Vorzeichen-Rangtest** computes numerical differences ($x_k - \text{Me}_0$), which requires a quantitative scale and a symmetric distribution.

> [!question]- 2. In a two-group comparison with equivalence margin $\varepsilon = 0.5\text{ mg}$, the 90%-CI for the mean difference is $[0.2;\; 0.4]\text{ mg}$. Which of the four equivalence outcomes applies?
> **Case 2 — statistically different, yet practically equivalent** (*verschieden — und doch äquivalent*): the CI excludes $0$ (statistically significant difference) while lying completely inside $[-0.5;\; +0.5]$ (practically irrelevant).

> [!question]- 3. Why does a TOST equivalence test at significance level $\alpha = 5\%$ correspond to a **90%** confidence interval rather than a 95% confidence interval?
> TOST runs two one-sided $t$-tests each at level $\alpha = 5\%$ (one in the upper tail, one in the lower tail), leaving $1 - 2\alpha = 90\%$ probability mass in the center.

> [!question]- 4. A study gets $p = 0.23$ on a classical $t$-test and $\max(p_1, p_2) = 0.34$ on an equivalence test. What is the only valid conclusion?
> **Case 3 — no conclusion possible (*keine Aussage möglich*)**: the sample is too small, so the confidence interval covers $0$ while extending beyond $\pm\varepsilon$; neither a difference nor equivalence has been demonstrated.

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **Äquivalenzgrenze ($\varepsilon$)** | Equivalence margin | Max practically irrelevant deviation; set by domain experts *before* data collection |
| **Äquivalenztest (TOST)** | Equivalence test (Two One-Sided $t$-Tests) | Proves practical equality ($H_a: \lvert \mu - \mu_0 \rvert < \varepsilon$); equivalent iff $\max(p_1, p_2) < \alpha \iff 90\%\text{-CI} \subset [\mu_0 - \varepsilon, \mu_0 + \varepsilon]$ |
| **Gemittelte Ränge** | Averaged ranks (mid-ranks) | Assigned to tied observations in both Wilcoxon rank tests |
| **Mann-Whitney-U-Test** | Mann–Whitney $U$ test | Equivalent name for **Wilcoxon-Rangsummentest** (2 independent samples) |
| **Nichtparametrischer Test** | Nonparametric (rank) test | Distribution-free / outlier-robust alternative to $t$-tests using ranks |
| **Stetigkeitskorrektur** | Continuity correction ($\pm\frac{1}{2}$) | Applied in normal approximation ($n_1, n_2 \ge 10$) of Wilcoxon Rank-Sum test |
| **Wilcoxon-Rangsummentest** | Wilcoxon rank-sum test | 2 independent samples ($t_1 = \sum\text{ranks}_1$); NO distributional assumption; works on ordinal data |
| **Wilcoxon-Vorzeichen-Rangtest** | Wilcoxon signed-rank test | 1-sample or paired differences ($w = \frac{1}{2}\sum s_k$); requires quantitative + symmetric distribution |
