---
course: STA_DS
semester: sem1
chapter: 08
title: Structure & Critique of Statistical Studies
german_title: "Woche 8: Statistische Studien"
exam_relevance: high
status: up_to_date
last_condensed: 2026-12-12
tags:
  - sta_ds
  - sem1
---

# 08 — Structure & Critique of Statistical Studies (Woche 8: Statistische Studien)

> **Sources:** [Statistik Aufbau statistischer Studien.pdf](../../../originals/sem1/STA_DS/Woche%208%EF%BC%9A%20Statistische%20Studien/Statistik%20Aufbau%20statistischer%20Studien.pdf) (pp. 1–12; visually verified), [FallstudieRaucher.pdf](../../../originals/sem1/STA_DS/Woche%208%EF%BC%9A%20Statistische%20Studien/FallstudieRaucher.pdf) (pp. 1–2; visually verified), [Streaming.pdf](../../../originals/sem1/STA_DS/Woche%208%EF%BC%9A%20Statistische%20Studien/Streaming.pdf) (pp. 1–2; visually verified); Datasets: `FallstudieRaucher.jmp`, `Streaming.jmp`
> **Exam Relevance:** `High (Study Critique Questions + Vernissage Poster Blueprint)` | **Last Condensed:** `2026-12-12`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

Week 8 zooms out from individual formulas to show how a **complete empirical study** is planned, executed, documented, and critiqued. Nearly all empirical studies—and your Data Science Vernissage poster—follow the 5-part **IMRaD** structure (**Einleitung**, **Material und Methoden**, **Ergebnisse**, **Diskussion**, **Schlussfolgerung**), which maps directly onto the Week 2 **ADC–ADC** workflow. The centerpiece concepts for exams are: (1) **strict section discipline** (hypotheses before data, facts-only in Results, critique/relevance in Discussion), (2) distinguishing **statistical significance** ($0 \notin \text{CI}$) from **guaranteed practical relevance** (entire CI exceeds $d$), and (3) diagnosing the **6 classic study mistakes** (demonstrated in real student case studies `FallstudieRaucher.pdf` and `Streaming.pdf`!).

```mermaid
flowchart LR
    A["1. Einleitung (Ask: Question + H_0/H_a BEFORE Data)"] --> B["2. Methoden (Design & Collect: Sample, Randomization, Test, alpha, n)"]
    B --> C["3. Ergebnisse (Analyze: Plots, Stats, Assumptions, p & CI — Facts Only!)"]
    C --> D["4. Diskussion (Document: Relevance vs d, Weaknesses, Transferability)"]
    D --> E["5. Schluss (Conclude: 1-Sentence Plain Takeaway)"]
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets:**
> - **IMRaD Mapping & Four Unbreakable Rules `[Kap. 6.4, p. 2]`:**
>   1. **Einleitung (*Introduction*, Ask):** Research question + $H_0, H_a$ fixed **BEFORE** data collection.
>   2. **Material und Methoden (*Methods*, Design & Collect):** Everything needed to replicate the study—including $\alpha$, relevant difference $d$, estimated $s$, planned $n$, measurement protocol, and test choice.
>   3. **Ergebnisse (*Results*, Analyze):** Objective facts **without interpretation**—summary stats, graphics, assumption checks (QQ-plot/Shapiro-Wilk), test statistic, $p$-value, and **CI for the effect**.
>   4. **Diskussion (*Discussion*, Document):** **Only here** do you evaluate practical relevance, post-hoc weaknesses/power loss, confounding, and transferability (*Übertragbarkeit*).
>   5. **Schlussfolgerung / Fazit (*Conclusion*, Conclude):** Crisp 1-sentence answer for decision-makers.
> - **CI vs. Practical Relevance Criterion (`Kap. 6.4`, pp. 7 & 9–10):**
>   - **$0$ outside 95%-CI** $\implies$ **statistically significant** (*statistisch signifikant*).
>   - **Point estimate $> d$, but CI extends below $d$** (e.g., $d = 2$, estimate $= 2.52$, 95%-CI $= [0.55;\, 4.49]$) $\implies$ **significant, but practical relevance is NOT guaranteed** (*Signifikant, Relevanz nicht gesichert*)!
>   - **Entire CI strictly above $d$** $\implies$ **practical relevance IS guaranteed**!
> - **The 6 Typical Study Mistakes (`Kap. 6.4.3`, p. 10):** (1) "Proving" equality via non-significance, (2) changing test direction post-hoc, (3) collecting groups with different methods, (4) asserting assumptions without checking them, (5) guessing $\sigma$ instead of running a pilot study, (6) equating significance with relevance.

---

## 3. Full Self-Contained Explanation

### 3.1 The 5-Step Pre-Study Checklist (**Checkliste für den Test in einer Studie**) `[Kap. 6.4, p. 4]`

1. **Before (*Vorher*):** Lock $H_0, H_a$, sidedness, $\alpha$, target Power ($1-\beta$), relevant difference $d$, and pilot spread $s \to$ compute required $n$.
2. **Design:** Draw random sample, randomize treatment assignment (if causal claim desired), measure **both groups identically**.
3. **Data (*Daten*):** Clean data, compute descriptive stats, plot distributions, verify test assumptions (independence, QQ-plot, Shapiro-Wilk).
4. **Test:** Compute test statistic, $p$-value, point estimate of the effect, and **95%-CI for the effect**.
5. **Interpretation (*Deutung*):** Separate significance from practical relevance using the CI, evaluate generalizability, and state limitations honestly.

### 3.2 Benchmark Model Study: "Learning with Music" (**Fallstudie: Lernen mit Musik**) `[Kap. 6.4.2, pp. 5–9, 12]`

- **Introduction:** *"Does listening to music while studying change memory performance?"* Two-sided $H_0: \mu_{\text{Music}} = \mu_{\text{No Music}}$ vs. $H_a: \mu_{\text{Music}} \neq \mu_{\text{No Music}}$ (both improvement and impairment are plausible).
- **Methods:** 54 students randomly selected and **randomized** into 27 Music (classical) vs. 27 No Music (quiet room); memorize 30 objects in 5 min; independent 2-sample $t$-test at $\alpha = 5\%$; planned for Power $= 95\%$ at $d = 2$ objects assuming $s = 2 \implies n = 27$ per group.
- **Results:** Music $\bar{x} = 9.63$ ($s = 3.52$), No Music $\bar{x} = 12.15$ ($s = 3.70$); Shapiro-Wilk $p = 0.28$ and $p = 0.16$ + clean QQ-plots $\implies t$-test valid; $t = 2.56$, $p = 0.013$, difference $= 2.52$ objects, **95%-CI $= [0.55;\, 4.49]$**.
- **Discussion:**
  - *Significance vs. Relevance:* $0 \notin [0.55;\, 4.49]$ (significant) and $2.52 > 2$, **but** the CI reaches down to $0.55 < 2 \implies$ a practically negligible effect cannot be ruled out!
  - *Planning Weakness:* Actual $s \approx 3.6$ was much larger than guessed $s = 2$, dropping actual Power for $d = 2$ from $95\%$ to **$\approx 50\%$**! A replication needs $\approx 90$ subjects per group (and a small **pilot study** / **Vorstudie** to estimate $s$).
  - *Causality & Transferability:* Causal because it was a **randomized experiment**, **but** only valid for classical music, short memorization tasks, and students.
- **Conclusion:** Classical music impairs short-term memorization by ~2.5 objects on average—turn off music when memorizing.

### 3.3 The 6 Typical Mistakes & Critiquing Real Case Studies `[Kap. 6.4.3, p. 10; FallstudieRaucher.pdf; Streaming.pdf]`

| # | Typical Mistake (**Typischer Fehler**) | Why It Breaks the Study | Correct Remedy |
|:-:|:---------------------------------------|:------------------------|:---------------|
| 1 | **Gleichheit „nachweisen“** (*"Proving" equality*) | Non-significant ($p \ge \alpha$) only means "no evidence against $H_0$", never equality | Specify an equivalence margin and run an **Äquivalenztest** ([Chapter 10](10_nonparametric_and_equivalence_tests.md)) `[Kap. 6.4, p. 11]` |
| 2 | **Richtung nachträglich ändern** (*Switching direction post-hoc*) | Invalidates $\alpha$ and $p$-value ($p$-hacking) | Choose **two-sided** up front whenever either direction is conceivable |
| 3 | **Gruppen verschieden erheben** (*Different data-collection modes*) | Introduces **systematic error (Bias)** confounded with group membership | Measure all groups with the exact same instrument & setting |
| 4 | **Voraussetzungen behaupten** (*Asserting assumptions unchecked*) | Test validity is unsubstantiated | Document with histograms, QQ-plots, and Shapiro-Wilk $p$-values |
| 5 | **Standardabweichung raten** (*Guessing $s$ without data*) | Underestimating $s$ collapses actual Power (e.g., 95% $\to$ 50%) | Estimate $s$ from literature or a small **Vorstudie** (pilot study) |
| 6 | **Signifikanz = Relevanz** (*Equating $p < \alpha$ with importance*) | Huge $n$ makes tiny effects significant | Always check the **95%-CI** against the pre-defined relevance threshold $d$ |

**Applying the Critique Checklist to the Two Course Case Studies:**
- **`FallstudieRaucher.pdf` (THI vs. UJA student smokers, $n_1 = n_2 = 32$):**
  - *Good:* Sample size planned in JMP (`Alpha = 0.05`, `Power = 0.80`, `d = 5`, `s = 7` $\to N = 64$), two-sided Welch $t$-test (`t = -3.52`, `DF = 45.14`, `p = 0.0010`, 95%-CI for diff `[-8.01; -2.18]`).
  - *Critical Flaws to Spot:* (1) **Mistake #3 (Different survey modes):** UJA (Jaén) surveyed **100% online**, while THI (Ingolstadt) surveyed **75% face-to-face + 25% online** (social desirability / selection bias confounded with university!); (2) **Mistake #4:** Claimed normality without reporting Shapiro-Wilk tests (and THI $s = 7.34$ vs. UJA $s = 3.61$ shows strong variance/skewness issues in the QQ-plot); (3) **Mistake #6 (Relevance over-claim & exaggeration):** 95%-CI `[-8.01; -2.18]` crosses $|d| = 5$ (so practical relevance is NOT guaranteed), and the conclusion exaggerates a $1.73\times$ mean ratio as *"DOPPELT"* (double); (4) **IMRaD violations:** Placed $H_0/H_1$ and sample-size planning inside *Results* instead of *Introduction/Methods*, and omitted a **Discussion** section; (5) Confused "no difference in population prevalence (30% vs. 35%)" with "no difference in cigarettes/day among smokers."
- **`Streaming.pdf` (Weekday Streaming vs. TV in ages 20–30):**
  - *Good:* Recognized paired design ($d_i = \text{St} - \text{TV}$), checked Shapiro-Wilk ($p = 0.3319$), reported JMP output and 95%-CI $[-1.29;\, -0.26]$.
  - *Critical Flaws to Spot:* (1) **One-sided test backfire:** Tested right-sided $H_1: d > 0$ ("more streaming than TV"), observed $\bar{d} = -0.7735\text{ h}$ (the *opposite* direction!), got $p = 0.9979$ (`Prob > t`), yet in the Discussion falsely claimed the reverse result ("45 min more TV") as a conclusion even though the pre-specified test was non-significant (had they chosen **two-sided** up front, `Prob > |t| = 0.0043` would have been valid!); (2) **Sample size contradiction:** Methods says $n = 39$ surveyed, JMP output has $N = 34$ (5 missing/dropped unexplained!); (3) **Guessing $s$:** Planned with $s = 1\text{ h}$ vs. actual $s = 1.47\text{ h}$; (4) **Notation & framing errors:** Wrote $\mu_d = -0.7735$ (parameter symbol!) instead of $\bar{d} = -0.7735$ (sample statistic!), overloaded symbol $d$ for both the paired difference and the relevance threshold, placed $H_0/H_1$ & planning inside *Results*, and included tautological phrasing.

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 (Putting Critique / Limitations Inside "Results"):** "Actual SD was larger than planned, so Power dropped to 50%" belongs strictly in **Diskussion**, NEVER in *Ergebnisse* `[Kap. 6.4, p. 3]`. Similarly, $H_0/H_1$ and sample-size planning belong in *Einleitung* / *Methoden*, not *Ergebnisse*.
> - **Trap 2 (Over-Claiming Relevance from a Significant Point Estimate):** If $d = 2$ and 95%-CI $= [0.55;\, 4.49]$, you may **NOT** say "a practically relevant effect is proven"—only that the effect is statistically significant while relevance remains unassured because values below $2$ are still plausible `[Kap. 6.4, pp. 9–10]`.
> - **Trap 3 (Claiming Opposite Significance After a One-Sided Test Backfires):** Exactly the `Streaming.pdf` blunder! If you choose a one-sided test and the data go the opposite way, you cannot retroactively flip the alternative or claim the opposite effect was proven by that test.
> - **Trap 4 (Using $\mu$ for Sample Results):** Writing $\mu_d = -0.7735$ (`Streaming.pdf`) confuses population parameter ($\mu$) with sample statistic ($\bar{d}$).

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do** | Critique `FallstudieRaucher.pdf` & `Streaming.pdf` against the 6 Mistakes & IMRaD rules | `FallstudieRaucher.jmp`, `Streaming.jmp` (JMP) | Spotting real-world study flaws (survey-mode bias, one-sided backfire, $N$ mismatch, parameter vs. statistic notation) and reproducing JMP outputs (`Fit Y by X`, `Distribution`, and JMP 19's **`DOE > Sample Size Explorers > Power > Power for Two Independent Sample Means`** — note `FallstudieRaucher.pdf` p. 2 shows a legacy JMP dialog) | No |
| **Must-Do** | `Kap. 6.4` slides — Quick Checks 1–3 | Self-test (pp. 3, 9–11) | IMRaD section placement, CI vs. relevance boundary $d$, equivalence test requirement for proving equality | Yes (in slides) |
| **Recommended** | Vernissage Poster Template Audit | `Kap. 6.4`, p. 12 | Structuring your own study poster along the exact 5 IMRaD boxes + pre-study checklist | Yes (model on p. 12) |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. A study defines practical relevance as $d = 2$ and finds a 95%-CI of $[0.55;\, 4.49]$. Is the effect (a) statistically significant, and (b) guaranteed practically relevant?
> (a) **Yes**, statistically significant ($0 \notin [0.55;\, 4.49]$). (b) **No**, practical relevance is **not guaranteed**, because the CI extends below $d = 2$ down to $0.55$.

> [!question]- 2. A student team wants to prove two campus cafeterias have the *same* average rating. They run a two-sided $t$-test, get $p = 0.40$, and conclude "both are equally good." What is wrong, and what test do they actually need?
> A non-significant $t$-test ($p = 0.40$) only shows no evidence against $H_0$; it **never proves equality**. They must define an equivalence margin and run an **Äquivalenztest** (equivalence test; see [Chapter 10](10_nonparametric_and_equivalence_tests.md)).

> [!question]- 3. What is the biggest methodological flaw in `FallstudieRaucher.pdf`'s data collection?
> **Gruppen verschieden erheben** (different collection modes): Jaén (UJA) was surveyed 100% online, whereas Ingolstadt (THI) was surveyed 75% face-to-face and 25% online, introducing systematic bias confounded with university.

> [!question]- 4. Where in an IMRaD report does the sentence *"Because observed $s = 3.6$ exceeded our planned $s = 2$, realized Power was only ~50%"* belong?
> In **Diskussion** (Discussion), because it critically evaluates a methodological limitation/weakness retrospectively.

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **Äquivalenzgrenze / Äquivalenztest** | Equivalence margin / Equivalence test | Required whenever the research goal is to demonstrate *equality* |
| **Diskussion** | Discussion (IMRaD part 4) | Evaluates relevance vs. $d$, weaknesses, realized power, and transferability |
| **Einleitung** | Introduction (IMRaD part 1) | Motivation, research question, and $H_0/H_a$ fixed *before* data collection |
| **Ergebnisse** | Results (IMRaD part 3) | Objective facts only: stats, plots, assumption checks, $p$-value, CI |
| **IMRaD-Gliederung** | IMRaD structure | Standard 5-part empirical report (*Introduction, Methods, Results, Discussion, Conclusion*) |
| **Material und Methoden** | Materials & Methods (IMRaD part 2) | Replicable blueprint: sample, randomization, measurement, test, $\alpha, d, n$ |
| **Relevanzgrenze ($d$)** | Relevance threshold / minimal relevant difference | Entire 95%-CI must exceed $d$ to *guarantee* practical relevance |
| **Übertragbarkeit** | Transferability / Generalizability | Scope to which results apply (e.g., classical music + students only) |
| **Vorstudie** | Pilot study | Small preliminary sample used to estimate $s$ before formal sample-size planning |
