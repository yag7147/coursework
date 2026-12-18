---
course: STA_DS
aliases:
  - STA_DS Index
  - Statistik Übersicht
---

# Statistik (`STA_DS`)

Themenübersicht und Quellenmapping für **Statistik** (Data Science, Prof. Dr. David Meintrup, TH Ingolstadt). Grundlage ist das begleitende Lehrbuch *Angewandte Statistik – Eine Einführung mit JMP* (`BuchNeuauflage.pdf`, 2. Auflage 2026) zusammen mit den wöchentlichen Vorlesungsfolien, Aufgabenblättern und JMP-Datensätzen.

## Prüfungshinweise

- **Praktische Prüfung JMP** (Teil 1 der Portfolio-Prüfung für das Modul *Statistik-Praktikum*): Abgabe der bearbeiteten Datentabelle als `.jmp`-Datei (`Nachname.jmp`); Probedatensatz: `originals/sem1/STA_DS/Praktische Prüfung JMP Proberunde/Probelauf.jmp`.
- **Stoffabgrenzung (Praktische Prüfung):** Nicht-parametrische Tests und Äquivalenztests (Woche 10) sind laut Ankündigung vom 08.12.2026 nicht relevant für die praktische Prüfung.

## Grundlagen & Explorative Datenanalyse

- [x] [[jmp-basics|Erste Schritte mit JMP]] — Navigation in JMP, Datenimport, Spalten-/Zeileneigenschaften, Formeln, Dynamic Linking, Distribution, Tabulate, Graph Builder und Speichern von Skripten.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 1.1, S. 3), `originals/sem1/STA_DS/Woche 1： JMP kennenlernen/IntroJMP_THI_Oct26.jrn`, `originals/sem1/STA_DS/Woche 1： JMP kennenlernen/StaPra_Blatt01.pdf`, `originals/sem1/STA_DS/Woche 1： JMP kennenlernen/Fitness.jmp`, `originals/sem1/STA_DS/Woche 1： JMP kennenlernen/NeurodermitisDataExcel.xlsx`, `originals/sem1/STA_DS/Woche 1： JMP kennenlernen/JMP lernen - Videos und One-Page Guides.md`
- [x] [[statistics-basics-and-scales|Grundbegriffe, Merkmale und Skalen]] — Vier Bereiche der Angewandten Statistik, ADC-Workflow, Grundgesamtheit vs. Stichprobe, Merkmals- und Skalenniveaus sowie deren Modeling Types in JMP.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 1.2–1.3, S. 3–15), `originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/blatt01.pdf`
- [x] [[data-collection-and-cleaning|Datengewinnung, Stichproben und Datenbereinigung]] — Studiendesigns (Beobachtungsstudien, prospektiv/retrospektiv, Confounding, Experimente), Stichprobenziehung, Repräsentativität sowie Datenbereinigung und Datenqualität in JMP.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 1.4, S. 16–26), `originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/blatt02.pdf`, `originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/FENSTER.docx`, `originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/Studierendenumfrage_klein.xlsx`, `originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/Studierendenumfrage_gross.xlsx`, `originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/EurostatTable.xls`
- [x] [[location-and-quantiles|Lagemaße, Quantile und Ausreißer]] — Modus, Median, arithmetisches Mittel (inkl. geschichteter Stichproben), Quantile mit linearer Interpolation sowie Ausreißerdiagnostik nach Tukey und z-Scores.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 2.1–2.2, S. 27–48), `originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/blatt03.pdf`, `originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/blatt04.pdf`, `originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/Studienalltag.xlsx`
- [x] [[dispersion-and-shape|Streuungs- und Formmaße]] — Spannweite, Interquartilsabstand, mittlere absolute Abweichung, Varianz, Standardabweichung, Variationskoeffizient sowie Schiefe und Kurtosis (Exzess).
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 2.3–2.4, S. 49–64), `originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/blatt03.pdf`, `originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/blatt04.pdf`, `originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/Studienalltag.xlsx`
- [x] [[univariate-and-bivariate-plots|Univariate und bivariate Graphiken & Korrelation]] — Histogramme, Boxplots, Balken- und Variabilitätsdiagramme, Streudiagramme, Pearson- und Spearman-Korrelation, Kontingenztabellen und Mosaik-Diagramme.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 3.1–3.2, S. 65–99), `originals/sem1/STA_DS/Woche 4： Kapitel 3 Graphische Darstellungen/AL_Europa.jmp`, `originals/sem1/STA_DS/Woche 5： Normalverteilung und Konfidenzintervalle/blatt05.pdf` (Aufgabe 3), `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchMeintrupData/Sauerstoff.jmp`
- [ ] **Multivariate Darstellungen und Kennzahlen vs. Graphiken** (`multivariate-visualizations.md`) — Heatmaps, Landkarten, erweiterte Streudiagramme, Parallel Plots sowie das Zusammenspiel von Graphiken und statistischen Kennzahlen.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 3.3, S. 99–116), `originals/sem1/STA_DS/Woche 4： Kapitel 3 Graphische Darstellungen/AL_Europa.jmp`

## Wahrscheinlichkeit, Verteilungen & Schätzen

- [ ] **Wahrscheinlichkeiten, Verteilungen und Normalverteilung** (`probability-and-normal-distribution.md`) — Wahrscheinlichkeitsbegriff, Verteilungsmodelle, Normalverteilung, 68-95-99.7-Regel, Standardisierung (z-Transformation) sowie Wahrscheinlichkeits- und Quantilberechnung in JMP.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 4.1–4.2, S. 117–150), `originals/sem1/STA_DS/Woche 5： Normalverteilung und Konfidenzintervalle/Statistik Normalverteilung und Fehlerbalken (Kap. 4).pdf`, `originals/sem1/STA_DS/Woche 5： Normalverteilung und Konfidenzintervalle/blatt05.pdf`
- [ ] **Schätzer, ZGWS, Konfidenzintervalle und Fehlerbalken** (`estimators-clt-and-confidence-intervals.md`) — Parameter vs. Schätzer, Zentraler Grenzwertsatz (ZGWS), Standardabweichung (SD) vs. Standardfehler (SE), Konfidenzintervalle und korrekte Interpretation von Fehlerbalken.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 4.3–4.4, S. 151–186), `originals/sem1/STA_DS/Woche 5： Normalverteilung und Konfidenzintervalle/Statistik Normalverteilung und Fehlerbalken (Kap. 4).pdf`, `originals/sem1/STA_DS/Woche 5： Normalverteilung und Konfidenzintervalle/blatt05.pdf`

## Hypothesentests & Testverfahren

- [ ] **Grundlagen statistischer Hypothesentests** (`hypothesis-testing-fundamentals.md`) — Testlogik (Null- und Alternativhypothese, ein- vs. zweiseitig), Fehler 1. und 2. Art, Entscheidungsregeln (Annahmebereich/KI, z-Wert, p-Wert), systematischer Ablauf sowie Teststärke (Power) und Stichprobenplanung.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 5, S. 187–216), `originals/sem1/STA_DS/Woche 6： Hypothesentests/Statistik Grundlagen der Hypothesentests (Kap. 5).pdf`, `originals/sem1/STA_DS/Woche 6： Hypothesentests/blatt06.pdf`, `originals/sem1/STA_DS/Woche 6： Hypothesentests/JMP_Tabelle_zu_z-Test.jmp`
- [ ] **t-Tests für eine und zwei Stichproben** (`t-tests.md`) — Einstichproben-t-Test, Abgrenzung abhängiger und unabhängiger Stichproben, gepaarter t-Test sowie Zweistichproben-t-Test (Pooled vs. Welch) inkl. Voraussetzungen und Durchführung in JMP.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 6.1.1, 6.2.1–6.2.3, S. 217–222, 255–272), `originals/sem1/STA_DS/Woche 7： t-Tests/blatt07.pdf`, `originals/sem1/STA_DS/Woche 7： t-Tests/Braking.jmp`, `originals/sem1/STA_DS/Woche 7： t-Tests/Gingko.jmp`, `originals/sem1/STA_DS/Woche 7： t-Tests/Job_satisfaction.jmp`, `originals/sem1/STA_DS/Woche 7： t-Tests/Running_Heats.jmp`
- [ ] **Tests für Anteile und Standardabweichungen** (`proportion-and-variance-tests.md`) — Ein- und Zweistichproben-Tests für Anteilswerte sowie Ein- und Zweistichproben-Tests für Varianzen/Standardabweichungen inkl. Voraussetzungen und Fallstudien.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 6.1.2–6.1.3, 6.2.4–6.2.5, S. 222–232, 272–282), `originals/sem1/STA_DS/Woche 9： Tests für Anteile und Standardabweichungen/blatt08.pdf`, `originals/sem1/STA_DS/Woche 9： Tests für Anteile und Standardabweichungen/Brauerei.jmp`, `originals/sem1/STA_DS/Woche 9： Tests für Anteile und Standardabweichungen/WorldTradeCenter.pdf`
- [ ] **Nichtparametrische Rangtests (Wilcoxon)** (`nonparametric-tests.md`) — Grenzen des t-Tests bei kleinen/schiefen Stichproben und Ausreißern, Normalverteilungsprüfung, Wilcoxon-Vorzeichen-Rangtest (eine/abhängige Stichproben) und Wilcoxon-Rangsummentest (unabhängige Stichproben).
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 6.1.4, 6.2.6–6.2.7, S. 232–238, 282–294), `originals/sem1/STA_DS/Woche 10： nicht-parametrische Tests und Äquivalenztests/Nichtparametrische Tests und Äquivalenztests.pdf`, `originals/sem1/STA_DS/Woche 10： nicht-parametrische Tests und Äquivalenztests/blatt09.pdf`, `originals/sem1/STA_DS/Woche 10： nicht-parametrische Tests und Äquivalenztests/Studierende.jmp`
- [ ] **Äquivalenztests (TOST)** (`equivalence-tests.md`) — Nachweis praktischer Gleichheit statt Unterschied, Äquivalenzgrenzen und TOST-Verfahren für eine, zwei abhängige und zwei unabhängige Stichproben in JMP.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 6.3, S. 298–309), `originals/sem1/STA_DS/Woche 10： nicht-parametrische Tests und Äquivalenztests/Nichtparametrische Tests und Äquivalenztests.pdf`, `originals/sem1/STA_DS/Woche 10： nicht-parametrische Tests und Äquivalenztests/blatt09.pdf`, `originals/sem1/STA_DS/Woche 10： nicht-parametrische Tests und Äquivalenztests/Studierende.jmp`

## Aufbau statistischer Studien & Praxis

- [ ] **Aufbau statistischer Studien (IMRaD & Fallstudien)** (`empirical-study-design.md`) — Gliederung empirischer Studien nach IMRaD, Power- und Stichprobenplanung vor Datenerhebung, typische Fehler sowie Analyse realer Fallstudien.
  - Quellen: `originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` (Kap. 6.4, S. 310–318), `originals/sem1/STA_DS/Woche 8： Statistische Studien/Statistik Aufbau statistischer Studien.pdf`, `originals/sem1/STA_DS/Woche 8： Statistische Studien/FallstudieRaucher.pdf`, `originals/sem1/STA_DS/Woche 8： Statistische Studien/FallstudieRaucher.jmp`, `originals/sem1/STA_DS/Woche 8： Statistische Studien/Streaming.pdf`, `originals/sem1/STA_DS/Woche 8： Statistische Studien/Streaming.jmp`

> [!info]- Segmentierungs-Log
> | Datei (`originals/sem1/STA_DS/...`) | Bytes | Status | Zielsegment |
> | :--- | ---: | :--- | :--- |
> | `Allgemeine Informationen zu JMP/2018 Feb - Meintrup - Angewandte Statistik.pdf` | 12833442 | Referenz | Alt-Auflage 2018 (ersetzt durch BuchNeuauflage.pdf) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData.zip` | 13274171 | übersprungen | Archiv (entpackt in BuchMeintrupData/) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/.DS_Store` | 6148 | übersprungen | Verwaltung |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/2018 Feb - Meintrup - Angewandte Statistik.pdf` | 12833442 | übersprungen | Duplikat |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/ActiveComponent.jmp` | 1938 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/BreakingStrength.jmp` | 2150 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Bridges.jmp` | 155444 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Bulbs.jmp` | 1016 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Cables.jmp` | 1819 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/CarTires.jmp` | 1737 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Cars.jmp` | 3114 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/CarsUSJapan.jmp` | 6450 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/CatOwner.jmp` | 877 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Cell.jmp` | 7077 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Citations.jmp` | 1395 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Consumption.jmp` | 1912 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/CorrEnglishMathematics.jmp` | 1914 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/DelaysForThreeAirports.jmp` | 86658 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/EUWindenergyCapacity.jmp` | 23137 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Einkommen.jmp` | 7548 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/ExamResults.jmp` | 3004 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/FlowerVendor.jmp` | 998 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Foil.jmp` | 1323 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Fruitflies.jmp` | 10739 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Heart.jmp` | 5965 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Height.jmp` | 3187 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Helikopter.jmp` | 6290 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Hotel.jmp` | 1244 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Kevlar.jmp` | 1010 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/LateArrival.jmp` | 1003 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Lehrmethoden.jmp` | 7300 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Lifespan.jmp` | 1516 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Lotto.jmp` | 2612 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Neurodermitis.jmp` | 1369 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/NoShows.jmp` | 1804 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Pets.jmp` | 975 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/PhoneDefects.jmp` | 1606 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Religion.jmp` | 1955 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Resistance.jmp` | 1606 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Restaurant.jmp` | 1667 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Sauerstoff.jmp` | 9248 | Datensatz | `univariate-and-bivariate-plots.md` |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/SchoolType.jmp` | 2795 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Schwangerschaft.jmp` | 1301 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/SpanishWines.jmp` | 9258 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Sprachtest.jmp` | 7246 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Supermarkets.jmp` | 3166 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Tape.jmp` | 8550 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Tatort.jmp` | 1440 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Teaching.jmp` | 1908 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/TourDeFrance.jmp` | 1010 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Train.jmp` | 1120 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/US2016.jmp` | 7189 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/USAirlineDelayData.jmp` | 2383 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/WaitingTimes.jmp` | 1661 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/WhiteCollar.jmp` | 986 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchMeintrupData/Yield.jmp` | 4379 | Datensatz | Begleitdaten Buch (Meintrup) |
> | `Allgemeine Informationen zu JMP/BuchNeuauflage.pdf` | 12519413 | segmentiert | alle Segmente (Kap. 1–6) |
> | `Allgemeine Informationen zu JMP/Englische Bücher (z.T. in der Bibliothek verfügbar.md` | 251 | übersprungen | Literaturhinweis |
> | `Allgemeine Informationen zu JMP/P. Goos, D. Meintrup： Statistics with JMP： Hypot.md` | 171 | übersprungen | Literaturhinweis |
> | `Allgemeines/Herzlich Willkommen!.md` | 164 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-10-02 JMP installieren/[152215] David Meintrup.md` | 1731 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-10-02 JMP installieren/[152216] David Meintrup.md` | 1726 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-10-04 Link für Vorlesung am Montag 05.10.2026/[152240] David Meintrup.md` | 2430 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-10-12 Heute Beginn um 17_00 Uhr/[152574] David Meintrup.md` | 229 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-10-22 Link für Vorlesung am 23.10.2026/[153197] David Meintrup.md` | 478 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-10-27 Infos für diese Woche/[153411] David Meintrup.md` | 1372 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-11-02 Vorlesungsbeginn heute um 14_55 !/[153683] David Meintrup.md` | 275 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-11-09 K111/[154053] David Meintrup.md` | 103 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-11-15 Vorlesung am 16.11. wird vorgezogen/[154404] David Meintrup.md` | 274 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-11-16 heute： 14.00 Uhr im K011/[154435] David Meintrup.md` | 129 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-11-17 Evaluation/[154527] David Meintrup.md` | 309 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-11-18 Informationen für die nächsten zwei Wochen/[154624] David Meintrup.md` | 1209 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-11-27 Vorlesung am Montag, 30. November wird vorgezogen/[155109] David Meintrup.md` | 281 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-11-30 heute 14_00 Uhr im K110/[155207] David Meintrup.md` | 117 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-12-07 Treffpunkt um 17_00 Uhr/[155576] David Meintrup.md` | 134 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-12-08 Infos zu Freitag 11.12. und Montag 14.02/[155670] David Meintrup.md` | 1055 | Prüfungshinweis | Prüfungshinweise |
> | `Allgemeines/Nachrichten und Ankündigungen/26-12-14 heute 14_00 Uhr im K013/[155961] David Meintrup.md` | 117 | übersprungen | Verwaltung |
> | `Allgemeines/Nachrichten und Ankündigungen/26-12-17 Praktische Prüfung JMP - Freitag, 18.12.2026 im K110/[156215] David Meintrup.md` | 427 | Prüfungshinweis | Prüfungshinweise |
> | `Allgemeines/Nachrichten und Ankündigungen/Forum intro.md` | 30 | übersprungen | Verwaltung |
> | `Allgemeines/Sie sind in Gruppe 3. Ihre Prüfung： Freitag, 18.12... (Kopie).md` | 120 | übersprungen | Verwaltung |
> | `Allgemeines/Sie sind in Gruppe 3. Ihre Prüfung： Freitag, 18.12... (Kopie)_old.md` | 120 | übersprungen | Verwaltung |
> | `Allgemeines/_Statistik_Lehrendendetails.pdf` | 387847 | übersprungen | Verwaltung (Evaluation) |
> | `Praktische Prüfung JMP Proberunde/Abgabe JMP - Praktische Prüfung/Assignment intro.md` | 99 | Prüfungshinweis | Prüfungshinweise |
> | `Praktische Prüfung JMP Proberunde/Bestätigen Sie Ihre Teilnahme an der ersten Teilpr.md` | 284 | übersprungen | Verwaltung |
> | `Praktische Prüfung JMP Proberunde/Probelauf.jmp` | 5099 | Prüfungshinweis | Prüfungshinweise (Datensatz) |
> | `Praktische Prüfung JMP/Bestätigen Sie Ihre Teilnahme an der ersten Teilpr.md` | 284 | übersprungen | Verwaltung |
> | `Woche 10： nicht-parametrische Tests und Äquivalenztests/Nichtparametrische Tests und Äquivalenztests.pdf` | 2006620 | segmentiert | `nonparametric-tests.md`, `equivalence-tests.md` |
> | `Woche 10： nicht-parametrische Tests und Äquivalenztests/Studierende.jmp` | 22926 | Datensatz | `nonparametric-tests.md`, `equivalence-tests.md` |
> | `Woche 10： nicht-parametrische Tests und Äquivalenztests/blatt09.pdf` | 157749 | segmentiert | `nonparametric-tests.md`, `equivalence-tests.md` |
> | `Woche 1： JMP kennenlernen/Fitness.jmp` | 9922 | Datensatz | `jmp-basics.md` |
> | `Woche 1： JMP kennenlernen/IntroJMP_THI_Oct26.jrn` | 123225 | segmentiert | `jmp-basics.md` |
> | `Woche 1： JMP kennenlernen/JMP lernen - Videos und One-Page Guides.md` | 162 | segmentiert | `jmp-basics.md` |
> | `Woche 1： JMP kennenlernen/NeurodermitisDataExcel.xlsx` | 13594 | Datensatz | `jmp-basics.md` |
> | `Woche 1： JMP kennenlernen/StaPra_Blatt01.pdf` | 51762 | segmentiert | `jmp-basics.md` |
> | `Woche 2： Abschnitte 1.2, 1.3 und 1.4/EurostatTable.xls` | 58880 | Datensatz | `data-collection-and-cleaning.md` |
> | `Woche 2： Abschnitte 1.2, 1.3 und 1.4/FENSTER.docx` | 15971 | segmentiert | `data-collection-and-cleaning.md` |
> | `Woche 2： Abschnitte 1.2, 1.3 und 1.4/Studierendenumfrage_gross.xlsx` | 8507 | Datensatz | `data-collection-and-cleaning.md` |
> | `Woche 2： Abschnitte 1.2, 1.3 und 1.4/Studierendenumfrage_klein.xlsx` | 5609 | Datensatz | `data-collection-and-cleaning.md` |
> | `Woche 2： Abschnitte 1.2, 1.3 und 1.4/blatt01.pdf` | 187033 | segmentiert | `statistics-basics-and-scales.md` |
> | `Woche 2： Abschnitte 1.2, 1.3 und 1.4/blatt02.pdf` | 224408 | segmentiert | `data-collection-and-cleaning.md` |
> | `Woche 3： Kapitel 2 Statistische Kennzahlen/Studienalltag.xlsx` | 11047 | Datensatz | `location-and-quantiles.md`, `dispersion-and-shape.md` |
> | `Woche 3： Kapitel 2 Statistische Kennzahlen/blatt03.pdf` | 214243 | segmentiert | `location-and-quantiles.md`, `dispersion-and-shape.md` |
> | `Woche 3： Kapitel 2 Statistische Kennzahlen/blatt04.pdf` | 246641 | segmentiert | `location-and-quantiles.md`, `dispersion-and-shape.md` |
> | `Woche 4： Kapitel 3 Graphische Darstellungen/AL_Europa.jmp` | 29003 | Datensatz | `univariate-and-bivariate-plots.md`, `multivariate-visualizations.md` |
> | `Woche 5： Normalverteilung und Konfidenzintervalle/Statistik Normalverteilung und Fehlerbalken (Kap. 4).pdf` | 2072564 | segmentiert | `probability-and-normal-distribution.md`, `estimators-clt-and-confidence-intervals.md` |
> | `Woche 5： Normalverteilung und Konfidenzintervalle/blatt05.pdf` | 218802 | segmentiert | `univariate-and-bivariate-plots.md`, `probability-and-normal-distribution.md`, `estimators-clt-and-confidence-intervals.md` |
> | `Woche 6： Hypothesentests/JMP_Tabelle_zu_z-Test.jmp` | 2928 | Datensatz | `hypothesis-testing-fundamentals.md` |
> | `Woche 6： Hypothesentests/Statistik Grundlagen der Hypothesentests (Kap. 5).pdf` | 1215493 | segmentiert | `hypothesis-testing-fundamentals.md` |
> | `Woche 6： Hypothesentests/blatt06.pdf` | 237149 | segmentiert | `hypothesis-testing-fundamentals.md` |
> | `Woche 7： t-Tests/Braking.jmp` | 800 | Datensatz | `t-tests.md` |
> | `Woche 7： t-Tests/Gingko.jmp` | 1928 | Datensatz | `t-tests.md` |
> | `Woche 7： t-Tests/Job_satisfaction.jmp` | 598 | Datensatz | `t-tests.md` |
> | `Woche 7： t-Tests/Running_Heats.jmp` | 1298 | Datensatz | `t-tests.md` |
> | `Woche 7： t-Tests/blatt07.pdf` | 252097 | segmentiert | `t-tests.md` |
> | `Woche 8： Statistische Studien/FallstudieRaucher.jmp` | 1593 | Datensatz | `empirical-study-design.md` |
> | `Woche 8： Statistische Studien/FallstudieRaucher.pdf` | 258098 | segmentiert | `empirical-study-design.md` |
> | `Woche 8： Statistische Studien/Statistik Aufbau statistischer Studien.pdf` | 1218491 | segmentiert | `empirical-study-design.md` |
> | `Woche 8： Statistische Studien/Streaming.jmp` | 1826 | Datensatz | `empirical-study-design.md` |
> | `Woche 8： Statistische Studien/Streaming.pdf` | 82830 | segmentiert | `empirical-study-design.md` |
> | `Woche 9： Tests für Anteile und Standardabweichungen/Brauerei.jmp` | 7650 | Datensatz | `proportion-and-variance-tests.md` |
> | `Woche 9： Tests für Anteile und Standardabweichungen/WorldTradeCenter.pdf` | 86877 | segmentiert | `proportion-and-variance-tests.md` |
> | `Woche 9： Tests für Anteile und Standardabweichungen/blatt08.pdf` | 148400 | segmentiert | `proportion-and-variance-tests.md` |
