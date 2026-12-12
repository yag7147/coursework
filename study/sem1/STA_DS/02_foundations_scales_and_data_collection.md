---
course: STA_DS
semester: sem1
chapter: 02
title: Statistical Foundations, Scales & Data Collection
german_title: "Woche 2: Abschnitte 1.2, 1.3 und 1.4"
exam_relevance: high
status: up_to_date
last_condensed: 2026-12-12
tags:
  - sta_ds
  - sem1
---

# 02 — Statistical Foundations, Scales & Data Collection (Woche 2: Abschnitte 1.2, 1.3 und 1.4)

> **Sources:** [blatt01.pdf](../../../originals/sem1/STA_DS/Woche%202%EF%BC%9A%20Abschnitte%201.2,%201.3%20und%201.4/blatt01.pdf) (pp. 1–4), [blatt02.pdf](../../../originals/sem1/STA_DS/Woche%202%EF%BC%9A%20Abschnitte%201.2,%201.3%20und%201.4/blatt02.pdf) (pp. 1–2), `Woche 2： Abschnitte 1.2, 1.3 und 1.4/FENSTER.docx`, [BuchNeuauflage.pdf](../../../originals/sem1/STA_DS/Allgemeine%20Informationen%20zu%20JMP/BuchNeuauflage.pdf#page=9) (Sec. 1.2–1.4, Book pp. 3–25 / PDF pp. 9–31 — lookup only); Datasets: `EurostatTable.xls`, `Studierendenumfrage_klein.xlsx`, `Studierendenumfrage_gross.xlsx`
> **Exam Relevance:** `High (Core Conceptual Foundation + JMP Cleaning)` | **Last Condensed:** `2026-12-12`

---

## 1. TL;DR Abstract & 2-Minute Crash Course

Week 2 establishes the vocabulary and methodology that govern every statistical analysis: what statistics can answer, how variables are measured, how data are collected without bias, and how raw tables must be cleaned before any calculation is trusted. Every empirical study follows the 6-phase **ADC–ADC workflow** (*Ask, Design, Collect, Analyze, Document, Conclude*), where the first three phases form an unfixable foundation (**GIGO** — *Garbage in, garbage out*). You must cleanly distinguish **population** (**Grundgesamtheit**) from **sample** (**Stichprobe**), unknown **parameters** (**Parameter**, e.g., $\mu, \sigma^2$) from sample **statistics** (**statistische Kennzahlen**, e.g., $\bar{x}$), **random sampling error** (**zufälliger Stichprobenfehler**) from **systematic error** (**systematischer Fehler / Bias**), and **observational studies** (**Beobachtungsstudien**) from **randomized experiments** (**randomisierte Experimente**). In JMP, correct **measurement scales** (**Skalen**) and rigorous **data cleaning** (**Datenbereinigung**) are mandatory prerequisites before computing any statistic.

```mermaid
flowchart LR
    A["1. Ask · 2. Design · 3. Collect (Foundation / GIGO)"] --> B["4. Analyze: Clean -> EDA -> Inference -> Models"]
    B --> C["5. Document (Graphs, Tables, Assumptions)"]
    C --> D["6. Conclude (Answer Ask + Limitations)"]
```

---

## 2. What You MUST Know (Exam Core Highlights)

> [!IMPORTANT]
> **Non-Negotiable Exam Targets:**
> - **Four Areas of Applied Statistics:** *Planen* (Design), *Beschreiben und entdecken* (Descriptive / EDA), *Schließen* (Statistical Inference), *Erklären und Vorhersagen* (Statistical Modeling) `[Buch 1.2, Book p. 4]`.
> - **Population vs. Sample & Parameter vs. Statistic:** **Grundgesamtheit** is characterized by unknown **Parameter** ($\mu, \sigma^2$); **Stichprobe** is summarized by computed **statistische Kennzahlen** ($\bar{x}$). **Deskriptive Statistik** describes the sample only; **Induktive Statistik** generalizes from sample to population.
> - **Random vs. Systematic Error:** Increasing sample size $n$ shrinks **zufälliger Stichprobenfehler** (random sampling error) but **NEVER fixes** a **systematischer Fehler (Bias)** `[Buch 1.2, Book p. 9]`.
> - **Causality Rule:** Only a **randomisiertes Experiment** (randomized controlled experiment) can prove cause-and-effect (**Kausalität**). **Beobachtungsstudien** (cross-sectional, retrospective, prospective/cohort) can only show association because of **Störvariablen (Confounding)** `[FENSTER.docx; Buch 1.4.1, Book pp. 16–19]`.
> - **Scales Depend on Meaningful Operations, Not Appearance:** Numeric codes (e.g., coded nationalities `1, 2, 3`) remain **nominal** whenever ordering and arithmetic are substantively meaningless `[Buch 1.3, Book pp. 12–13]`.
> - **Order of Data Cleaning in JMP (`CustomerData.xlsx`, Ex. 1.4.3):** Always strip text units/comments (`"3500 EUR"`, `"keine Angabe"`) and standardize decimal separators **BEFORE** switching `Data Type` from `Character` to `Numeric` in `Column Info` — otherwise JMP converts non-numeric cells to missing (`.`) `[Buch 1.4.3, Book p. 25]`.

---

## 3. Full Self-Contained Explanation

### 3.1 Areas of Statistics, ADC–ADC Workflow & the 4 Analysis Steps

1. **Four Areas of Applied Statistics** `[Buch 1.2, Book p. 4]`:
   - **Planen** (*Planning / Study Design*): Sample size, duration, sampling scheme, Design of Experiments (DoE).
   - **Beschreiben und entdecken** (*Descriptive Statistics & EDA*): Summary numbers and plots to summarize and explore the sample.
   - **Schließen** (*Statistical Inference*): Estimators, confidence intervals, and hypothesis tests inferring population parameters from a sample.
   - **Erklären und Vorhersagen** (*Statistical Modeling*): Multi-variable models (regression, ANOVA, classifiers) to explain relationships and predict outcomes.

2. **The ADC–ADC Empirical Workflow** `[Buch 1.2, Book pp. 5–7 / PDF pp. 11–13]`:
   - **Ask** (**Fragestellung**): Formulate a precise research question.
   - **Design** (**Studiendesign**): Define population, sampling plan, and study type (experiment vs. observational).
   - **Collect** (**Datengewinnung / Datenerhebung**): Gather data cleanly per the design.
   - **Analyze** (**Datenanalyse**): 4 sequential sub-steps (*Book p. 7*): (1) **Datenbereinigung** (*Data Cleaning*), (2) **Explorative Datenanalyse (EDA)**, (3) **Statistische Inferenz**, (4) **Statistische Modelle**.
   - **Document** (**Dokumentation**): Present transparent plots, numbers, methods, and assumptions.
   - **Conclude** (**Schlussfolgerung**): Answer the original *Ask* question, state remaining uncertainty and practical consequences.
   - **GIGO Rule:** *Ask, Design, Collect* form the foundation — errors made there cannot be repaired later by better analysis!

### 3.2 Core Concepts: Population, Sample, Errors & Parameters

| Concept | Definition & Symbol | Key Exam Distinction |
|:--------|:--------------------|:---------------------|
| **Grundgesamtheit** (*Population*) | All **statistische Einheiten** (*statistical units*) of interest. Can be a **hypothetisches Modell** (*hypothetical model*), e.g., all solar modules a production line has made, will make, or could make `[Buch 1.2, Book p. 8]`. | **Vollerhebung / Totalerhebung** (*census*) measures every unit in the population; rare due to cost/time/destruction. |
| **Stichprobe** (*Sample*) | Observed subset of size $n$ drawn from the population. | Must achieve **Repräsentativität** (*representativeness*) — ensured by the **selection method**, NOT by sheer size $n$! |
| **Parameter** vs. **Statistische Kennzahl** | **Parameter** characterizes the population (usually unknown: $\mu, \sigma^2$). **Statistische Kennzahl** (*statistic*) is computed from the sample ($\bar{x}$). | Same sample number $\bar{x}$ serves **Deskriptive Statistik** when describing the sample, and **Induktive Statistik** when estimating $\mu$. |
| **Zufälliger Stichprobenfehler** (*Random sampling error*) | Natural variation solely because only a subset of the population was observed. | Unavoidable, quantifiable via inference, **shrinks as $n$ increases**. |
| **Systematischer Fehler (Bias)** (*Systematic error*) | Distortion independent of random sampling (faulty measurement, biased recruitment, non-response). Can occur even in a census! | **NOT reduced by increasing $n$**; preventable only via sound design and measurement. |

### 3.3 Variables & Measurement Scales (**Merkmale und Skalen**)

A **Variable** (**Merkmal**) is a measurable property of a statistical unit; its possible values are **Merkmalsausprägungen** (**Stufen** / levels). Prof. Meintrup classifies every variable into **strictly four scales** based on **which operations are substantively meaningful**, NOT whether values look like text or numbers `[Buch 1.3, Book pp. 11–15]`:

| Category | Scale (**Skala**) | JMP Symbol | Meaningful Operations | Textbook Examples (`Buch 1.3`) |
|:---------|:------------------|:-----------|:----------------------|:-------------------------------|
| **Qualitativ / Kategorial** | **Nominalskala** (*Nominal*) | Red bars | Equality ($=$, $\neq$), frequencies, mode | Gender (*Geschlecht*), nationality (*Nationalität*), car brand (*Automarke*), coded nationalities (`1, 2, 3`), patient ID |
| **Qualitativ / Kategorial** | **Ordinalskala** (*Ordinal*) | **Grüne Treppe** (Green ascending bars) | Order ($<$, $>$), median, quantiles | School grades (*Schulnoten*), 5-point Likert scale, disease severity (`leicht/mittelschwer/schwer`), highest degree (*Abschluss*). *Differences are NOT necessarily equal!* |
| **Quantitativ / Metrisch** | **Quantitativ-diskret** (*Discrete*) | Blue triangle *(JMP groups with Continuous)* | Arithmetic ($+, -, \times, /$) on countable values ($\mathbb{N}_0$) | Number of passengers, number of intersection accidents, age in whole years |
| **Quantitativ / Metrisch** | **Quantitativ-stetig** (*Continuous*) | Blue triangle | Arithmetic on arbitrary real values ($\mathbb{R}$) | Height (*Körpergröße*), weight (*Gewicht*), temperature, voltage, volume, price, inflation rate |

### 3.4 Study Designs: Observational Studies vs. Randomized Experiments (**Studiendesign**)

| Study Type | Active Intervention / Randomization? | Subtypes & Textbook Examples (`Buch 1.4.1`, pp. 16–19; `FENSTER.docx`) | Causality (**Kausalität**)? |
|:-----------|:-------------------------------------|:-----------------------------------------------------------------------|:----------------------------|
| **Beobachtungsstudie** (*Observational study*) | **No** — pure observation of existing states/behaviors | • **Querschnittstudie** (*Cross-sectional*): single snapshot at a fixed date (e.g., opinion poll)<br>• **Retrospektive Studie** (*Case-Control*): look backward at history (e.g., 100 diabetics vs. 100 controls asked about past daily sugar intake)<br>• **Prospektive Studie / Kohortenstudie** (*Cohort study*): select cohort at start, observe forward into the future (e.g., self-chosen daily aspirin users vs. non-users over 5 years) `[FENSTER.docx]` | **No** — association only! Threatened by **Störvariablen (Confounding)** (e.g., sicker people taking aspirin; shoe size vs. salary confounded by sex). Prospective cohorts also face high cost, long duration, and **Dropouts**, though they outperform retrospective studies. |
| **Randomisiertes Experiment** (*Randomized Controlled Trial, RCT*) | **Yes** — active intervention + **Randomisierung** (*random assignment* to Treatment vs. Control) | Randomly assigning 1,000 subjects to vegetarian vs. omnivorous diet (`Buch` p. 16) or Aspirin vs. Control (`FENSTER.docx` *GANG VORNE*) | **Yes** — randomization balances both known and unknown confounders across groups on average, enabling causal conclusions. Sometimes impossible for ethical/practical reasons (e.g., forcing people to smoke). |

### 3.5 Sampling Methods & Sources of Bias (**Stichprobenziehung und Verzerrungen**)

1. **Sampling Schemes** `[Buch 1.4.2, Book pp. 19–21]`:
   - **Einfache Zufallsstichprobe** (*Simple Random Sample, SRS*): Every **subset of size $n$** has the exact same selection probability (stronger than merely giving every individual equal probability!). JMP: `Tables > Subset` → `Randomly select` → `Sample size`.
   - **Stratifizierte (geschichtete) Zufallsstichprobe** (*Stratified Random Sample*): Partition population into non-overlapping **Strata** (*Schichten*, e.g., gender or handedness), draw SRS from each stratum. Can be **proportional** (e.g., 10 left-handers + 90 right-handers) OR **disproportional / oversampled** (e.g., 50 left-handers + 50 right-handers) to ensure rare subgroups are well captured! JMP: `Tables > Subset` → `Randomly select` + `Stratify`.
   - **Zufallsstichprobe in Clustern** (*Cluster Sample*): Partition into natural clusters (e.g., 10 school classes of 30, or hospitals), randomly select entire clusters, and survey **all** units inside chosen clusters. Practical/cheap, but NOT an SRS (cross-cluster combinations have probability $0$).
   - **Quotenauswahl** (*Quota Sampling*, non-random): Assemble sample to match known population proportions on quota variables (e.g., 52% female / 48% male × age brackets). Faster/cheaper without needing an address register, but not a true probability sample.

> [!CAUTION] Textbook Erratum (`BuchNeuauflage.pdf`, Book p. 21 / PDF p. 27, Beispiel 1.4.2)
> In *Beispiel 1.4.2 (Quotenauswahl)*, the textbook writes *"Innerhalb der Zellen ... werden jeweils einfache Zufallsstichproben gezogen."* Technically, drawing simple random samples inside every stratum cell requires a complete sampling frame and defines **proportional stratified random sampling**, contradicting non-probability quota sampling and the book's own statement four lines later (*"benötigt man kein vollständiges Adressregister"*). On exams, remember Prof. Meintrup's core distinction: **Quotenauswahl** is *nicht rein zufällig* (non-probability) and matches fixed population proportions without an address registry.

2. **Six Classic Bias Mechanisms** (**Verzerrungen**) `[Buch 1.4.2, Book pp. 21–22]`:
   - **Self Selection Bias**: Participants choose themselves (e.g., online news-portal poll attracts strongly opinionated readers).
   - **Coverage Bias**: Sampling frame omits part of the target population (classic: 1936 Literary Digest poll via phone/car registries).
   - **Non-Response Bias**: Systematic refusal even inside a true SRS (e.g., top earners or drug users refusing participation).
   - **Response Bias / Soziale Erwünschtheit**: Respondents give socially expected answers on sensitive topics (alcohol, voting, environment).
   - **Survivorship Bias**: Analyzing only units that "survived" a process (e.g., studying success factors only among surviving DAX firms while ignoring failed companies).
   - **Convenience Sampling**: Surveying whoever is easiest to reach (e.g., students on campus).

### 3.6 Data Cleaning & the 5 Error Types in JMP (**Datenbereinigung**)

Prof. Meintrup defines **5 canonical data-quality error types** `[Buch 1.4.3, Book pp. 22–25]`:

| # | Error Type (**Fehlerart**) | Textbook Example (`CustomerData.xlsx`) | JMP Fix / Click-Path |
|:-:|:---------------------------|:---------------------------------------|:---------------------|
| 1 | **Duplikate** (*Duplicates*) | Identical row entered twice (ID 5 in rows 5 & 11) | `Rows > Row Selection > Select Duplicate Rows` → right-click row number → `Delete Rows` |
| 2 | **Fehlende Werte** (*Missing Values*) | `"keine Angabe"`, `"Weiß nicht"`, blank cells | Clear text placeholders (numeric missing = `.`, character = blank). Dropping rows causes **Informationsverlust** & bias if missingness is systematic; statistical replacement is **Data Imputation**. |
| 3 | **Unsinnige / unplausible Angaben** (*Implausible values*) | Age = `320`, negative weight | Correct if verifiable, otherwise delete cell to missing (never invent values!) |
| 4 | **Formatfehler** (*Format errors*) | Units/comments inside numeric cells (`"3500 EUR"`, `"75 kg"`) | Strip units/comments (or `Cols > Recode` for messy category spellings) **first**, then set `Column Info > Data Type: Numeric, Modeling Type: Continuous` |
| 5 | **Dezimaltrennzeichen & Datumsformat** (*Decimal/date format*) | Comma `"3100,50 EUR"` vs. dot `"3100.50"`, date order | Standardize decimal separator & date format before numeric conversion |

---

## 4. Common Exam Traps & Misconceptions

> [!WARNING]
> - **Trap 1 ("Larger $n$ Fixes Bias"):** Increasing sample size $n$ shrinks **random sampling error**, but **never** removes **systematic error (Bias)**. Polling 100,000 readers on a single news website still suffers from Self-Selection / Coverage Bias.
> - **Trap 2 ("Equal Individual Chance = Simple Random Sample"):** Picking 1 random school class out of 10 gives every student a $1/10$ chance, yet it is a **Cluster Sample**, NOT an **SRS**, because cross-class student combinations have selection probability $0$ `[Buch 1.4.2, Ex. 1.4.1]`.
> - **Trap 3 ("Prospective Cohort Study = Causality"):** Even though a prospective cohort study follows subjects forward over time and avoids retrospective recall weaknesses, subjects are **not randomly assigned** — confounding remains and causality requires an RCT `[FENSTER.docx]`.
> - **Trap 4 (Converting `Data Type` Before Cleaning in JMP):** Switching a dirty column (`"3500 EUR"`, `"keine Angabe"` in `CustomerData.xlsx`) to `Numeric` *before* stripping text units wipes every non-numeric cell to missing (`.`), silently destroying valid measurements `[Buch 1.4.3, Ex. 1.4.3]`.

---

## 5. Prioritized Exercise Roadmap ("What Exercises to Do")

*Do not solve exercises here—map each task to the concept it trains so practice time stays high-ROI.*

| Priority | Source & Task | Dataset / Tool | What It Trains | Solution Available? |
|:---------|:--------------|:---------------|:---------------|:--------------------|
| **Must-Do** | `blatt01.pdf` — A7, A8, A9 | Pen & paper | Random vs. systematic error + effect of $n$; tricky numeric scale classification (`Hausnummer`, `Rang`, `Kundennummer`, `Baujahr`); full Transfer case study (population/sample/scales/bias) | No |
| **Must-Do** | `blatt02.pdf` — A1, A3 | `Studierendenumfrage_klein.xlsx`, `Studierendenumfrage_gross.xlsx` (JMP) | Full 5-error-type data cleaning workflow (`Select Duplicate Rows`, `Cols > Recode`, `Column Info`, `Value Order` — see [Ch. 01 §3.2](01_jmp_introduction.md), cleaning before `Numeric` conversion) | No |
| **Must-Do** | `blatt02.pdf` — A2 | `Big Class.jmp` (JMP built-in) | Comparing SRS, Stratified (`Stratify`), and identifying a third sampling scheme (`Select Where` + `Subset`) & experiencing random sampling error vs. systematic distortion | No |
| **Recommended** | `blatt01.pdf` — A1–A6 | Pen & paper | Rapid drills on the 4 areas of statistics, ADC–ADC workflow, hypothetical population, descriptive vs. inductive, parameter vs. statistic | No |
| **Optional (Skip if Tight)** | `EurostatTable.xls` | JMP | Extra Excel import practice with multi-row headers | No |

---

## 6. Rapid Self-Check (Active Recall)

> [!question]- 1. A business study investigates success factors by surveying only currently surviving DAX corporations, ignoring failed firms. What type of error and specific bias is this, and does surveying more surviving firms fix it?
> It is a **systematischer Fehler (Bias)** — specifically **Survivorship Bias**. Increasing sample size $n$ among survivors does **not** fix it because failed companies remain excluded from the sampling frame.

> [!question]- 2. Why is a prospective cohort study (e.g., observing self-chosen daily aspirin users vs. non-users over 5 years) still unable to prove causality?
> Because participants are not randomly assigned (**keine Randomisierung**); unobserved **Störvariablen (Confounder)** such as pre-existing health risks can still distort the comparison. Only a **randomisiertes Experiment (RCT)** proves causality.

> [!question]- 3. In `CustomerData.xlsx` (`Buch` Ex. 1.4.3), why must you strip `"EUR"` and `"keine Angabe"` from the `Einkommen` column *before* changing its JMP `Data Type` to `Numeric`?
> JMP cannot parse cells containing text characters into numbers; converting `Character` → `Numeric` before cleaning overwrites every cell containing text (e.g., `"3500 EUR"`) with a missing value (`.`).

> [!question]- 4. What is the difference between a **Parameter** and a **statistische Kennzahl**?
> A **Parameter** ($\mu, \sigma^2$) describes the unknown **Grundgesamtheit** (population); a **statistische Kennzahl** ($\bar{x}$) is computed from the **Stichprobe** (sample) to describe it or estimate the parameter.

---

## 7. Chapter *Fachbegriffe* Mini-Glossary

| German *Fachbegriff* | English Meaning | 1-Line Exam Trigger / Context |
|:---------------------|:----------------|:------------------------------|
| **Beobachtungsstudie** | Observational study | No active intervention/randomization; association only (cross-sectional, retrospective, prospective) |
| **Data Imputation** | Data imputation | Statistical methods to replace missing values instead of dropping incomplete rows |
| **Datenbereinigung** | Data cleaning / pre-processing | First step of `Analyze`: duplicates, missing values, implausible values, format & decimal errors |
| **Deskriptive / Induktive Statistik** | Descriptive / Inductive (Inferential) statistics | Describing the sample vs. drawing conclusions about the population |
| **Einfache Zufallsstichprobe** | Simple random sample (SRS) | Every subset of size $n$ has equal selection probability |
| **Grundgesamtheit** | Population | Full set of **statistische Einheiten** of interest (can be a hypothetical model in production) |
| **Kohortenstudie (prospektiv)** | Prospective cohort study | Observational study following exposed vs. unexposed groups forward in time; confounding & dropouts |
| **Merkmal / Merkmalsausprägung** | Variable / Level (value) | Measured property and its possible outcomes (**Stufen**) |
| **Nominalskala / Ordinalskala** | Nominal / Ordinal scale | Unordered categories (red bars) vs. ordered categories without equal intervals (**grüne Treppe**) |
| **Parameter / Statistische Kennzahl** | Parameter / Statistic | Population truth ($\mu, \sigma^2$) vs. sample estimate ($\bar{x}$) |
| **Quantitativ-diskret / Quantitativ-stetig** | Quantitative discrete / continuous | Countable integer counts vs. arbitrary real measurements (blue triangle in JMP) |
| **Querschnittstudie** | Cross-sectional study | Observational snapshot at one fixed point in time |
| **Quotenauswahl** | Quota sampling | Non-random sampling matching fixed population proportions on key demographic variables |
| **Randomisiertes Experiment** | Randomized experiment (RCT) | Active intervention + random group assignment; balances confounders and enables causality |
| **Repräsentativität** | Representativeness | Unbiased reflection of the population — achieved by selection method, not sample size |
| **Retrospektive Studie (Case-Control)** | Retrospective / case-control study | Observational study looking backward into history to compare Cases vs. Controls |
| **Statistische Einheiten** | Statistical units / subjects | Individual objects, people, hospitals, or parts in the population |
| **Stichprobe** | Sample | Observed subset of size $n$ drawn from the population |
| **Störvariable (Confounder)** | Confounding variable | Uncontrolled third variable distorting the observed relationship in observational studies |
| **Stratifizierte / Cluster-Stichprobe** | Stratified / Cluster sample | SRS within every stratum (proportional or oversampled) vs. surveying all units in chosen clusters |
| **Systematischer Fehler (Bias)** | Systematic error (bias) | Structural distortion not reduced by larger $n$ (Self-Selection, Coverage, Non-Response, Response, Survivorship, Convenience) |
| **Vollerhebung / Totalerhebung** | Census | Measuring every unit in the population |
| **Zufälliger Stichprobenfehler** | Random sampling error | Natural sample-to-sample fluctuation; shrinks as $n$ increases |
