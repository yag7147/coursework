# B.Eng. Data Science in Technik und Wirtschaft — Full Curriculum Reference (SPO #1–#35)

*Governing SPO: **Neue SPO (WS 2025/26, Änderungssatzung 17.02.2025)** | Source: `originals/general/2025_02_17_SPO_BA_DSTW_Anlage.pdf` & `MHB_B_DS_WS26_27_Neue_SPO.pdf` (Stand: 31.07.2026).*

Legend: **Term/Lang** = semester offered & language; **Wt/ECTS** = GPA weight factor / ECTS (`5 ECTS = 4 SWS` unless noted); **Exam** = Neue SPO format; **KW** = calendar week.

---

## Semester 1 — 1. Studienabschnitt (WS | 30 ECTS | 26 SWS | Wt 1 each)
| # | Code | Module | Term/Lang | Wt/ECTS | Exam (Neue SPO) | Bonus | Responsible (Lecturer) | Core Topics & Tools |
|:-:|:-----|:-------|:---------:|:-------:|:----------------|:-----:|:-----------------------|:--------------------|
| 1 | `MA1_DS` | Mathematik 1 | WS, DE | 1 / 5 (5 SWS) | `schrP` 120m | +10% | Schlickewei | Complex numbers, induction, sequences/series, 1D calc, ODEs |
| 2 | `STA_DS` | Statistik | WS, DE | 1 / 5 | `schrP` 90m | +10% | Huber (Meintrup) | Descriptive stats, plots, distributions, estimation, CIs, tests, intro regression/ANOVA |
| 3 | `INF1_DS` | Informatik für Data Science 1 | WS, DE | 1 / 5 | `schrP` 90m | — | Oelker | Algorithms, pseudocode, complexity, logic gates/CPU, OSI/Wireshark, Bash, IT security/crypto |
| 4 | `STAPRA_DS` | Statistik-Praktikum | WS, DE | 1 / 5 | `PP` [strict]: 70% JMP `schrP` 60m (KW 50/51) + 30% Python `prP` 30m (KW 2/3) | +10% | Huber (Huber/Meintrup) | Data import/viz, simulations, CIs, hypothesis tests, regression/ANOVA in JMP & Python |
| 5 | `PROPRA_DS` | Programmier-Praktikum | WS, DE | 1 / 5 | `prP` 25–30m (JupyterLab SEB, `help()`/`dir()` only) | — | Oelker | Python (OOP, NumPy, Pandas, scikit-learn), IDEs/Jupyter, Bash, SSH remote CLI, intro SQL |
| 6 | `BWLVWL_DS` | Allgemeine BWL und VWL | WS, DE | 1 / 5 | `schrP` 90m (60% BWL / 40% VWL, non-prog calc) | — | Götz (Koch/Scholz) | Mgmt, legal forms, production/marketing/accounting/finance; micro (markets/failure), macro (monetary policy, inflation, GDP) |

## Semester 2 — 1. Studienabschnitt (SS | 30 ECTS | 25 SWS | Wt 1 each)
| # | Code | Module | Term/Lang | Wt/ECTS | Exam (Neue SPO) | Bonus | Responsible (Lecturer) | Core Topics & Tools |
|:-:|:-----|:-------|:---------:|:-------:|:----------------|:-----:|:-----------------------|:--------------------|
| 7 | `MA2_DS` | Mathematik 2 | SS, DE | 1 / 5 (5 SWS) | `schrP` 90m | — | Schlickewei (Meintrup/Oelker) | Power/Taylor series, matrices/determinants, linear maps/eigenvalues, multivariable calc ($\mathbb{R}^n$), vector analysis |
| 8 | `StaMo_DS` | Statistical Modeling | SS, DE | 1 / 5 | `schrP` 90m | +10% | Huber | *Rec: `STA_DS`, `STAPRA_DS`.* Simple/multiple linear regression, $R^2$/RMSE/AIC/BIC, residual diagnostics, dummies, interactions, CV |
| 9 | `INF2_DS` | Informatik für Data Science 2 | SS, DE | 1 / 5 | `schrP` 90m | +10% | Oelker | Python SWE, lists/dicts, testing/debugging, OOAD (inheritance/polymorphism), basic algos/complexity, GUIs |
| 10 | `STAMOD_LAB_DS` | Statistical-Modeling-Lab | SS, DE | 1 / 5 | `PP` [strict]: 30% `SA` (7pp + 10m; MHB says KW 50/51 — verify SS date on Moodle) + 70% `prP` 10m (KW 26/27) | +10% | Huber | Applied linear regression, diagnostics, interactions, model selection (AIC/BIC/CV), team reporting |
| 11 | `SOFDEV_LAB_DS` | Software-Development-Lab | SS, DE | 1 / 5 | `PP` (4 parts): 3× code+5m `mdlP` (Wks 4/7/10, 16.67% ea) + final code+15m `mdlP` (Wk 15, 50%) | — | Oelker | Python SWE project, Git/repos, docs/formatting, unit tests, Docker, Web APIs, Flask, Streamlit |
| 12 | `KONPRO_DS` | Konstruktion und Produktentwicklung | SS, DE | 1 / 5 (5 SWS) | `schrP` 120m | — | Tröber (Weisberger) | Tech drawing, projections/sections, dimensioning, ISO/GD&T tolerances, machine elements, specs (*Lasten-/Pflichtenheft*), morphological box |

## Semester 3 — 2. Studienabschnitt (WS | 30 ECTS | 24 SWS | Wt 2 each)
| # | Code | Module | Term/Lang | Wt/ECTS | Exam (Neue SPO) | Bonus | Responsible (Lecturer) | Core Topics & Tools |
|:-:|:-----|:-------|:---------:|:-------:|:----------------|:-----:|:-----------------------|:--------------------|
| 13 | `WaT_DS` | Wahrscheinlichkeitstheorie | WS, DE | 2 / 5 | `schrP` 90m | — | Schlickewei | Prob spaces, Bayes, RVs/moments/Chebyshev, discrete & continuous dists, random vectors, MGFs, LLN, CLT |
| 14 | `AML_DS` | Applied Machine Learning | WS, DE | 2 / 5 | `PP` [weighted]: 50% `StA` 8pp (KW 51) + 50% `mdlP` 15m (KW 3) | +10% | Huber (Schiendorfer) | ML workflow, classification, logistic reg, trees (Gini/IG), RF/bagging, boosting/XGBoost, P/R/F1, CV/tuning, fairness |
| 15 | `DATENG1_DS` | Data Engineering 1 | WS, DE | 2 / 5 | `PP` [weighted]: 50% `schrP` 45m (KW 48) + 50% `prP` 15–20m DB coding | — | Bock | DB concepts, ER modeling, relational model & normalization, transactions, indexes, SQL, DB integration in code |
| 16 | `ML_LAB_DS` | Machine-Learning-Lab | WS, DE | 2 / 5 | `SA` [strict]: 40% talk 10m (KW 51) + 60% paper 10pp (KW 3) | +10% | Huber (Zieher) | End-to-end Python ML workflow on real data, trees/RF/boosting, feature engineering, GridSearchCV, team project |
| 17 | `AT_DS` | Automatisierungstechnik | WS, DE | 2 / 5 | `schrP` 90m | — | Bregulla | *Rec: Eng. CS/Digitalization.* Control engineering, sensors/actuators, real-time, PLC/SPS programming, HMI/SCADA, industrial networks |
| 18 | `PT_DS` | Produktionstechnik | WS, DE | 2 / 5 | `schrP` 90m | Bonus | Axmann (Feistle/Götz) | Machine tools, machining/3D printing, smart factory, assembly/robotics, production logistics, safety, sustainability |

## Semester 4 — 2. Studienabschnitt (SS | 30 ECTS | 24 SWS | Wt 2 each)
| # | Code | Module | Term/Lang | Wt/ECTS | Exam (Neue SPO) | Bonus | Responsible (Lecturer) | Core Topics & Tools |
|:-:|:-----|:-------|:---------:|:-------:|:----------------|:-----:|:-----------------------|:--------------------|
| 19 | `StatQ_DS` | Statistische Qualitätssicherung | SS, DE | 2 / 5 | `PP` [strict]: 30% team `Proj` (10–12pp + 10m, KW 20/21) + 70% `schrP` 60m | +10% | Huber | QM, Six Sigma/DMAIC, SPC & control charts, MSA, process capability, DoE |
| 20 | `PDL_DS` | Practical Deep Learning | SS, DE | 2 / 5 | `PP` [weighted, **>=42 ECTS**]: 50% `mdlP` 15m (NN/CNN/CV, ~KW 20) + 50% `mdlP` 15m (Seq/NLP/RL) | +10% | Schiendorfer | Perceptrons/FFNN, backprop/autodiff, PyTorch/TF, CNNs, Transformers/Attention, Deep RL, Industry 4.0 |
| 21 | `DATENG2_DS` | Data Engineering 2 | SS, DE | 2 / 5 | `PP` [weighted]: 50% `mdlP` 15–20m (KW 18) + 50% `prP` 15–20m DB coding | — | Bock (Bock/Kastner) | Structured/unstructured data, NoSQL (KV, Graph, Document), parsing/cleaning/imputation, Big Data & Cloud |
| 22 | `DL_LAB_DS` | Deep-Learning-Lab | SS, DE | 2 / 5 | `SA` [**>=42 ECTS**]: 8–15pp DIN-A4 + 15m talk | — | Schiendorfer (Lodes/Steffel) | PyTorch, CNNs/YOLO/Faster R-CNN, RNN/LSTM, Word2Vec/BERT, t-SNE/PCA, Gym/StableBaselines (DQN/PPO), MLflow, Optuna, W&B |
| 23 | `BusInfSyst_DS` | Business Information Systems | SS, **EN** | 2 / 5 | `schrP` 90m (**EN**) | Bonus | Zehbold | ICT/web tech, ERP/SCM/CRM, e-commerce, BPM, knowledge mgmt, Green IT, decision support, e-society |
| 24 | `MKT_DS` | Marketing | SS, DE | 2 / 5 | `schrP` 90m | Bonus | Schwandner (Pelzel) | Customer journey, strategic analysis, segmentation/positioning, 4Ps (product/price/distribution/comms), online marketing |

## Semester 5 — Praktisches Studiensemester (WS | 30 ECTS | 6 SWS | Gate 2 Required for #33 & #34)
| # | Code | Module | Term/Lang | Wt/ECTS | Exam (Neue SPO) | Bonus | Responsible (Lecturer) | Core Topics & Notes |
|:-:|:-----|:-------|:---------:|:-------:|:----------------|:-----:|:-----------------------|:--------------------|
| 33 | `Praktikum_DS` | Praktikum (20 Wochen) | WS, DE | 0 / 23 (0 SWS) | `PrB` 8–12pp (+ 15m talk per SPO Anlage); **Gate 2** | — | Schneider | 20-week approved external industry internship (no universities/institutes); 575 h |
| 34 | `PS_DS` | Praxisseminar | WS, DE/EN | 0 / 2 (2 SWS) | `LN` (pass/fail); 3-day block at semester end (must register!); **Gate 2** | — | Meintrup (Huber/Meintrup) | Reflection, teamwork/moderation/presentation, engineering practice |
| 32 | `AW-Fach` | Allgemeinwiss. Wahlpflichtmodul | WS/SS, var | 2 / 5 (4 SWS) | `LN` (graded; 4 SWS or 2×2 SWS) | var | Faculty | Chosen from THI AW elective catalog (`originals/general/MHB_BA_WPF_WS26_27.pdf`) |

## Semester 6 — 2. Studienabschnitt (SS | 30 ECTS | 24 SWS | Wt 2 per 5 ECTS)
| # | Code | Module | Term/Lang | Wt/ECTS | Exam (Neue SPO) | Bonus | Responsible (Lecturer) | Core Topics & Tools |
|:-:|:-----|:-------|:---------:|:-------:|:----------------|:-----:|:-----------------------|:--------------------|
| 25 | `OPT_DS` | Optimization | SS, **EN** | 2 / 5 | `PP` [weighted, **>=42 ECTS**]: 40% `mdlP` 15m (mid-sem) + 60% model & talk (15m+5m Q&A) | +10% | Schiendorfer | LP/MIP, constraint programming, local/LNS search, ML+MO, RL; MiniZinc, OR-Tools, Gecode, Chuffed, COIN CBC, LocalSolver, SB3, Ray RLlib |
| 26 | `FOR_DS` | Forecasting | SS, **EN** | 2 / 5 | `SA` [weighted]: 40% talk 15m + 60% paper 15pp (KW 26/27) | +10% | Huber | Time series theory, exp. smoothing, ARIMA/SARIMA, Prophet/frequency, RNN/LSTM, predictive maintenance/energy/traffic in Python |
| 27 | `INVFIN_DS` | Investition und Finanzierung | SS, DE | 2 / 5 | `schrP` 90m | — | Albrecht | Static/dynamic investment appraisal, uncertainty, replacement timing, financial planning, equity/debt/leasing/factoring, valuation |
| 28 | `INT_PRJ_DS` | Interdisziplinäres Projekt | SS, DE | 2 / 5 | `Proj` (5–25pp + 15–30m talk per student) | — | Meintrup | Interdisciplinary engineering/business team project, PM methods, SDGs |
| 31 | `FW-Module (×2)` | Fachwiss. Wahlpflichtmodule | SS, var | 4 / 10 (8 SWS) | `LN` (graded; 2×5 ECTS or equivalent 2-SWS modules) | var | Faculty | From DS-eligible FW catalog (`originals/general/MHB_BA_WPF_WS26_27.pdf`) — 10 of 15 total FW ECTS |

## Semester 7 — 2. Studienabschnitt & Thesis (WS | 30 ECTS | 14 SWS)
| # | Code | Module | Term/Lang | Wt/ECTS | Exam (Neue SPO) | Bonus | Responsible (Lecturer) | Core Topics & Notes |
|:-:|:-----|:-------|:---------:|:-------:|:----------------|:-----:|:-----------------------|:--------------------|
| 29 | `ETHRECHT_DS` | Ethik und Recht in Data Science | WS, DE | 2 / 5 | `SA`: 10–20pp + 15–30m talk (partial distance/block) | — | Oelker | Ethics theories, AI/machine ethics, bias, XAI/accountability, DSGVO, EU AI Act, NIST/Microsoft AI frameworks |
| 30 | `IndIntTh_DS` | Industrial Internet of Things | WS, DE | 2 / 5 | `Proj` (teams 4–6): 8–12pp/student + topic talk (~5m) + final talk (~10m) + Q&A | — | Bock | IIoT architectures, industrial comm standards, IIoT data storage/processing, technical + non-technical project parts |
| 31 | `FW-Modul (×1)` | Fachwiss. Wahlpflichtmodul | WS, var | 2 / 5 (4 SWS) | `LN` (graded) | var | Faculty | Completes 15 ECTS / 12 SWS / weight 6 FW requirement |
| 35.1 | `SEMBA_DS` | Seminar Bachelorarbeit | WS, DE | 0 / 3 (2 SWS) | `Koll` 15–60m defense (pass/fail); **§7 SPO** | — | Huber | Thesis presentation prep, visualization, peer/supervisor feedback, defense |
| 35.2 | `BA_DS` | Bachelorarbeit | WS/SS, DE/EN | **4** / 12 (0 SWS) | `BA`: 40–60pp, max **5 months**, 300 h; THI Prof; **§7 SPO** | — | Huber | Independent scientific/applied thesis; strict citation & academic integrity |

---

## Core Technical Stack & Target Career Profiles (MHB §3.3)
- **Data / ML / DL / Time Series**: Python (NumPy, Pandas, scikit-learn, XGBoost, PyTorch, TensorFlow, Prophet, ARIMA/SARIMA, YOLO/Faster R-CNN, Word2Vec/BERT, Gym/StableBaselines3, Ray RLlib, JMP).
- **Data Eng / SWE / MLOps / OR**: SQL, relational modeling & ER, NoSQL (Key-Value, Graph, Document), Git, Bash/SSH, Docker, Unit Testing, Flask, Streamlit, Web APIs, MLflow, Optuna, Weights & Biases, MiniZinc, Google OR-Tools, Gecode, Chuffed, COIN CBC, LocalSolver.
- **Math / Stats / Quality**: Calculus ($\mathbb{R}^1, \mathbb{R}^n$), Linear Algebra, ODEs, Probability Theory, Inferential Stats, Linear Modeling, Six Sigma/DMAIC, SPC/Control Charts, MSA, DoE.
- **Engineering / Business / Governance**: Technical Drawing/GD&T, PLC/SPS & Automation, Production & Logistics, IIoT, BWL/VWL, BIS (ERP/SCM/CRM), Marketing, Corporate Finance/Valuation, DSGVO, EU AI Act, AI Ethics/XAI.

---

## Degree Architecture, GPA Weighting & SPO Rules

- **Key Contacts:** Program Director & Advisor Prof. Dr. Sina Huber (`Sina.Huber@thi.de`, N112, `+49 841 9348-3463`); Exam Board Chair Prof. Dr. Thomas Haug (`thomas.haug@thi.de`); Internship Officer Prof. Dr. Yvonne Schneider (`yvonne.schneider@thi.de`); SCS (`studienangelegenheiten@thi.de`, `praktikum@thi.de`).
- **Legal Hierarchy:** Neue SPO (WS 25/26, + Anlage) > APO THI (17.07.2023) & Immatrikulationssatzung THI (11.12.2023) > Modulhandbuch (MHB) > Moodle course announcements. Ignore `Alte SPO` rules unless explicitly asked.
- **Total Scope:** 7 semesters, **210 ECTS** (1 ECTS = 25 h; 5 ECTS = 125 h), **143 SWS**, **B.Eng.** No pre-study *Vorpraxis*.
- **GPA Weighting (Denominator = 60):**
  - **1. Studienabschnitt (Sem 1–2):** 60 ECTS | 12 modules × wt `1` = **12/60 (20.00%)**
  - **2. Studienabschnitt — Mandatory (Sem 3, 4, 6, 7):** 90 ECTS | 18 modules × wt `2` = **36/60 (60.00%)**
  - **2. Studienabschnitt — Electives:** 20 ECTS = 15 ECTS FW (wt `6`) + 5 ECTS AW (wt `2`) = **8/60 (13.33%)** (`originals/later/degree_future/MHB_BA_WPF_WS26_27.pdf`, Moodle `id=199725`).
  - **Praktisches Studiensemester (Sem 5):** 25 ECTS (20-week external industry internship 23 ECTS + Praxisseminar 2 ECTS) = **0/60 (ungraded)**. Universities/affiliated institutes are NOT permitted.
  - **Bachelorarbeit (Sem 7):** 15 ECTS = Thesis 12 ECTS (wt `4` = **4/60 = 6.67%**) + Seminar/Kolloquium 3 ECTS (wt `0`, pass/fail).
- **Hard Progression Gates (§7 SPO):**
  1. **Gate 1 (Entry into Sem 3+):** **>= 42 ECTS** from Sem 1–2.
  2. **Gate 2 (Entry into Sem 5 Praktikum):** **ALL 60 ECTS** of Sem 1–2 passed (>= 4.0) **AND >= 20 ECTS** from mandatory Sem 3–4 modules.
- **Annual Lecture Cadence:** Odd-semester mandatory lectures (1, 3, 5, 7) run **WS only**; even-semester (2, 4, 6) run **SS only**; only `BA_DS` runs WS & SS. (Mandatory exams are typically offered every semester as `W` retakes.)

## Examination Formats, Portfolio Traps & Bonus Modules
- **Formats:** `schrP` (90–120m written), `mdlP` (15–30m oral), `prP` (15–30m practical), `StA` (10–20pp paper), `SA` (10–20pp + 15–30m talk), `Proj` (team, 5–25pp + 15–30m talk/student), `PP`/`PF` (2–6 partial parts), `PrB` (8–12pp + 15m talk), `BA` (40–60pp, max 5 mo, 300 h, DE/EN) + `Koll` (15–60m defense, pass/fail), `LN` (elective, >= 4.0).
- **Strict fail-all rule** *(failing any part = module `5.0`; missing any part = `n` / repeat entire module)*: `STAPRA_DS`, `STAMOD_LAB_DS`, `ML_LAB_DS`, `StatQ_DS` (verify `SOFDEV_LAB_DS`, `DL_LAB_DS`, `INT_PRJ_DS`, `IndIntTh_DS` on Moodle).
- **Weighted partial-credit rule** *(if >= 1 part taken, missed parts = 0 pts)*: `AML_DS`, `DATENG1_DS`, `DATENG2_DS`, `PDL_DS`, `OPT_DS`, `FOR_DS`.
- **Bonus-Point Modules (15 total, typically up to +10%):** `MA1_DS`, `STA_DS`, `STAPRA_DS`, `StaMo_DS`, `INF2_DS`, `STAMOD_LAB_DS`, `AML_DS`, `ML_LAB_DS`, `PT_DS`, `StatQ_DS`, `PDL_DS`, `BusInfSyst_DS`, `MKT_DS`, `OPT_DS`, `FOR_DS`.

## Source Docs & Moodle IDs
- **`originals/general/`:** `2025_02_17_SPO_BA_DSTW_{Satzung_clean,Anlage,AEnderungssatzung}.pdf`, `MHB_B_DS_WS26_27_Neue_SPO.pdf`, `WS_2026_27_Semesterkalender_DS.pdf`, `WI_PrfgAngebot_WS26_27_23-10-2026_DS_B.pdf`, `PrfgTermine_DS-B_WS2026.pdf`.
- **`originals/later/`:** `degree_future/` (FW/AW, PRIMUSS, internship, thesis, credit-transfer PDFs) & `moodle_misc/`.
- **Moodle IDs:** `MA1_DS` (`8393`), `STA_DS` (`2049` Meintrup — live `STA_DS` + `STAPRA_DS`), `INF1_DS` (`8336`), `PROPRA_DS` (`11363`, repo `gitlab.com/courses_pub/praktikum-ds.git`), `BWLVWL_DS` (`6590`), DS Info (`8243`), WI Info (`6212`), WI Exams (`6213`).
- **Career Profiles**: Data Scientist / ML Engineer · Data Engineer / MLOps Specialist · DS/AI Project & Program Lead · Data Governance & Change Mgmt · Business & Market Analytics · AI Product Owner / Digital PM · IT/AI Project Manager · Quality & Process Engineer (DS focus) · Industrial R&D (Manufacturing, Energy, Mobility).
