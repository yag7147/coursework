# Master *Fachbegriffe* Glossary — `STA_DS` (Sem 1)

*Alphabetical German ↔ English reference rolled up from Section 7 of Chapters 01–10.*

| German *Fachbegriff* | English Meaning | Exam Context / Trigger | Chapter |
|:---------------------|:----------------|:-----------------------|:-------:|
| **Abhängige / Gepaarte Stichproben** | Dependent / Paired samples | Linked pairs per unit (before/after, same batch); use `Matched Pairs` | [07](07_t_tests.md) |
| **Absolute / Relative Häufigkeit** | Absolute / Relative frequency ($f_i$, $f_i/n$) | Counts and shares per category/value; sums to $n$ and $1$ | [03](03_summary_statistics.md) |
| **Alternativhypothese ($H_a / H_1$)** | Alternative hypothesis | Research claim to prove; strictly $\neq, >, <$ (never equality) | [06](06_hypothesis_testing_foundations.md) |
| **Annahmebereich** | Acceptance region | Interval of $\bar{x}$ where $H_0$ is not rejected (two-sided or one-sided) | [06](06_hypothesis_testing_foundations.md) |
| **Anpassungstest (Shapiro-Wilk)** | Goodness-of-fit test (Shapiro-Wilk) | Tests $H_0$: data come from Normal distribution; small $p$ rejects normality | [05](05_normal_distribution_clt_and_confidence_intervals.md) |
| **Anteilswert ($\pi$, $\hat{\pi}$)** | Population / Sample proportion | Binary outcome parameter ($B(1,\pi)$); tested via $z$, Binomial, $\chi^2$, or Fisher | [09](09_proportion_and_variance_tests.md) |
| **Äquivalenzgrenze / Äquivalenztest (TOST)** | Equivalence margin ($\varepsilon$) / Equivalence test (Two One-Sided $t$-Tests) | Required to *prove* practical equality ($H_a: \lvert\mu-\mu_0\rvert<\varepsilon$); equivalent iff $\max(p_1,p_2)<\alpha \iff 90\%\text{-CI}\subset[\mu_0-\varepsilon,\mu_0+\varepsilon]$ | [07](07_t_tests.md), [08](08_statistical_studies_and_imrad.md), [10](10_nonparametric_and_equivalence_tests.md) |
| **Arithmetisches Mittel** | Arithmetic mean ($\bar{x}$) | Non-robust center for quantitative data; $\sum (x_i - \bar{x}) = 0$ | [03](03_summary_statistics.md) |
| **Arithmetisches Mittel bei Schichtenbildung** | Stratified / weighted group mean | Weighted average $\sum \frac{n_j}{n}\bar{x}_j$; never take unweighted average of subgroup means | [03](03_summary_statistics.md) |
| **Ausreißergrenzen nach Tukey** | Tukey outlier fences | $[Q_1 - 1.5\cdot\text{IQR},\; Q_3 + 1.5\cdot\text{IQR}]$; basis of Outlier Boxplot | [03](03_summary_statistics.md) |
| **Balkendiagramm** | Bar chart | Gapped bars for categorical variables (distinct from continuous histograms) | [04](04_graphical_representations_and_correlation.md) |
| **Beobachtungsstudie** | Observational study | No active intervention/randomization; association only (cross-sectional, retrospective, prospective) | [02](02_foundations_scales_and_data_collection.md) |
| **Binomialtest (exakt)** | Exact Binomial test | Mandatory for 1-sample proportion when $n\pi_0 < 5$ or $n(1-\pi_0) < 5$ | [09](09_proportion_and_variance_tests.md) |
| **$\chi^2$-Test für $\sigma$** | Chi-squared test for 1 SD | $\chi^2 = (n-1)s^2/\sigma_0^2 \sim \chi^2_{n-1}$; strictly requires normality | [09](09_proportion_and_variance_tests.md) |
| **Choroplethenkarte / Landkarte** | Choropleth map | Geographic regions colored by a metric (`Graph Builder > Map Shape`); watch area distortion | [04](04_graphical_representations_and_correlation.md) |
| **Data Imputation** | Missing-value imputation | Replacing missing values with plausible substitutes during cleaning (alternative to deletion) | [02](02_foundations_scales_and_data_collection.md) |
| **Datenbereinigung** | Data cleaning / pre-processing | First step of `Analyze`: duplicates, missing values, implausible values, format & decimal errors | [02](02_foundations_scales_and_data_collection.md) |
| **Datentabelle** | Data table | Core JMP grid: rows = statistical units, columns = typed variables | [01](01_jmp_introduction.md) |
| **Deskriptive / Induktive Statistik** | Descriptive / Inductive statistics | Summarizing the sample vs. generalizing from sample to population | [02](02_foundations_scales_and_data_collection.md) |
| **Dichteellipse** | Density ellipse | Oval in JMP Multivariate scatterplots: circular $\approx$ weak $r$, elongated $\approx$ strong $r$ | [04](04_graphical_representations_and_correlation.md) |
| **Diskussion** | Discussion (IMRaD part 4) | Evaluates relevance vs. $d$, weaknesses, realized power, and transferability | [08](08_statistical_studies_and_imrad.md) |
| **Dot Plot** | Dot plot (*Punktdiagramm*) | Stacked dots for small/discrete data (`Graph Builder` `X` only + `Jitter Side: Positive`) | [04](04_graphical_representations_and_correlation.md) |
| **Dynamische Verknüpfung** | Dynamic linking | Selecting points in one JMP plot highlights the same rows across all plots/tables | [01](01_jmp_introduction.md) |
| **Einfache Zufallsstichprobe** | Simple random sample (SRS) | Every subset of size $n$ has equal selection probability | [02](02_foundations_scales_and_data_collection.md) |
| **Einleitung** | Introduction (IMRaD part 1) | Motivation, research question, and $H_0/H_a$ fixed *before* data collection | [08](08_statistical_studies_and_imrad.md) |
| **Einseitiger / Zweiseitiger Test** | One-sided / Two-sided test | Direction fixed *before* viewing data ($>, <$ vs. $\neq$) | [06](06_hypothesis_testing_foundations.md) |
| **Einstichproben-$t$-Test** | One-sample $t$-test | Compares $\mu$ to fixed $\mu_0$ with unknown $\sigma$; $\text{DF} = n - 1$ | [07](07_t_tests.md) |
| **Ergebnisse** | Results (IMRaD part 3) | Objective facts only: stats, plots, assumption checks, $p$-value, CI | [08](08_statistical_studies_and_imrad.md) |
| **$F$-Test für zwei Varianzen** | Two-sample $F$-test for variances | $f = s_1^2/s_2^2 \sim F_{n_1-1,\,n_2-1}$ ($s_1^2 \ge s_2^2$); strictly requires normality (`F Test 2-sided`) | [09](09_proportion_and_variance_tests.md) |
| **Fehler 1. Art ($\alpha$)** | Type I error | Rejecting a true $H_0$ (false alarm); controlled at $\alpha$ (usually 5%) | [06](06_hypothesis_testing_foundations.md) |
| **Fehler 2. Art ($\beta$)** | Type II error | Failing to reject a false $H_0$ (missed effect); target $\beta < 20\%$ | [06](06_hypothesis_testing_foundations.md) |
| **Fehlerbalken** | Error bars | Must always state whether $\pm\text{SD}$, $\pm\text{SE}$, or $\pm 95\%\text{-CI}$ | [05](05_normal_distribution_clt_and_confidence_intervals.md) |
| **Fishers exakter Test** | Fisher's exact test | Exact $2\times 2$ test in `Fit Y by X` when $n_i < 50$ or observed cell counts $\le 5$ | [09](09_proportion_and_variance_tests.md) |
| **Formel-Editor** | Formula Editor | Creates derived columns (`Col Mean`, `Col Median`, `Normal Distribution/Quantile`) | [01](01_jmp_introduction.md) |
| **Formmaße** | Measures of shape | Skewness (**Schiefe**) and Kurtosis (**Wölbung**) | [03](03_summary_statistics.md) |
| **Freiheitsgrade (DF)** | Degrees of freedom | $n - 1$ for sample variance/1-sample & paired $t$/$\chi^2$; $\nu$ for Welch $t$; $(n_1-1, n_2-1)$ for $F$ | [03](03_summary_statistics.md), [07](07_t_tests.md), [09](09_proportion_and_variance_tests.md) |
| **Gemeinsamer Schätzer** | Pooled estimator ($s_p^2$ or $\hat{\pi}$) | Pooled variance for equal-variance $t$-test; pooled proportion for 2-sample $z$-test | [07](07_t_tests.md), [09](09_proportion_and_variance_tests.md) |
| **Gemittelte Ränge** | Averaged ranks (mid-ranks) | Assigned to tied observations in Wilcoxon rank tests | [10](10_nonparametric_and_equivalence_tests.md) |
| **Geometrisches Mittel** | Geometric mean ($\bar{x}_g$) | $n$-th root of product; mandatory for average growth factors/returns | [03](03_summary_statistics.md) |
| **Getrimmtes Mittel** | Trimmed mean ($\bar{x}_{t,\alpha}$) | Mean after dropping $k = \lceil n\alpha\rceil$ values from both ends | [03](03_summary_statistics.md) |
| **Grundgesamtheit** | Population | Full set of statistical units of interest (can be a hypothetical model) | [02](02_foundations_scales_and_data_collection.md) |
| **Grüne Treppe / Skalensymbole** | Green stairs / Modeling-type icons | JMP column icons: blue triangle (Continuous), green stairs (Ordinal), red bars (Nominal) | [01](01_jmp_introduction.md) |
| **Histogramm / Klassenbreite** | Histogram / Bin width | Touching bars for 1 continuous variable; $\approx \sqrt{n}$ bins; shape depends on bin width | [04](04_graphical_representations_and_correlation.md) |
| **IMRaD-Gliederung** | IMRaD structure | 5-part empirical report: Introduction, Methods, Results, Discussion, Conclusion | [08](08_statistical_studies_and_imrad.md) |
| **Interquartilsabstand (IQR)** | Interquartile range | $Q_3 - Q_1$; robust spread of the middle 50% of data | [03](03_summary_statistics.md) |
| **Kohortenstudie (prospektiv)** | Prospective cohort study | Observational study following exposed vs. unexposed groups forward; confounding & dropouts | [02](02_foundations_scales_and_data_collection.md) |
| **Konfidenzintervall (KI)** | Confidence interval (CI) | Random interval estimating $\mu$; 95% of repeated intervals cover fixed $\mu$ | [05](05_normal_distribution_clt_and_confidence_intervals.md) |
| **Kontingenztabelle / Vierfeldertafel** | Contingency table / 2×2 table | Cross-tabulation of 2 categorical variables (counts, total%, row%, col%) | [04](04_graphical_representations_and_correlation.md) |
| **Korrelationskoeffizient (Pearson $r$)** | Pearson correlation coefficient | $r_{XY} = s_{XY}/(s_X s_Y) \in [-1,1]$; measures **linear** association only | [04](04_graphical_representations_and_correlation.md) |
| **Kovarianz** | Sample covariance ($s_{XY}$) | Unstandardized linear co-movement; unit-dependent | [04](04_graphical_representations_and_correlation.md) |
| **Kreisdiagramm (Tortendiagramm)** | Pie chart | Displays part-to-whole shares for few categories; hard to compare angles accurately | [04](04_graphical_representations_and_correlation.md) |
| **Kritischer Wert** | Critical value | Quantile cutoff separating acceptance and rejection regions ($\pm 1.960$ or $\pm 1.645$ at $\alpha = 5\%$) | [06](06_hypothesis_testing_foundations.md) |
| **Lagemaße** | Measures of location / center | Mode, median, arithmetic/stratified/geometric/trimmed mean | [03](03_summary_statistics.md) |
| **Levene- / Brown-Forsythe-Test** | Additional variance equality tests | Shown alongside `F Test 2-sided` in JMP `Unequal Variances` (also handle $> 2$ groups) | [09](09_proportion_and_variance_tests.md) |
| **Linksschief (rechtssteil)** | Left-skewed ($S < 0$) | Long left tail; $\bar{x} < x_{\text{med}} < x_{\text{mod}}$ | [03](03_summary_statistics.md) |
| **Mann-Whitney-U-Test** | Mann–Whitney $U$ test | Equivalent name for **Wilcoxon-Rangsummentest** (2 independent samples) | [10](10_nonparametric_and_equivalence_tests.md) |
| **Material und Methoden** | Materials & Methods (IMRaD part 2) | Replicable blueprint: sample, randomization, measurement, test, $\alpha, d, n$ | [08](08_statistical_studies_and_imrad.md) |
| **Median (Zentralwert)** | Median ($x_{\text{med}}$, $Q_2$) | Middle value ($c_{0.5}$); robust to outliers; usable on ordinal and quantitative data | [03](03_summary_statistics.md) |
| **Merkmal / Merkmalsausprägung** | Variable / Level (value) | Measured property and its possible outcomes (**Stufen**) | [02](02_foundations_scales_and_data_collection.md) |
| **Mittelwertsraute** | Mean diamond | Diamond inside JMP Outlier Boxplot showing $\bar{x}$ and 95%-CI | [04](04_graphical_representations_and_correlation.md) |
| **Mittlere absolute Abweichung (MAD)** | Mean absolute deviation | $\frac{1}{n}\sum \lvert x_i - x_{\text{med}} \rvert$ (distinct from JMP's Median Absolute Deviation!) | [03](03_summary_statistics.md) |
| **Modus (Modalwert)** | Mode ($x_{\text{mod}}$) | Most frequent category/value; only location measure for nominal data | [03](03_summary_statistics.md) |
| **Mosaik-Diagramm** | Mosaic plot | Area-proportional visual display of a 1D or 2D contingency table | [04](04_graphical_representations_and_correlation.md), [09](09_proportion_and_variance_tests.md) |
| **Nichtparametrischer Test** | Nonparametric (rank) test | Distribution-free / outlier-robust alternative to $t$-tests using ranks | [10](10_nonparametric_and_equivalence_tests.md) |
| **Nominalskala / Ordinalskala** | Nominal / Ordinal scale | Unordered categories (red bars) vs. ordered categories without equal intervals (green stairs) | [02](02_foundations_scales_and_data_collection.md) |
| **Normalverteilung** | Normal distribution $N(\mu,\sigma^2)$ | Bell curve; symmetric, inflection points $\mu \pm \sigma$, 68–95–99.7 rule | [05](05_normal_distribution_clt_and_confidence_intervals.md) |
| **Nullhypothese ($H_0$)** | Null hypothesis | Skeptic's position ("no effect"); ALWAYS includes equality ($=, \le, \ge$) | [06](06_hypothesis_testing_foundations.md) |
| **Ordnungsstatistik** | Order statistics | Sorted sample $x_{(1)} \le \dots \le x_{(n)}$ | [03](03_summary_statistics.md) |
| **Outlier-Boxplot / Quantil-Boxplot** | Outlier boxplot / Quantile boxplot | Whiskers within $1.5\cdot\text{IQR}$ fences + outlier dots vs. 7-quantile whiskers strictly to min/max | [04](04_graphical_representations_and_correlation.md) |
| **$p$-Wert** | $p$-value | Prob. under $H_0$ of result at least as extreme; reject $H_0$ if $p < \alpha$ | [06](06_hypothesis_testing_foundations.md) |
| **Parallel Plot** | Parallel coordinates plot | Multivariate plot: parallel lines $\implies$ strong $+r$, crossing lines $\implies$ **weak or negative** correlation | [04](04_graphical_representations_and_correlation.md) |
| **Parameter / Statistische Kennzahl** | Parameter / Statistic | Population truth ($\mu, \sigma, \pi$) vs. sample estimate ($\bar{x}, s, \hat{\pi}$) | [02](02_foundations_scales_and_data_collection.md) |
| **Pareto-Diagramm** | Pareto chart | Categorical bar chart sorted descending + cumulative percentage line (80/20 rule) | [04](04_graphical_representations_and_correlation.md) |
| **Pearson-$\chi^2$-Test** | Pearson's chi-squared test | Equivalent to two-sided 1- or 2-sample proportion $z$-test via $\chi^2 = z^2$ | [09](09_proportion_and_variance_tests.md) |
| **Praktische Relevanz / Relevanzgrenze ($d$)** | Practical relevance / threshold | Domain-meaningful difference $d$; entire 95%-CI must exceed $d$ to guarantee relevance | [06](06_hypothesis_testing_foundations.md), [08](08_statistical_studies_and_imrad.md) |
| **Quantil / Quartil** | Quantile ($c_p$) / Quartile ($Q_1, Q_2, Q_3$) | Computed via $q = p(n+1)$ with linear interpolation | [03](03_summary_statistics.md) |
| **Quantildiagramm (QQ-Plot)** | Normal Quantile Plot | Straight line = normal, bow = skewed, S = heavy/light tails (JMP X=Data, Y=Normal Quantile) | [05](05_normal_distribution_clt_and_confidence_intervals.md) |
| **Quantitativ-diskret / Quantitativ-stetig** | Quantitative discrete / continuous | Countable values (integers, counts) vs. values on a continuous interval (measurements) | [02](02_foundations_scales_and_data_collection.md) |
| **Querschnittstudie** | Cross-sectional study | Observational snapshot measuring all variables at a single point in time | [02](02_foundations_scales_and_data_collection.md) |
| **Quotenauswahl** | Quota sampling | Non-probability sampling filling fixed demographic quotas without a full address frame | [02](02_foundations_scales_and_data_collection.md) |
| **Randomisiertes Experiment (RCT)** | Randomized controlled experiment | Active intervention + random group assignment; enables causality | [02](02_foundations_scales_and_data_collection.md) |
| **Rangkorrelationskoeffizient (Spearman $\rho$)** | Spearman rank correlation | Pearson $r$ on ranks; captures any **monotonic** association (quantitative or ordinal) | [04](04_graphical_representations_and_correlation.md) |
| **Rechtsschief (linkssteil)** | Right-skewed ($S > 0$) | Long right tail; $\bar{x} > x_{\text{med}} > x_{\text{mod}}$ | [03](03_summary_statistics.md) |
| **Repräsentativität** | Representativeness | Sample accurately reflects population structure (requires probability sampling, not just large $n$) | [02](02_foundations_scales_and_data_collection.md) |
| **Retrospektive Studie (Case-Control)** | Retrospective (case-control) study | Observational study starting from outcomes (cases vs. controls) and looking backward | [02](02_foundations_scales_and_data_collection.md) |
| **Rote Klammer (Shortest Half)** | Red bracket (shortest half) | Bracket on JMP Outlier Boxplot marking the densest 50% of observations | [04](04_graphical_representations_and_correlation.md) |
| **Schiefe (Pearson / Fisher)** | Skewness ($S_P$ / $S_F$) | $S_P = 3(\bar{x}-x_{\text{med}})/s$; $S_F$ uses 3rd power of $z$-scores | [03](03_summary_statistics.md) |
| **Schwerpunkteigenschaft** | Center-of-gravity property | Deviations around arithmetic mean always cancel: $\sum (x_i - \bar{x}) = 0$ | [03](03_summary_statistics.md) |
| **Signifikanzniveau ($\alpha$)** | Significance level | Pre-specified max Type I error probability (typically 5% or 1%) | [06](06_hypothesis_testing_foundations.md) |
| **Spalteneigenschaften** | Column properties | `Data Type`, `Modeling Type`, `Value Labels`, `Value Order`, `Formula` | [01](01_jmp_introduction.md) |
| **Spannweite** | Range ($R$) | $x_{\max} - x_{\min}$; simple but non-robust (`Range` in JMP `Tabulate`/`Summary`) | [01](01_jmp_introduction.md), [03](03_summary_statistics.md) |
| **Stabdiagramm** | Stick plot | Thin vertical lines for discrete quantitative counts (`Graph Builder > Bar > Needle`) | [04](04_graphical_representations_and_correlation.md) |
| **Standardabweichung** | Standard deviation ($s$) | $\sqrt{s^2}$; same unit as original data | [03](03_summary_statistics.md) |
| **Standardfehler (SE)** | Standard error ($\sigma/\sqrt{n}$ or $s/\sqrt{n}$) | Standard deviation of the sample mean $\bar{X}$ (`Std Err Mean` in JMP) | [05](05_normal_distribution_clt_and_confidence_intervals.md) |
| **Standardnormalverteilung** | Standard normal distribution $N(0,1)$ | Result of $z = (x - \mu)/\sigma$; quantiles $\pm 1.645, \pm 1.96, \pm 2.576$ | [05](05_normal_distribution_clt_and_confidence_intervals.md) |
| **Statistisch signifikant** | Statistically significant | $H_0$ rejected ($p < \alpha$); does NOT automatically imply practical relevance | [06](06_hypothesis_testing_foundations.md) |
| **Statistische Einheiten** | Statistical units | Individual objects/subjects observed (rows in a JMP data table) | [02](02_foundations_scales_and_data_collection.md) |
| **Stetigkeitskorrektur** | Continuity correction ($\pm\frac{1}{2}$) | Applied in normal approximation ($n_1, n_2 \ge 10$) of Wilcoxon Rank-Sum test | [10](10_nonparametric_and_equivalence_tests.md) |
| **Stichprobe** | Sample | Observed subset of size $n$ drawn from the population | [02](02_foundations_scales_and_data_collection.md) |
| **Störvariable (Confounder)** | Confounding variable | Uncontrolled third variable distorting association in observational studies | [02](02_foundations_scales_and_data_collection.md) |
| **Stratifizierte / Cluster-Stichprobe** | Stratified / Cluster sample | SRS within every stratum vs. surveying all units inside randomly chosen clusters | [02](02_foundations_scales_and_data_collection.md) |
| **Streudiagramm (-Matrix)** | Scatterplot (matrix) | Visualizes 2 (or pairwise $p$) continuous variables; mandatory check alongside $r$ | [04](04_graphical_representations_and_correlation.md) |
| **Streuungsmaße** | Measures of spread / dispersion | Range, IQR, MAD, variance, standard deviation, CV | [03](03_summary_statistics.md) |
| **Systematischer Fehler (Bias)** | Systematic error (bias) | Structural distortion NOT reduced by larger $n$ (Self-Selection, Coverage, Non-Response, Response, Survivorship, Convenience) | [02](02_foundations_scales_and_data_collection.md) |
| **$t$-Verteilung** | Student's $t$-distribution | Heavier-tailed replacement for $N(0,1)$ when $\sigma$ is unknown and estimated by $s$ | [05](05_normal_distribution_clt_and_confidence_intervals.md) |
| **Teststärke (Power, $1-\beta$)** | Statistical power | Prob. of rejecting $H_0$ when $H_a$ is true (target $\ge 80\%$); depends on $\alpha, n, d/\sigma$ | [06](06_hypothesis_testing_foundations.md) |
| **Teststatistik** | Test statistic ($z, t, \chi^2, f$) | Standardized score measuring discrepancy between sample and $H_0$ | [06](06_hypothesis_testing_foundations.md), [07](07_t_tests.md), [09](09_proportion_and_variance_tests.md) |
| **Übertragbarkeit** | Transferability / Generalizability | Scope to which study findings apply beyond the specific sample/setting | [08](08_statistical_studies_and_imrad.md) |
| **Unabhängige Stichproben** | Independent samples | Two separate groups with no pairing; use `Fit Y by X > t Test` | [07](07_t_tests.md) |
| **Unkorreliert** | Uncorrelated ($r_{XY} = 0$) | No **linear** association; nonlinear relationships (e.g., $y = (x-5)^2$) can still exist | [04](04_graphical_representations_and_correlation.md) |
| **Variabilitätsdiagramm** | Variability chart | Multi-level grouped plot separating within-, between-, and over-time variation | [04](04_graphical_representations_and_correlation.md) |
| **Varianz** | Sample variance ($s^2$) | Mean squared deviation from $\bar{x}$ with $n-1$ denominator | [03](03_summary_statistics.md) |
| **Variationskoeffizient (CV)** | Coefficient of variation | $s/\bar{x}$; unitless relative spread (invariant to positive scaling, sensitive to shifts) | [03](03_summary_statistics.md) |
| **Vollerhebung / Totalerhebung** | Census | Measuring every statistical unit in the population | [02](02_foundations_scales_and_data_collection.md) |
| **Vorstudie** | Pilot study | Small preliminary sample used to estimate $s$ before formal sample-size planning | [08](08_statistical_studies_and_imrad.md) |
| **Welch-Satterthwaite-Freiheitsgrade ($\nu$)** | Welch–Satterthwaite DF | Usually non-integer DF used by Welch's $t$-test for unequal variances | [07](07_t_tests.md) |
| **Wendepunkte** | Inflection points | Located at $\mu \pm \sigma$ on any Normal density curve | [05](05_normal_distribution_clt_and_confidence_intervals.md) |
| **Wertbeschriftungen / Wertreihenfolge** | Value labels / Value order | Mapping codes to text / enforcing logical category order in JMP | [01](01_jmp_introduction.md) |
| **Wilcoxon-Rangsummentest** | Wilcoxon rank-sum test (Mann–Whitney $U$) | 2 independent samples ($t_1=\sum\text{ranks}_1$); NO distributional assumption; works on ordinal data | [10](10_nonparametric_and_equivalence_tests.md) |
| **Wilcoxon-Vorzeichen-Rangtest** | Wilcoxon signed-rank test | 1-sample or paired differences ($w=\frac{1}{2}\sum s_k$); requires quantitative + symmetric distribution | [10](10_nonparametric_and_equivalence_tests.md) |
| **Wölbung (Kurtosis)** | Excess kurtosis ($K$) | 4th power of $z$-scores; tail weight: $K>0$ heavy tails, $K<0$ light tails/drifting process, $K=0$ normal | [03](03_summary_statistics.md) |
| **z-Score / z-Standardisierung** | $z$-score / standardization | $z_i = (x_i - \bar{x})/s$; mean $0$, SD $1$; $\lvert z \rvert > 2$ unusual, $\lvert z \rvert > 3$ extreme outlier | [03](03_summary_statistics.md) |
| **Zeileneigenschaften** | Row states / properties | Color, marker symbol, label, hide, exclude (`Rows > ...`) | [01](01_jmp_introduction.md) |
| **Zentraler Grenzwertsatz (ZGWS)** | Central Limit Theorem (CLT) | $\bar{X} \approx N(\mu, \sigma^2/n)$ for large $n$ regardless of individual data shape | [05](05_normal_distribution_clt_and_confidence_intervals.md) |
| **Zufälliger Stichprobenfehler** | Random sampling error | Natural sample-to-sample fluctuation; shrinks as $n$ increases | [02](02_foundations_scales_and_data_collection.md) |
