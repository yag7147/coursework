---
course: STA_DS
topics:
  - Erste Schritte mit JMP
  - Datentabellen und Reports
aliases:
  - Erste Schritte mit JMP
  - JMP Grundlagen
  - JMP Basics
  - Dynamic Linking
sources:
  - originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf
  - originals/sem1/STA_DS/Woche 1： JMP kennenlernen/IntroJMP_THI_Oct26.jrn
  - originals/sem1/STA_DS/Woche 1： JMP kennenlernen/StaPra_Blatt01.pdf
  - originals/sem1/STA_DS/Woche 1： JMP kennenlernen/Fitness.jmp
  - originals/sem1/STA_DS/Woche 1： JMP kennenlernen/NeurodermitisDataExcel.xlsx
  - originals/sem1/STA_DS/Woche 1： JMP kennenlernen/JMP lernen - Videos und One-Page Guides.md
---

# Erste Schritte mit JMP

> [!abstract] Überblick
> JMP ist eine interaktive Statistik-Software, in der Datentabellen, Graphiken und statistische Berichte direkt miteinander verknüpft sind. Statt Analysen komplett im Voraus zu konfigurieren, startet man mit einer Basisanalyse und erweitert den Bericht schrittweise über sogenannte Hotspots (rote Dreiecke). Alle Arbeitsschritte lassen sich als Skript direkt in der Datentabelle speichern und reproduzieren.

## Arbeitsweise und Grundprinzipien in JMP

Wer klassische Tabellenkalkulationen gewohnt ist, stößt bei statistischen Auswertungen schnell an Grenzen: Diagramme sind statisch, Formeln verteilen sich über einzelne Zellen, und die Nachvollziehbarkeit geht bei mehreren Zwischenschritten verloren. JMP organisiert die Arbeit stattdessen entlang einer klaren Trennung zwischen **Datentabelle**, **Dialogfenster** und **Report**.

```mermaid
flowchart LR
    HW["Home Window<br/>Dateien & Fenster verwalten"] --> DT["Datentabelle<br/>Zeilen · Spalten · Tabellen"]
    DT --> DLG["Analyze / Graph<br/>Dialogfenster"]
    DLG --> REP["Report<br/>Verteilungen · Kennzahlen · Plots"]
    REP -->|"Hotspots (rote Dreiecke)<br/>sequentiell erweitern"| REP
    REP <-->|"Dynamic Linking<br/>Auswahl synchronisiert"| DT
    REP -->|"Save Script to Data Table"| DT
```

Fünf Grundprinzipien prägen den Umgang mit der Software:

1. **Navigation über das Home Window:** Alle geöffneten Tabellen, Berichte und Journale werden zentral im Home Window verwaltet.
2. **Sequentielles Arbeiten:** Jeder Report zeigt zunächst nur eine kompakte Standardausgabe. Weitere Kennzahlen, Anpassungslinien oder Tests werden erst bei Bedarf über die **Hotspots** (rote Dreiecke neben Überschriften) hinzugefügt. Dauerhafte Voreinstellungen lassen sich über `Preferences` (`Strg + K`) festlegen.
3. **Drei Objektebenen:** Operationen beziehen sich stets auf **Zeilen** (`Rows`-Menü), **Spalten** (`Cols`-Menü und `Column Info`) oder **ganze Tabellen** (`Tables`-Menü für `Subset`, `Summary`, `Join`, `Split`, `Update`).
4. **Dynamic Linking:** Datentabelle und alle daraus erzeugten Reports bleiben live verbunden. Markiert man einen Ausreißer in einem Histogramm oder Streudiagramm, wird die zugehörige Beobachtung gleichzeitig in der Datentabelle und in jedem anderen offenen Plot hervorgehoben.
5. **Skriptfähigkeit:** Jede Analyse und Graphik lässt sich als Skript in der Datentabelle ablegen (`Save Script > To Data Table`) oder in einem Journal bündeln, sodass Ergebnisse ohne manuelles Nachklicken reproduzierbar bleiben.

> [!tip] Effiziente Bedienung über Hotspots
> Über `Alt + Klick` auf ein rotes Dreieck lassen sich mehrere Optionen gleichzeitig auswählen, statt das Menü mehrfach zu öffnen. Mit `Strg + Klick` auf ein rotes Dreieck wird eine gewählte Option per **Broadcast** auf alle gleichartigen Teilberichte im selben Fenster übertragen (etwa bei mehreren Variablen in `Distribution`).

## Die zehn Arbeitsschritte im Überblick

Im begleitenden Lehrbuch (Abschnitt 1.1) wird der grundlegende Arbeitsablauf in JMP in zehn Schritte gegliedert:

| Bereich | Arbeitsschritte in JMP | Typische Menüs / Werkzeuge |
| :--- | :--- | :--- |
| Vorbereitung | 1. In JMP navigieren<br/>2. Daten importieren und erzeugen | `Home Window`, `File > Open` (Excel, Text, `.jmp`) |
| Strukturierung | 3. Spalten- und Zeileneigenschaften zuordnen<br/>4. Formeln erstellen | `Cols > Column Info`, `Rows > Color or Mark by Column`, `Formula Editor`, `Cols > Recode` |
| Interaktion | 5. Sequentiell arbeiten<br/>6. Dynamic Linking verwenden | Rote Dreiecke (Hotspots), `Local Data Filter`, `Select Matching Cells` |
| Auswertung | 7. Verteilungen analysieren<br/>8. Statistische Kennzahlen berechnen<br/>9. Graphiken erstellen | `Analyze > Distribution`, `Analyze > Tabulate`, `Graph > Graph Builder` |
| Sicherung | 10. Ergebnisse speichern und exportieren | `Save Script > To Data Table`, Journal, Export (PDF, PowerPoint) |

## Spalten-, Zeilen- und Tabelleneigenschaften

Damit JMP statistische Verfahren und Diagramme sinnvoll wählt, müssen Spalten- und Zeileneigenschaften sauber gepflegt sein.

- **Spalteneigenschaften (`Cols > Column Info`):** Neben Datentyp (`Numeric`, `Character`) und [[statistics-basics-and-scales#Merkmale und Skalenniveaus|Skalenniveau]] (`Modeling Type`: *Continuous*, *Ordinal*, *Nominal*) lassen sich unter `Column Properties` unter anderem **Value Labels** (lesbare Beschriftungen für numerische Codes wie `1 = jung`, `2 = mittelalt`, `3 = alt`), **Value Order** (feste Sortierreihenfolge für ordinale Kategorien) und **Units** (Maßeinheiten) definieren. Über `Cols > Label/Unlabel` wird eine Spalte (z. B. `Name`) als Beschriftung für markierte Punkte in Diagrammen festgelegt; `Cols > Standardize Attributes` überträgt Eigenschaften auf mehrere Spalten gleichzeitig, während `Cols > Recode` uneinheitliche Kategorien im Rahmen der [[data-collection-and-cleaning#Datenbereinigung und Datenqualität (Data Pre-processing)|Datenbereinigung]] vereinheitlicht.
- **Zeileneigenschaften (`Rows`):** Einzelne Zeilen können farblich markiert (`Color`), mit Symbolen versehen (`Marker`), beschriftet (`Label`), ausgeblendet (`Hide`) oder von Berechnungen ausgeschlossen (`Exclude`) werden. Wichtig ist dabei die Reihenfolge: Sollen Eigenschaften gezielt vergeben werden, müssen die betreffenden Zeilen zuvor markiert sein (z. B. über `Rows > Row Selection > Select Where` oder `Select Matching Cells`). Für gruppenbasierte Kodierungen eignet sich `Rows > Color or Mark by Column`.
- **Neue Spalten mit dem Formula Editor:** Abgeleitete Variablen werden nicht zellenweise, sondern spaltenweit als Formel definiert (`Cols > New Columns` → `Column Properties > Formula`). Ändern sich Ausgangswerte, aktualisiert sich die Formelspalte automatisch.
- **Tabellenoperationen (`Tables`):** Ganze Datentabellen lassen sich über das `Tables`-Menü umstrukturieren oder zusammenfassen — etwa Teilmengen und Zufallsstichproben per `Subset`, Gruppenkennzahlen per `Summary` sowie das Zusammenführen, Umformen oder Aktualisieren mehrerer Tabellen per `Join`, `Split` und `Update`.

> [!warning] Lokaler Datenfilter vs. Ausschließen von Zeilen
> Ein `Local Data Filter` (über das rote Dreieck eines Reports) wirkt ausschließlich auf den jeweiligen Einzelbericht und verändert die Datentabelle nicht. Im Gegensatz dazu schließt `Rows > Exclude` die markierten Zeilen global aus **allen** nachfolgenden Analysen derselben Tabelle aus.

## Kernplattformen für Analyse und Export

Für die explorative Arbeit und die praktische Prüfung in JMP stehen drei Plattformen im Zentrum:

- **`Analyze > Distribution`:** Erzeugt für stetige Variablen [[univariate-and-bivariate-plots|Histogramme, Boxplots]], [[location-and-quantiles#Quantile und lineare Interpolation|Quantile]] und Summary Statistics, für kategoriale Variablen Balkendiagramme und Häufigkeitstabellen.
- **`Analyze > Tabulate`:** Baut interaktiv per Drag-and-Drop mehrdimensionale Kennzahlentabellen (z. B. Mittelwert und [[dispersion-and-shape#Spannweite, Interquartilabstand und mittlere absolute Abweichung|Spannweite]], aufgeteilt nach Altersklasse und Geschlecht).
- **`Graph > Graph Builder`:** Erstellt flexible Visualisierungen (Balkendiagramme, Streudiagramme mit Regressionsgerade, Mosaik-Plots) durch Ziehen von Variablen auf Achsen, Farb-, Overlay- oder Gruppierungszonen.

Zur Dokumentation werden erzeugte Berichte über `Red Triangle > Save Script > To Data Table` direkt im Tabellen-Panel (links oben) abgelegt. So genügt beim erneuten Öffnen der `.jmp`-Datei ein Klick auf das grüne Dreieck neben dem Skriptnamen, um die exakte Analyse wiederherzustellen. Alternativ lassen sich Ergebnisse in einem Journal sammeln oder direkt nach PDF bzw. PowerPoint exportieren.

> [!example]- Alterskorrigierte Laufzeit und Skriptsicherung in `Fitness.jmp`
> In Blatt 1 (`StaPra_Blatt01.pdf`) wird die Datentabelle `Fitness.jmp` schrittweise aufbereitet und ausgewertet:
>
> 1. **Umkodieren und Wertbeschriftungen:** Eine neue Spalte `Altersklasse` teilt die Personen in drei gleich große Gruppen ein, denen über `Column Properties > Value Labels` die Beschriftungen *jung*, *mittelalt* und *alt* zugeordnet werden.
> 2. **Formelspalte für die alterskorrigierte Laufzeit:** Im Formula Editor wird folgende Berechnung hinterlegt:
>    $$\text{korr Laufzeit} = \text{Laufzeit} + 0{,}1 \cdot (\text{Median}(\text{Alter}) - \text{Alter})$$
>    Hierbei wird die Abweichung des individuellen Alters vom Medianalter mit dem Faktor $0{,}1$ gewichtet. Ältere Personen ($\text{Alter} > \text{Median}(\text{Alter})$) erhalten einen negativen Korrekturterm — ihre gemessene Laufzeit wird also nach unten korrigiert, um den altersbedingten Nachteil auszugleichen. Jüngere Personen erhalten entsprechend einen Aufschlag, sodass Laufzeiten über Altersgruppen hinweg fairer vergleichbar werden.
> 3. **Visuelle Kodierung und Auswertung:** Über `Rows > Color or Mark by Column` werden Zeilen farblich nach Altersklasse und symbolisch nach Geschlecht markiert. Anschließend werden Zusammenhänge (z. B. Gewicht bzw. Laufzeit gegen Sauerstoffaufnahme mit angepasster Gerade) im Graph Builder untersucht, Kennzahlen nach Gruppen in `Tabulate` zusammengefasst und alle Reports als Skripte in `Fitness.jmp` gespeichert.

> [!question]- Zwei Analysen derselben Datentabelle wurden per `Save Script > To Data Table` gesichert: Analyse A schloss eine Altersgruppe über einen `Local Data Filter` aus, Analyse B über `Rows > Exclude`. Später werden alle Zeilenzustände zurückgesetzt (`Rows > Clear Row States`) und beide Skripte erneut gestartet. Welches Ergebnis bleibt unverändert, und warum?
> **Analyse A** liefert exakt dasselbe Ergebnis wie zuvor, weil der `Local Data Filter` direkt im gespeicherten Analyse-Skript verankert ist und unabhängig von den globalen Zeilenzuständen der Tabelle greift. **Analyse B** rechnet dagegen nun mit allen Zeilen der Tabelle, da `Rows > Exclude` eine Eigenschaft der Datentabelle und nicht des einzelnen Report-Skripts ist. In praktischen Prüfungen sollte daher beim Speichern von Skripten geprüft werden, ob ein Ergebnis auf einem lokalen Filter oder auf globalen Zeilenzuständen beruht.

> [!question]- In einer Datentabelle wurden drei Ausreißer im Histogramm angeklickt und anschließend über `Rows > Hide and Exclude` markiert. Welche Auswirkung hat dies auf ein bereits offenes Streudiagramm im Vergleich zu einer neu gestarteten `Distribution`-Analyse?
> `Hide` blendet die drei Punkte sofort auch in bereits offenen Graphiken aus (Dynamic Linking). `Exclude` hingegen wirkt sich erst auf **neu berechnete** oder manuell neu gestartete Analysen aus (bzw. bei aktiviertem `Automatic Recalc`). Bleibt ein altes Report-Fenster unverändert offen, können darin noch Kennzahlen oder Regressionsgeraden auf Basis der ursprünglichen Daten inklusive Ausreißer stehen, während eine neu geöffnete `Distribution`-Analyse die drei Zeilen ausschließt.
