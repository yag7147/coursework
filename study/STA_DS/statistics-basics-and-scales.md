---
course: STA_DS
topics:
  - Grundbegriffe der Statistik
  - Merkmale und Skalen
aliases:
  - Grundbegriffe der Statistik und Skalen
  - Grundbegriffe der Statistik
  - Merkmale und Skalen
  - ADC-ADC-Workflow
  - Grundgesamtheit und Stichprobe
  - Skalenniveaus
sources:
  - originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf
  - originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/blatt01.pdf
---

# Grundbegriffe der Statistik und Skalen

> [!abstract] Überblick
> Die Angewandte Statistik strukturiert den Weg von einer inhaltlichen Fragestellung bis zur belastbaren Schlussfolgerung in vier methodische Aufgabenbereiche und den sechsstufigen ADC–ADC-Workflow. Zentral für jede Auswertung sind die saubere Trennung zwischen Grundgesamtheit und Stichprobe (samt zugehöriger Fehlerarten) sowie die fachlich korrekte Einordnung von Variablen nach ihrem Skalenniveau.

## Aufgabenbereiche der Angewandten Statistik

Empirische Untersuchungen — etwa eine klinische Studie zur Blutdrucksenkung oder eine Wahlumfrage — lassen sich nicht mit einem einzigen statistischen Werkzeug beantworten. Stattdessen bündelt die Angewandte Statistik ihre Methoden zur Gewinnung und Analyse von Daten in vier Aufgabenbereichen:

- **Planen:** Alle Verfahren zur Vorbereitung der Datenerhebung. Bei einer Medikamentenstudie wird beispielsweise festgelegt, welche Patientinnen und Patienten teilnehmen und über welchen Zeitraum beobachtet wird. Werden Daten durch gezielte Experimente gewonnen, kommt die statistische Versuchsplanung (*Design of Experiments*) zum Einsatz.
- **Beschreiben und entdecken:** Das kompakte Zusammenfassen vorliegender Daten durch charakteristische Kennzahlen und Graphiken bildet die **Deskriptive Statistik**. Geht es darüber hinaus darum, mithilfe beschreibender Werkzeuge erste Muster, Auffälligkeiten und Zusammenhänge aufzuspüren, spricht man von **Explorativer Datenanalyse (EDA)**.
- **Schließen:** Soll aus einer Stichprobe — etwa $1000$ Wahlberechtigten — auf das Wahlverhalten der gesamten Wahlbevölkerung geschlossen werden, benötigt man Schätzer, Konfidenzintervalle und Hypothesentests. Dieser Bereich heißt **Statistische Inferenz**.
- **Erklären und Vorhersagen:** Um Zusammenhänge zwischen mehreren Variablen gleichzeitig zu erfassen (etwa wie Alter, Geschlecht und Bildungsstand gemeinsam das Wahlverhalten beeinflussen), werden **Statistische Modelle** wie Regression oder Varianzanalyse aufgestellt. Im Idealfall lassen sich damit Phänomene sowohl erklären als auch für neue Fälle vorhersagen.

## Der ADC–ADC-Workflow und die Analysephase

Unabhängig vom Anwendungsgebiet folgt eine empirische Studie einem wiederkehrenden, sechsstufigen Ablauf, der sich unter dem englischen Akronym **ADC–ADC** zusammenfassen lässt.

```mermaid
flowchart LR
    A["1. Ask<br/>Fragestellung"] --> D1["2. Design<br/>Studiendesign"]
    D1 --> C1["3. Collect<br/>Datengewinnung"]
    C1 --> A2["4. Analyze<br/>Datenanalyse"]
    A2 --> D2["5. Document<br/>Dokumentation"]
    D2 --> C2["6. Conclude<br/>Schlussfolgerung"]
    C2 -.->|"neue Fragen /<br/>Rückbezug"| A
```

1. **Ask (Fragestellung):** Am Beginn steht eine präzise fachliche Frage oder These. Erst ein klares Ziel bestimmt, welche Daten überhaupt erhoben werden müssen.
2. **Design (Studiendesign):** Hier wird die [[data-collection-and-cleaning#Studiendesign und Datenerhebung|Datengewinnung]] geplant — welche Grundgesamtheit untersucht wird, wie die Stichprobe gezogen wird und welches Erhebungsdesign (kontrolliertes Experiment, Beobachtungsstudie oder Umfrage) geeignet ist.
3. **Collect (Datenerhebung):** Die Daten werden gemäß dem gewählten Design erhoben. Hohe methodische Sorgfalt ist entscheidend, um Erhebungs- und Messfehler klein zu halten.
4. **Analyze (Datenanalyse):** Die erhobenen Rohdaten werden bereinigt, strukturiert und mit deskriptiven, induktiven sowie modellierenden Verfahren ausgewertet.
5. **Document (Dokumentation):** Ergebnisse werden transparent und nachvollziehbar mit Graphiken, präzisen Kennzahlen sowie vollständiger Offenlegung der verwendeten Verfahren und Annahmen aufbereitet.
6. **Conclude (Schlussfolgerung):** Die statistischen Resultate werden auf die ursprüngliche Fragestellung (*Ask*) zurückbezogen, fachlich interpretiert und hinsichtlich verbleibender Unsicherheiten sowie praktischer Konsequenzen eingeordnet.

> [!warning] Fundament und GIGO-Prinzip
> Die ersten drei Phasen (**Ask, Design, Collect**) bilden das Fundament jeder empirischen Arbeit. Fehler in diesem Abschnitt — etwa ein ungeeignetes Studiendesign oder eine verzerrte Datenerhebung — lassen sich in den nachfolgenden Schritten selbst durch noch so ausgefeilte statistische Verfahren nicht mehr korrigieren. Dieses Prinzip wird als **GIGO** (*Garbage in, garbage out*) bezeichnet.

Die vierte Phase (**Analyze**) verwandelt Rohdaten in strukturierte Erkenntnisse und gliedert sich in vier aufeinander aufbauende Teilschritte:

```mermaid
flowchart LR
    S1["1. Data Cleaning<br/>Duplikate · Missing Data · Ausreißer"] --> S2["2. EDA<br/>Kennzahlen · Histogramme · Boxplots"]
    S2 --> S3["3. Statistische Inferenz<br/>Schätzer · Konfidenzintervalle · Tests"]
    S3 --> S4["4. Statistische Modelle<br/>Regression · Varianzanalyse · Prognose"]
```

Am Beispiel einer Wahlumfrage unter $1000$ Wahlberechtigten greifen diese vier Schritte direkt ineinander:

1. **Datenqualität sichern (*[[data-collection-and-cleaning|Data Cleaning]]*):** Vor jeder Berechnung werden Daten auf Plausibilität, Vollständigkeit und Konsistenz geprüft. Messfehler, Duplikate, unplausible Eingaben (wie ein angegebenes Alter von $200$ Jahren) und Ausreißer werden identifiziert; zudem wird festgelegt, wie fehlende Werte (*Missing Data*, z. B. „Weiß nicht“ oder „Keine Angabe“) behandelt werden.
2. **Explorative Datenanalyse (*EDA*):** Mithilfe von Kennzahlen ([[location-and-quantiles|Mittelwert, Median]], [[dispersion-and-shape|Streuung]]) und Graphiken ([[univariate-and-bivariate-plots|Histogramme, Boxplots, Balkendiagramme]]) wird ein Verständnis für die Daten entwickelt. So lassen sich etwa Wahlabsichten als Balkendiagramm darstellen und Parteipräferenzen nach Altersgruppe oder Region vergleichen.
3. **Statistische Inferenz:** Nun erfolgt der Übergang von der Stichprobe zur Grundgesamtheit. Der beobachtete Stimmenanteil einer Partei von $27\,\%$ dient als Schätzer für den wahren Anteil in der Wahlbevölkerung; ergänzt wird er durch ein Konfidenzintervall (z. B. $24\,\%$ bis $30\,\%$) oder einen Hypothesentest zur Frage, ob ein Vorsprung über bloße Stichprobenschwankung hinausgeht.
4. **Statistische Modelle:** Mehrere Variablen werden gemeinsam modelliert — etwa wie Alter, Geschlecht und Bildungsstand zusammen die Wahlentscheidung prägen —, um Ursache-Wirkungs-Beziehungen zu prüfen oder Prognosen zu erstellen.

Ohne gesicherte Datenqualität bleibt jede EDA wertlos, ohne EDA fehlt die Orientierung für sinnvolle Schätzungen und Tests, und statistische Modelle setzen voraus, dass die beteiligten Variablen zuvor gut verstanden wurden.

## Grundgesamtheit, Stichprobe und Inferenz

Jede statistische Auswertung beginnt mit den einzelnen Personen oder Objekten, von denen Daten erhoben werden — den **statistischen Einheiten** (oder *Subjekten*), wozu ebenso Schulen, Krankenhäuser, Städte, Bauteile oder Länder zählen können.

> [!info] Grundgesamtheit, Stichprobe und Vollerhebung
> - Die **Grundgesamtheit** (*Population*) ist die Menge aller statistischen Einheiten, die für eine Fragestellung von Interesse sind.
> - Eine **Stichprobe** (*Sample*) ist die tatsächlich untersuchte Teilmenge der Grundgesamtheit, von der Daten vorliegen.
> - Gelingt es, Daten von **allen** Einheiten der Grundgesamtheit zu erheben, spricht man von einer **Vollerhebung** (oder *Totalerhebung*). In der Praxis ist diese meist zu teuer, zu zeitaufwendig oder prinzipiell unmöglich.

Während die Grundgesamtheit bei einer Wahlumfrage (alle Wahlberechtigten in Deutschland) oder der Belegschaft eines einzelnen Unternehmens eine konkrete, endliche Menge bildet, ist sie bei laufenden Prozessen häufig ein **hypothetisches Modell**. Soll etwa der mittlere Wirkungsgrad von Solarmodulen einer Produktionsstraße beurteilt werden, umfasst die Grundgesamtheit alle Exemplare, die diese Anlage hergestellt hat, herstellen wird oder herstellen könnte. Eine Vollerhebung ist in solchen Fällen schon logisch ausgeschlossen.

An Grundgesamtheit und Stichprobe lässt sich die klassische Zweiteilung der Statistik festmachen:

- Die **Deskriptive Statistik** umfasst alle Methoden, die ausschließlich die Daten der vorliegenden **Stichprobe** zusammenfassend beschreiben (Kennzahlen wie Mittelwert und Standardabweichung, Tabellen, Graphiken).
- Die **Induktive Statistik** umfasst alle Methoden, die Stichprobendaten nutzen, um Aussagen über die **Grundgesamtheit** zu treffen — also Parameter zu schätzen, Hypothesen zu testen, Zusammenhänge zu erklären oder Vorhersagen zu erstellen.

Eng damit verknüpft ist die Unterscheidung zwischen **Parametern** und **statistischen Kennzahlen**:

```mermaid
flowchart LR
    POP["Grundgesamtheit (Population)<br/>alle statistischen Einheiten<br/>unbekannte Parameter (z. B. μ, σ²)"] -->|"Stichprobenziehung<br/>(Datengewinnung)"| SMP["Stichprobe (Sample)<br/>untersuchte Teilmenge<br/>Datengrundlage"]
    SMP -->|"deskriptiv<br/>(beschreiben)"| STAT["Statistische Kennzahlen (Statistics)<br/>z. B. Mittelwert x̄, Median,<br/>Standardabweichung, Spannweite"]
    STAT -->|"induktiv<br/>(Statistische Inferenz)"| POP
```

- **Parameter** charakterisieren die **Grundgesamtheit** (etwa der wahre Erwartungswert $\mu$ oder die Varianz $\sigma^2$). Während die Wahrscheinlichkeitstheorie Parameter als bekannt voraussetzt, sind sie in der Statistik typischerweise unbekannt.
- **Statistische Kennzahlen** (*Statistics*) werden direkt aus den Werten einer **Stichprobe** berechnet (etwa der Stichprobenmittelwert $\bar{x}$, der Median oder die Spannweite).

Beträgt beispielsweise die mittlere Körpergröße aller Deutschen $\mu = 178\,\text{cm}$, so ist $\mu$ ein Parameter der Grundgesamtheit. Berechnet man aus einer Stichprobe von $50$ Personen den Mittelwert $\bar{x} = 175{,}5\,\text{cm}$, so handelt es sich um eine statistische Kennzahl. Beschreibt man mit $\bar{x} = 175{,}5\,\text{cm}$ lediglich diese $50$ Personen, befindet man sich in der Deskriptiven Statistik; nutzt man denselben Wert als Schätzer für das unbekannte $\mu$, handelt es sich um Induktive Statistik.

> [!question]- Ein Lehrstuhl wertet die Klausurergebnisse aller $342$ Teilnehmenden des aktuellen Semesters aus, um die Notenverteilung dieser Klausur zu beschreiben. Ein Automobilhersteller testet $40$ Bauteile aus einer laufenden Fertigungslinie, um die mittlere Lebensdauer des Bauteils zu beurteilen. Worin unterscheiden sich beide Fälle hinsichtlich Grundgesamtheit, Vollerhebung und der Rolle von Deskriptiver bzw. Induktiver Statistik?
> Im ersten Fall bilden die $342$ Klausurteilnehmenden selbst die vollständige, konkret gegebene **Grundgesamtheit**; es liegt eine **Vollerhebung** vor, und die Beschreibung ihrer Notenverteilung ist reine **Deskriptive Statistik** (ein zufälliger Stichprobenfehler tritt hier nicht auf). Im zweiten Fall ist die Grundgesamtheit ein **hypothetisches Modell** aller Bauteile, die diese Fertigungslinie hergestellt hat, herstellen wird oder herstellen könnte. Eine Vollerhebung ist unmöglich; die $40$ getesteten Exemplare bilden eine **Stichprobe**, aus deren statistischer Kennzahl mithilfe der **Induktiven Statistik** auf den unbekannten Parameter der Grundgesamtheit geschlossen wird.

## Stichprobenfehler und systematische Fehler

Zwischen den aus einer Erhebung gewonnenen Werten und den tatsächlichen Verhältnissen in der Grundgesamtheit treten regelmäßig Abweichungen auf. Entscheidend für Diagnose und Gegenmaßnahmen ist die Trennung zweier grundverschiedener Fehlerarten:

| Eigenschaft | Zufälliger Stichprobenfehler | Systematischer Fehler (Bias) |
| :--- | :--- | :--- |
| **Ursache** | Untersuchung nur einer Teilmenge statt der gesamten Grundgesamtheit | Mängel in Planung, Auswahl oder Messung (unabhängig von der Stichprobenziehung) |
| **Auftreten bei Vollerhebung** | Nein (fällt bei Vollerhebung weg) | Ja (kann auch bei Vollerhebungen auftreten) |
| **Wirkung größerer Stichprobe** | Schrumpft mit wachsendem Stichprobenumfang | Bleibt unverändert bestehen |
| **Umgang in der Statistik** | Unvermeidbar, aber über Statistische Inferenz quantifizierbar | Nur durch sorgfältiges Studiendesign und saubere Erhebung minimierbar |

Der **zufällige Stichprobenfehler** spiegelt die natürliche Streuung wider, die entsteht, wenn verschiedene Zufallsstichproben aus derselben Grundgesamtheit gezogen werden — zwei Stichproben von je $100$ Personen liefern beispielsweise leicht unterschiedliche mittlere Körpergewichte. Ein **[[data-collection-and-cleaning#Typische Verzerrungen bei der Datenerhebung (Bias)|systematischer Fehler (Bias)]]** verzerrt das Bild der Grundgesamtheit hingegen gerichtet: Eine durchgehend um $1{,}5\,\text{kg}$ zu hoch anzeigende Waage, eine nur auf einer Technik-Website verlinkte Online-Umfrage oder gezielte Antwortverweigerungen bei sehr hohen Einkommen führen zu verzerrten Ergebnissen, die sich durch bloßes Erhöhen der Befragtenzahl nicht beheben lassen.

> [!example]- Fallstudie Fitnessstudio (Aufgabenblatt 01)
> Ein Fitnessstudio-Betreiber mit bundesweit $120$ Filialen wählt zufällig $15$ Filialen aus und befragt dort jeweils $40$ zufällig ausgewählte Mitglieder ($600$ Befragte) zur Zufriedenheit auf einer Skala von $1$ bis $5$.
>
> - **Grundgesamtheit und Stichprobe:** Die Grundgesamtheit sind alle Mitglieder in sämtlichen $120$ Filialen; die Stichprobe besteht aus den $600$ befragten Mitgliedern.
> - **Kennzahl vs. Inferenz:** Der berechnete Stichprobenmittelwert von $3{,}8$ ist eine **statistische Kennzahl**. Die Aussage „Die mittlere Zufriedenheit unserer Mitglieder liegt bundesweit bei etwa $3{,}8$“ schließt von den $600$ Befragten auf alle Mitglieder und gehört damit zur **Induktiven Statistik**.
> - **Systematischer Fehler:** Ehemalige Mitglieder, die wegen Unzufriedenheit bereits gekündigt haben, können in den Studios nicht mehr befragt werden. Dadurch entsteht ein **systematischer Fehler (Bias)** nach oben, der sich auch durch eine größere Stichprobe aktueller Mitglieder nicht beseitigen lässt.

> [!question]- Eine Online-Umfrage zur allgemeinen Internetnutzung wird ausschließlich auf einer Technik-News-Website verlinkt und erreicht $500$ Antworten. Ein Projektteam schlägt vor, die Laufzeit zu verlängern, bis $50\,000$ Antworten vorliegen, um das Ergebnis „zuverlässiger“ zu machen. Was verbessert sich dadurch — und welches Problem bleibt vollständig ungelöst?
> Durch die hundertfach größere Stichprobe schrumpft allein der **zufällige Stichprobenfehler**: Der Schätzwert für die Leserinnen und Leser dieser Technik-Website wird deutlich präziser (engere Streuung bzw. kleineres Konfidenzintervall). Der **systematische Fehler (Bias)** durch die selektive Rekrutierung überwiegend jüngerer, technikaffiner Personen bleibt jedoch in voller Höhe bestehen. Das Team schätzt am Ende mit hoher statistischer Präzision den falschen Wert für die Allgemeinbevölkerung — ein klassischer Fall von *GIGO* in der *Design*- und *Collect*-Phase.

## Merkmale und Skalenniveaus

Jede statistische Einheit besitzt Eigenschaften: Schrauben haben Länge und Durchmesser, Personen haben Körpergröße, Gewicht und Geschlecht. Werden solche Eigenschaften für eine Stichprobe erfasst, entsteht ein Datensatz.

> [!info] Variable (Merkmal) und Merkmalsausprägung (Stufe)
> Eine messbare Eigenschaft einer statistischen Einheit aus der Grundgesamtheit heißt **Variable** (oder **Merkmal**). Die konkreten Werte, die eine Variable annehmen kann, werden als **Merkmalsausprägungen** (oder **Stufen**) bezeichnet.

Je nachdem, welche Struktur die Merkmalsausprägungen besitzen — und welche mathematischen Aussagen mit ihnen inhaltlich sinnvoll sind —, werden Variablen in **qualitative (kategoriale)** und **quantitative (metrische)** Skalen unterteilt.

```mermaid
flowchart TD
    V["Variable / Merkmal<br/>messbare Eigenschaft"] --> Q1["Qualitativ / Kategorial"]
    V --> Q2["Quantitativ / Metrisch"]
    Q1 --> NOM["Nominalskala<br/>ungeordnete Kategorien<br/>z. B. Geschlecht, Nationalität, Blutgruppe"]
    Q1 --> ORD["Ordinalskala<br/>geordnete Kategorien<br/>z. B. Schulnoten, Schweregrad, Likert-Skala"]
    Q2 --> DIS["Diskret<br/>abzählbare Werte (z. B. ℕ)<br/>z. B. Anzahl Unfälle, Alter in Jahren"]
    Q2 --> STE["Stetig<br/>beliebige reelle Werte<br/>z. B. Körpergröße, Gewicht, Temperatur"]
```

- **Nominale Variablen** besitzen eine endliche, **ungeordnete** Menge von Ausprägungen (etwa Geschlecht, Nationalität, Religionszugehörigkeit, Führerscheinbesitz, Automarke oder Blutgruppe). Sie dienen ausschließlich der Klassenzuordnung. Werden Kategorien numerisch kodiert (etwa `1` = Belgier, `2` = Franzose, `3` = Deutscher), implizieren diese Zahlen weder eine Reihenfolge noch eine Mengenangabe — jede arithmetische Operation wie ein Mittelwert ist inhaltlich sinnlos.
- **Ordinale Variablen** besitzen endlich viele Stufen mit einer **natürlichen Rangordnung** (etwa Schulnoten von $1$ bis $6$, Schweregrad einer Erkrankung *leicht / mittelschwer / schwer*, Qualitätsklassen, eine fünfstufige Likert-Skala zur Zustimmung oder der höchste Bildungsabschluss *Realschule, Abitur, Bachelor, Master, Promotion*). Bei einer numerischen Kodierung (`1` bis `5`) bildet die Zahl zwar die Reihenfolge ab, jedoch sind Abstände zwischen benachbarten Stufen nicht inhaltlich gleich groß: Die kodierte Differenz $5 - 4 = 1$ zwischen Master und Promotion ist nicht dasselbe wie $2 - 1 = 1$ zwischen Realschule und Abitur. Arithmetische Operationen sind daher nur mit großer Vorsicht bzw. in der Regel nicht sinnvoll anzuwenden.
- **Quantitative Variablen** messen Zahlenwerte mit echter Mengen- und Abstandsbedeutung. Bei **stetigen** Variablen können die Ausprägungen beliebige reelle Zahlen annehmen (z. B. Körpergröße, Gewicht, Temperatur, pH-Wert, Preis). Bei **diskreten** Variablen liegen die Werte in einem abzählbaren Raum wie den natürlichen Zahlen (z. B. Anzahl Passagiere, Anzahl Unfälle auf einer Kreuzung, Anzahl Software-Fehler, Alter einer Person in vollen Jahren).

In der praktischen Datenanalyse ist die Grenze zwischen diskreten und stetigen quantitativen Variablen meist unerheblich, weil jede stetige Größe durch die begrenzte Auflösung des Messgeräts faktisch diskretisiert wird.

| Skala | Ausprägungen | Sinnvolle Aussagen | Beispiele | JMP-Symbol |
| :--- | :--- | :--- | :--- | :--- |
| **Nominal** | Endlich, ungeordnet | Gleichheit / Klassenzuordnung ($=$, $\neq$) | Geschlecht, Automarke, Kundennummer | Rote Balken |
| **Ordinal** | Endlich, geordnet | Gleichheit und Rangfolge ($<$, $>$) | Schulnoten, Likert-Skala, Turnierrang | Grüne Treppe |
| **Quantitativ (diskret)** | Abzählbare Zahlenwerte | Ordnung, Differenzen, Arithmetik | Anzahl Geschwister, Alter in Jahren | Blaues Dreieck |
| **Quantitativ (stetig)** | Beliebige reelle Zahlen | Ordnung, Differenzen, Arithmetik | Gewicht, Körpertemperatur, Füllstand ($\%$) | Blaues Dreieck |

> [!warning] Zahlenform ersetzt kein Skalenniveau
> Die Zuordnung zu einer Skala hängt **nicht** davon ab, ob eine Variable als Text oder als Zahl gespeichert ist, sondern ausschließlich davon, welche Operationen mit den Werten **inhaltlich sinnvoll** sind. Kundennummern, Filial-IDs oder Hausnummern bestehen aus Ziffern, sind aber **nominal** (ein Mittelwert aus Kundennummern hat keine Bedeutung). Ein Rang bei einem Schachturnier ist eine Zahl, aber **ordinal**, weil der Leistungsabstand zwischen Platz 1 und Platz 2 nicht derselbe sein muss wie zwischen Platz 2 und Platz 3.

> [!tip] Skalensymbole in JMP
> [[jmp-basics#Spalten-, Zeilen- und Tabelleneigenschaften|JMP]] kennzeichnet das Skalenniveau (*Modeling Type*) links neben jeder Spalte mit drei Symbolen: **rote Balken** für nominal, **grüne Treppe** für ordinal und **blaues Dreieck** für quantitativ (*Continuous*). Zwischen diskreten und stetigen quantitativen Variablen unterscheidet JMP nicht. Ein Klick auf das jeweilige Symbol erlaubt das direkte Umschalten der Skala.

> [!example]- Skalenvielfalt im Datensatz `Neurodermitis.jmp` (Beispiel 1.3.1)
> Der Beispieldatensatz aus Kapitel 1.3 enthält Daten einer Stichprobe von $10$ Patientinnen und Patienten mit Neurodermitis und vereint sämtliche Grundskalen in einer Tabelle:
>
> - **Nominal:** `Patienten-ID` (trotz numerischer Darstellung reine Kennung) und `Geschlecht`.
> - **Ordinal:** `Schweregrad` der Erkrankung, einmal unkodiert (*leicht*, *mittelschwer*, *schwer*) und einmal numerisch kodiert (`1`, `2`, `3`).
> - **Quantitativ:** Das diskrete `Alter` und das stetige `Gewicht` — beide werden in JMP mit dem blauen Dreieck (*Continuous*) geführt.

> [!question]- In einem Datensatz zu Gebrauchtwagen ist das `Baujahr` als vierstellige Zahl (z. B. `2018`, `2021`) gespeichert. Handelt es sich um eine nominale, ordinale oder quantitative Variable — und warum ist die Hausnummer einer Adresse trotz ähnlicher Ziffernform anders einzuordnen?
> Das **Baujahr** ist **quantitativ-diskret** (bei ganzzahligen Jahresangaben): Die Werte besitzen eine natürliche Reihenfolge und inhaltlich interpretierbare, gleiche Abstände — die Differenz $2021 - 2018 = 3$ Jahre bezeichnet exakt dieselbe Zeitspanne wie $2018 - 2015 = 3$ Jahre. Eine **Hausnummer** dient dagegen primär der eindeutigen Identifikation eines Gebäudes (Klassenzuordnung); weder sind Abstände zwischen Hausnummern einheitlich noch ist ihr Durchschnitt sinnvoll, weshalb sie **nominal** eingeordnet wird (allenfalls lokal entlang einer Straßenseite mit grober Lageordnung, niemals metrisch).
