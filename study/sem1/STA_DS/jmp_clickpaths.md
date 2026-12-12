# JMP Exam Click-Paths & Test-Selection Capstone (`STA_DS` / `STAPRA_DS`)

> **Purpose:** High-speed, exam-ready operational handbook for the **`STAPRA_DS` JMP Practical Exam (Gruppe 3: Fri 18.12.2026, 13:15, Room `K013`, 70%, strict fail-all; upload saved `<Nachname>.jmp` data table)** and JMP-supported tasks in `STA_DS`. Covers the 8-test parametric decision tree, exact menu click-paths, Formula Editor functions, and output-reading checks.
> **Last Condensed:** `2026-12-12`

---

## 1. Master 8-Test Parametric Decision Flowchart (Weeks 6–9)

```mermaid
flowchart TD
    A["What parameter & how many samples?"] --> B["Mean (mu)"]
    A --> C["Proportion (pi) — Binary/Categorical"]
    A --> D["Spread (sigma / sigma^2) — STRICT Normality!"]

    B --> B1["1 Sample vs mu_0"]
    B1 --> B1a["1. sigma KNOWN -> z-Test: Distribution > Test Mean + Enter True SD"]
    B1 --> B1b["2. sigma UNKNOWN -> 1-Sample t-Test: Distribution > Test Mean (leave SD blank)"]

    B --> B2["2 Samples"]
    B2 --> B2a["3. Paired / Dependent (same unit) -> Analyze > Specialized Modeling > Matched Pairs"]
    B2 --> B2b["4. Independent (2 groups, Stack first if wide!) -> Analyze > Fit Y by X > t Test (Welch)"]

    C --> C1["5. 1 Sample vs pi_0 -> Distribution > Test Probabilities (Exact Binomial if n*pi_0 < 5)"]
    C --> C2["6. 2 Independent Samples -> Fit Y by X (Cat X, Cat Y) -> Tests (Pearson Chi^2 / Fisher) & Two Sample Test for Proportions"]

    D --> D1["7. 1 Sample vs sigma_0 -> Distribution > Test Std Dev (Chi^2 Test)"]
    D --> D2["8. 2 Independent Samples -> Fit Y by X > Unequal Variances (F Test 2-sided)"]
```

---

## 2. Exact JMP Click-Paths by Task Category

### A. Import, Data Cleaning, Shortcuts & Table Reshaping (Weeks 1–3, 7)

| Task | Exact JMP Click-Path | Critical Pitfall Check |
|:-----|:---------------------|:-----------------------|
| **Open Excel / JMP file** | `File > Open` → inspect headers in Excel Import Wizard → `Import` | Verify decimal separator (`.` vs `,`) & column headers |
| **Global JMP Preferences** | `Ctrl+K` (`Cmd+,` on macOS) or `File > Preferences` | Set default plots, stats, or language globally (`IntroJMP_THI_Oct26.jrn`) |
| **Power-user Red Triangle shortcuts** | **`Alt + Click ▼`** (configure multiple report options in one dialog)<br>**`Ctrl / Cmd + Click ▼`** (broadcast action to ALL `By` groups / distributions at once) | Huge time-saver for grouped normality checks & multi-column reports (`IntroJMP_THI_Oct26.jrn`) |
| **Select matching values / Batch column edits** | Right-click cell → **`Select Matching Cells`**<br>Select multiple columns → **`Cols > Standardize Attributes`** | Change `Data Type`, `Modeling Type`, or properties on many columns in one step (`IntroJMP_THI_Oct26.jrn`) |
| **Interactive Data Filter** | `Rows > Data Filter` (table-wide) or Report `▼ > Local Data Filter` (report-only) | Filter subgroups interactively without deleting rows (`IntroJMP_THI_Oct26.jrn`) |
| **Delete exact duplicates** | `Rows > Row Selection > Select Duplicate Rows` → right-click row number → `Delete Rows` | Always check duplicates **first** |
| **Clean messy text categories** | `Cols > Recode` → merge typos/variants → `Recode` (in-place or new col) | Great for inconsistent capitalization/spaces (`blatt02, A3b`) |
| **Fix dirty numeric column** | **Step 1:** Remove units (`"EUR"`, `"kg"`) & `"keine Angabe"` → **Step 2:** Right-click header → `Column Info` → `Data Type: Numeric`, `Modeling Type: Continuous` | **NEVER** change `Data Type` to `Numeric` *before* stripping text—JMP wipes non-numeric cells to missing! |
| **Set Ordinal order or Value Labels** | Right-click header → `Column Info` → `Column Properties` → `Value Order` (text) or `Value Labels` (numeric codes `1,2,3`) | Stops alphabetical sorting (`alt, jung, mittelalt`) |
| **Exclude outlier temporarily** | Select row(s) → `Rows > Exclude/Unexclude` (red stop-sign icon) | Re-run report to compare before/after exclusion (`blatt04, A3c`) |
| **Label outlier with Name** | Right-click `Name` column header → `Label/Unlabel` (yellow tag) → select outlier row → `Rows > Label/Unlabel` | Without column label role, JMP only prints the row number |
| **Color & Mark rows (2-pass!)** | `Rows > Color or Mark by Column...` (1 column per call):<br>Pass 1: pick color column, set `Markers = None`<br>Pass 2: pick marker column, set `Colors = None` | Skipping `None` in Pass 2 overwrites Pass 1! (`StaPra_Blatt01, A1e`) |
| **Stack wide → long (`Group \| Value`)** | `Tables > Stack` → select group columns → `Stack Columns` → name `Data` & `Label` columns → `OK` | **Mandatory** before `Fit Y by X` when 2 groups sit in 2 separate columns (`Gingko.jmp`, `Job_satisfaction.jmp`) |
| **Draw Random / Stratified Sample** | `Tables > Subset` → `Randomly select` → `Sample size` (optional: check `Stratify` + select stratum column) | Subsetting by condition: `Rows > Row Selection > Select Where`, then `Tables > Subset` |
| **Group Summary Table** | `Tables > Summary` (or `Analyze > Tabulate`) → `Group` variable + `Statistics` (`N`, `Mean`, `Range`) | Use `Tabulate` for clean multi-factor display tables (`StaPra_Blatt01, A1h`) |
| **Save work to `.jmp` table** | Report red triangle (`▼`) → `Save Script > To Data Table` → `File > Save` (name `<Nachname>.jmp` on exam!) | Always save scripts before closing report windows |

---

### B. Formula Editor Essentials (Weeks 1, 3, 5, 6, 7)

Open via `Cols > New Columns` → `Column Properties > Formula` (or right-click header → `Formula`):

| Calculation | Exact JMP Formula Syntax | Exam Use |
|:------------|:-------------------------|:---------|
| **Unit conversion** | `:Dry Pavement * 0.3048` or `:Miete * 12 / 52` | `blatt07` A3a (feet → m), `blatt04` A7 (monthly → weekly) |
| **Column aggregate (all rows!)** | `Col Mean(:X)`, `Col Median(:X)`, `Col Std Dev(:X)` | **Never** use `Median(:X)` for a whole column (`StaPra_Blatt01, A1d`) |
| **$z$-Scores column** | `(:Miete - Col Mean(:Miete)) / Col Std Dev(:Miete)` | `blatt04` A3b outlier check ($\lvert z \rvert > 2$ unusual, $\lvert z \rvert > 3$ extreme) |
| **Normal probability $P(X \le x)$** | `Normal Distribution(x, mu, sigma)` *(omit `mu, sigma` for $N(0,1)$)* | For $P(X > x)$, use `1 - Normal Distribution(x, mu, sigma)` (`blatt05, A1a`) |
| **Normal quantile $c_p$** | `Normal Quantile(p, mu, sigma)` *(e.g. `Normal Quantile(0.975)` $= 1.96$)* | Cutoffs & critical $z$-values when no raw data exist (`blatt05` A1b, `blatt06` A3c) |

---

### C. Descriptive Statistics, Graphs & Normality Checks (Weeks 3–5, 8–9)

| Task | Exact JMP Click-Path | Notes |
|:-----|:---------------------|:------|
| **Custom Summary Stats** | `Analyze > Distribution` → `Y, Columns` → `OK` → `▼ Summary Statistics > Customize Summary Statistics` | Tick `Median`, `Trimmed Mean` (set % at bottom), `Geometric Mean`, `CV`, `Skewness`, `Kurtosis`, `Interquartile Range` |
| **Quantile vs. Outlier Boxplot** | `Analyze > Distribution` → `▼ <Var> > Quantile Box Plot` | Outlier Boxplot is ON by default (Tukey $1.5\cdot\text{IQR}$ fences + mean diamond + red shortest-half bracket) |
| **4-Step Normality Check (Single or Grouped)** | `Analyze > Distribution` → `Y, Columns` *(optional: group column into **`By`**!)* → `OK` → *(hold **`Ctrl` / `Cmd`** while clicking `▼` to apply to ALL `By` groups at once!)*:<br>1. `▼ > Normal Quantile Plot`<br>2. `▼ > Continuous Fit > Normal`<br>3. `▼ Fitted Normal > Goodness of Fit` (Shapiro-Wilk) | **Check:** Histogram bell-shaped, $\lvert S_F \rvert, \lvert K \rvert \le 1$ *(for $n \le 50$)*, QQ-plot points near line (no bow/S), Shapiro-Wilk `Prob<W` $> 0.05$ |
| **Scatterplot & Regression Line (`Fit Line`)** | `Analyze > Fit Y by X` → continuous `X, Factor`, continuous `Y, Response` → `OK` → `▼ > Fit Line` | Adds least-squares line, $R^2$, and parameter estimates (`IntroJMP_THI_Oct26.jrn`, Ch. 04) |
| **Pearson $r$, Covariance & Spearman $\rho$** | `Analyze > Multivariate Methods > Multivariate` → `Y, Columns` → `OK` → `▼ > Covariance Matrix` & `▼ > Nonparametric Correlations > Spearman's ρ` | Always inspect the Scatterplot Matrix + density ellipses alongside $r$ |
| **Charts in `Graph Builder`** | `Graph > Graph Builder` → drag `X`, `Y`, `Overlay`, `Color`, `Map Shape` → pick top icon → `Done`:<br>• **Stabdiagramm:** `X` → `Bar` icon → `Bar Style: Needle`<br>• **Dot Plot:** `X` only → `Points` → `Jitter: Positive Grid`, `Jitter Side: Positive`<br>• **Parallel Plot:** all vars → `X` → `Parallel` icon → **`Shift-Click ▼ Graph Builder > Parallel Axis Merging > Never`** | Also supports Bar, Boxplot, Histogram (`Show Percents` / `Set Bin Width`), Mosaic, Heatmap, Map Shape (`Choroplethenkarte`) |
| **Variability / Pareto Charts** | `Analyze > Quality and Process > Variability/Attribute Gauge Chart` (`Y, Response`, `X, Grouping` → `▼ > Show Box Plots` / `Show Group Means`)<br>`Analyze > Quality and Process > Pareto Plot` (`Y, Cause`) | Separates within-, between-, and over-time variation |

---

### D. All 8 Parametric Hypothesis Tests & Sample Size Planning (Weeks 6–9)

| # | Test | Exact JMP Click-Path | Key Dialog Entry & Assumption Gate |
|:-:|:-----|:---------------------|:-----------------------------------|
| 1 | **1-Sample $z$-Test** ($\sigma$ known) | `Analyze > Distribution` → `Y, Columns` → `▼ > Test Mean` | Enter `Hypothesized Mean` $= \mu_0$ **AND** `Enter True Standard Deviation` $= \sigma$ |
| 2 | **1-Sample $t$-Test** ($\sigma$ unknown) | `Analyze > Distribution` → `Y, Columns` → `▼ > Test Mean` | Enter `Hypothesized Mean` $= \mu_0$; leave `True Standard Deviation` **BLANK**! (Normal or $n \ge 30$) |
| 3 | **Paired 2-Sample $t$-Test** | `Analyze > Specialized Modeling > Matched Pairs` → put BOTH columns in `Y, Paired Response` → `OK` | Wide format! Normality check applies to **differences $d_i$** (or $n \ge 30$). Alternative: create `d` column + `Distribution > Test Mean` with `0` |
| 4 | **Independent 2-Sample $t$-Test** (Welch / Pooled) | *(First `Tables > Stack` if wide!)* `Analyze > Fit Y by X` → `X, Factor` (group), `Y, Response` (metric) → `OK` → `▼ > t Test` *(Welch default)* and `▼ > Means and Std Deviations` | Only use `▼ > Means/Anova/Pooled t` if equal variances are specifically assumed/confirmed |
| 5 | **1-Sample Proportion** (Exact Binomial / Approx) | `Analyze > Distribution` → categorical `Y, Columns` *(optional: `Freq`)* → `OK` → `▼ > Test Probabilities` | Enter $\pi_0$ for target level; select **exact one-sided binomial** (`greater than` / `less than`) or two-sided; **exact mandatory** if $n\pi_0 < 5$ or $n(1-\pi_0) < 5$ |
| 6 | **2-Sample Proportions** (Pearson $\chi^2$ / Fisher / Adjusted Wald) | `Analyze > Fit Y by X` → categorical `X, Factor`, categorical `Y, Response` *(optional `Freq`)* → `OK` → auto-shows Mosaic + Contingency + `Tests`; also `▼ > Two Sample Test for Proportions` | `Pearson` $\chi^2 = z^2$ (2-sided); use **`Fisher's Exact Test`** when observed cell counts $\le 5$ ($n_i\hat{\pi}_i \le 5$ or $n_i(1-\hat{\pi}_i) \le 5$) or $n_i < 50$ |
| 7 | **1-Sample SD ($\chi^2$-Test)** | `Analyze > Distribution` → continuous `Y, Columns` *(optional `By`)* → `▼ > Test Std Dev` | Enter $\sigma_0$. **STRICT normality required** (ZGWS does NOT help!) |
| 8 | **2-Sample Variances ($F$-Test)** | `Analyze > Fit Y by X` → `X, Factor` (group), `Y, Response` (metric) → `▼ > Unequal Variances` | Read **`F Test 2-sided`** (JMP also displays O'Brien, Brown-Forsythe, Levene, Bartlett). **STRICT normality required for $F$-test!** |
| — | **Sample Size & Power Planning** | `DOE > Sample Size Explorers > Power > Power for One Sample Mean` / `Power for Two Independent Sample Means` | Enter `Alpha`, `Std Dev` (from pilot!), and 2 of {`Difference to Detect`, `Sample Size`, `Power`} |

---

### E. Week 10 Tests — Nonparametric & Equivalence (`STA_DS` Theory Only — **EXCLUDED from Dec 18 JMP Practical Exam**)

| Test | Exact JMP Click-Path | Key Dialog Entry & Assumption Gate |
|:-----|:---------------------|:-----------------------------------|
| **Wilcoxon Signed-Rank (1-Sample / Paired)** | `Analyze > Distribution` → `Y, Columns` *(for paired: first create `Difference = A - B`)* → `▼ > Test Mean` → check **`Wilcoxon Signed Rank`** | Quantitative + **symmetric** distribution (or symmetric differences) |
| **Wilcoxon Rank-Sum / Mann-Whitney-U (2 Independent)** | `Analyze > Fit Y by X` → `X, Factor` (group), `Y, Response` → `▼ > Nonparametric > Wilcoxon Test` | No distributional assumption; valid for **ordinal** data |
| **Equivalence Test — TOST (1-Sample / Paired)** | `Analyze > Distribution` → `Y, Columns` *(or `Difference`)* → `▼ > Test Equivalence` | Set `Target` ($\mu_0$ or `0`) and `Difference considered practically zero` ($\varepsilon$); equivalent iff 90%-CI inside $[\mu_0-\varepsilon, \mu_0+\varepsilon]$ |
| **Equivalence Test — TOST (2 Independent)** | `Analyze > Fit Y by X` → `X, Factor`, `Y, Response` → `▼ > Equivalence Test` | Enter practical difference threshold $\varepsilon$; check `Max over both` $< \alpha$ |

---

## 3. JMP Output-Reading Checklist (Verify Before Writing Any Exam Answer!)

1. **Check `N` first:** Does `N` match the expected sample size, or did missing values (e.g., students living with parents having no rent in `Studienalltag.xlsx`) reduce `N`?
2. **Check the subtraction order (2-sample & paired):** Read the header line (e.g., `UJA - THI`, `Wet - Dry`, `nachher - vorher`) **before** picking `Prob > t` vs. `Prob < t`!
3. **Pick the exact $p$-value line matching your pre-specified $H_a$:**
   - Two-sided ($H_a: \neq$) $\longrightarrow$ **`Prob > |t|`** (or `Min PValue` / `F Test 2-sided` / `Pearson Prob>ChiSq`)
   - Right-sided ($H_a: >$) $\longrightarrow$ **`Prob > t`** (or `Prob > ChiSq` for `Test Std Dev`, `Right` for Fisher)
   - Left-sided ($H_a: <$) $\longrightarrow$ **`Prob < t`** (or `Prob < ChiSq` for `Test Std Dev`, `Left` for Fisher)
4. **Check `DF` (Degrees of Freedom):**
   - Non-integer `DF` (e.g., `45.1383`) confirms **Welch's $t$-test** (unequal variances); integer `n_1 + n_2 - 2` means Pooled $t$-test; `n - 1` means 1-sample or paired $t$-test.
5. **Read the 95% Confidence Interval (`Lower/Upper 95% Mean` or `Lower/Upper CL Dif`):**
   - Remember: in `Distribution > Summary Statistics`, the 95%-CI ALWAYS uses sample $s$ and $t_{n-1}$ (even if you ran a $z$-test with known $\sigma$ in `Test Mean`!).
   - Compare the effect's 95%-CI against both **$0$** (statistical significance) and **$d$** (practical relevance: relevance is guaranteed only if the **entire** CI exceeds $d$!).
6. **Translate into 1 plain-language sentence:** Prof. Meintrup explicitly requires concluding every test in a jargon-free sentence answering the practical question (`blatt07`, `blatt08`, `Kap. 6.4`).
