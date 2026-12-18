---
course: STA_DS
topics:
  - Streuungsmaße
  - z-Standardisierung und Ausreißer
  - Formmaße (Schiefe und Wölbung)
aliases:
  - Streuungs- und Formmaße
  - Streuungsmaße
  - Formmaße
  - Dispersion and Shape
  - Varianz und Standardabweichung
  - Variationskoeffizient
  - z-Score
  - Schiefe
  - Kurtosis
  - Wölbung
sources:
  - originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf
  - originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/blatt03.pdf
  - originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/blatt04.pdf
  - originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/Studienalltag.xlsx
---

# Streuungs- und Formmaße

> [!abstract] Überblick
> [[location-and-quantiles|Lagemaße]] allein reichen nicht aus, um eine Stichprobe quantitativer Daten zu charakterisieren, da Datensätze mit identischem Mittelwert stark unterschiedlich breit oder asymmetrisch verteilt sein können. **Streuungsmaße** quantifizieren die Ausbreitung um das Zentrum (von der Spannweite über IQR und Standardabweichung bis zum einheitenlosen Variationskoeffizienten), während die **z-Standardisierung** Abstände maßstabsunabhängig in Standardabweichungen ausdrückt. Darauf aufbauend beschreiben **Formmaße** die geometrische Gestalt einer Verteilung: die **Schiefe** misst Asymmetrie, die **Wölbung (Kurtosis)** das Gewicht der Ränder (*Tails*) und damit die Neigung zu Extremwerten oder Mischverteilungen.

## Streuungsmaße für quantitative Merkmale

Zwei Datensätze können denselben Mittelwert oder Median besitzen und dennoch völlig unterschiedlich um dieses Zentrum streuen. Die folgenden Streuungsmaße setzen voraus, dass ein [[statistics-basics-and-scales#Merkmale und Skalenniveaus|quantitatives (metrisches) Merkmal]] $X$ vorliegt.

### Spannweite, Interquartilabstand und mittlere absolute Abweichung

Das einfachste Streuungsmaß ist die **Spannweite** (*Range*). Sie wurde bereits in den 1930er Jahren in Regelkarten zur Überwachung von Produktionsprozessen eingesetzt, stützt sich jedoch ausschließlich auf die beiden Extremwerte und reagiert entsprechend empfindlich auf Ausreißer.

Robuster ist der **Interquartilabstand** (*Interquartile Range*, IQR), der die Breite jenes Intervalls misst, in dem die mittleren $50\,\%$ der Daten liegen. Dabei ist zu beachten, dass es bei schiefen Verteilungen an anderer Stelle der Verteilung durchaus kürzere Intervalle geben kann, die ebenfalls $50\,\%$ der Beobachtungen erfassen.

Möchte man sämtliche Beobachtungen einbeziehen, ohne Abweichungen zu quadrieren, mittelt man die Beträge der Abweichungen vom Median oder vom Mittelwert und erhält die **mittlere absolute Abweichung** (*Mean Absolute Deviation*, MAD). Weil die Summe der absoluten Abweichungen um den Median minimal ist, fällt die MAD um den Median stets kleiner oder gleich der MAD um jeden anderen Referenzwert aus.

> [!info] Definitionen: Spannweite, IQR und MAD
> Für eine quantitative Stichprobe $x_1, \dots, x_n$ mit Median $x_{\text{med}}$, Mittelwert $\bar{x}$ sowie erstem und drittem Quartil $Q_1 = c_{0{,}25}$ und $Q_3 = c_{0{,}75}$ gilt:
>
> - **Spannweite:** $R = x_{\max} - x_{\min}$
> - **Interquartilabstand:** $Q = \text{IQR} = Q_3 - Q_1 = c_{0{,}75} - c_{0{,}25}$
> - **Mittlere absolute Abweichung (MAD)** um den Median bzw. um den Mittelwert:
>   $$\text{MAD}_{\text{med}} = \frac{1}{n} \sum_{i=1}^n |x_i - x_{\text{med}}| \;\le\; \text{MAD}_{\bar{x}} = \frac{1}{n} \sum_{i=1}^n |x_i - \bar{x}|$$

> [!warning] Begriffsverwechslung in JMP bei „MAD“
> Die in JMP unter den *Summary Statistics* angezeigte Kennzahl **Median Absolute Deviation** ist **nicht** die mittlere absolute Abweichung (*Mean Absolute Deviation*) aus dem Lehrbuch, sondern der **Median** der absoluten Abweichungen vom Median. Beim Vergleich von Handrechnungen und JMP-Ausgaben müssen beide Definitionen sauber auseinandergehalten werden.

### Varianz und Standardabweichung

Um Vorzeichenwechsel positiver und negativer Abweichungen vom Mittelwert zu verhindern und gleichzeitig gut handhabbare algebraische Eigenschaften zu erhalten, werden die Abweichungen $(x_i - \bar{x})$ quadriert und gemittelt. Das Ergebnis ist die **Stichprobenvarianz** $s^2$; ihre Quadratwurzel ist die **Standardabweichung** $s$.

> [!info] Stichprobenvarianz und Standardabweichung
> Für eine Stichprobe $x_1, \dots, x_n$ mit Mittelwert $\bar{x}$ ist die **Stichprobenvarianz** definiert als
> $$s^2 = \frac{1}{n - 1} \sum_{i=1}^n (x_i - \bar{x})^2 = \frac{1}{n - 1} \left( \sum_{i=1}^n x_i^2 - n \bar{x}^2 \right).$$
> Die **Standardabweichung** ist die positive Quadratwurzel daraus:
> $$s = \sqrt{s^2} = \sqrt{\frac{1}{n - 1} \sum_{i=1}^n (x_i - \bar{x})^2}.$$
>
> Dabei gibt der Nenner $n - 1$ die Anzahl der **Freiheitsgrade** an. Die Division durch $n - 1$ statt durch $n$ sorgt dafür, dass $s^2$ eine sogenannte *erwartungstreue* Schätzung der Populationsvarianz liefert (mit wachsendem Stichprobenumfang $n$ verliert dieser Unterschied an Gewicht).

Die zweite Darstellung (Verschiebungssatz) vereinfacht Handrechnungen, da nicht jede einzelne Differenz $(x_i - \bar{x})$ gebildet werden muss. Für Varianz und Standardabweichung gelten drei zentrale Eigenschaften:

1. **Nichtnegativität:** Es gilt stets $s^2 \ge 0$ und $s \ge 0$. Gleichheit $s^2 = s = 0$ tritt genau dann ein, wenn alle Beobachtungen der Stichprobe identisch sind.
2. **Maßeinheit:** Die Varianz trägt das Quadrat der ursprünglichen Einheit (bei Zeiten in Sekunden also $\text{s}^2$), was die direkte inhaltliche Deutung erschwert. Die Standardabweichung stellt wieder die Originaleinheit (Sekunden) her.
3. **Spezialfall $n = 2$:** Besteht eine Stichprobe aus genau zwei Werten $x_1$ und $x_2$, hängt die Standardabweichung direkt mit der Spannweite zusammen:
   $$s = \frac{R}{\sqrt{2}} = \frac{|x_1 - x_2|}{\sqrt{2}}.$$

### Lineare Transformation und Variationskoeffizient

Werden Messwerte in eine andere Einheit umgerechnet oder um einen konstanten Betrag verschoben, verändert sich ihre Streuung nach einer klaren Regel. Entsteht eine neue Variable $y$ aus $x$ durch eine [[location-and-quantiles#Schichtenbildung und lineare Transformationen|lineare Transformation]] $y = a x + b$, verschiebt die Konstante $b$ lediglich alle Datenpunkte gemeinsam, ohne ihre Abstände zueinander zu verändern. Nur der Skalierungsfaktor $a$ beeinflusst die Streuung:

$$s_y^2 = a^2 \, s_x^2 \qquad \text{und damit} \qquad s_y = |a| \cdot s_x.$$

Gerade diese Verschiebungsinvarianz zeigt jedoch eine Grenze der Standardabweichung. Betrachtet man die beiden Stichproben $15, 20, 20, 30, 35, 35, 40, 45$ ($\bar{x} = 30$) und $1015, 1020, 1020, 1030, 1035, 1035, 1040, 1045$ ($\bar{x} = 1030$), so entsteht die zweite durch Addition von $1000$ zu jedem Wert. Beide Stichproben haben exakt dieselbe Standardabweichung $s = 10{,}69$, doch gemessen an der Größenordnung der Werte streut die zweite Stichprobe relativ gesehen deutlich weniger.

Um Streuungen relativ zum Niveau der Daten — oder zwischen Datensätzen in unterschiedlichen Einheiten wie Zentimetern und Zoll — vergleichbar zu machen, setzt der **Variationskoeffizient** (*Coefficient of Variation*, CV) die Standardabweichung ins Verhältnis zum Mittelwert:

$$\text{CV} = \frac{s}{\bar{x}}.$$

Der Variationskoeffizient ist einheitenlos und wird häufig als Prozentzahl angegeben. Für die beiden obigen Stichproben ergeben sich $\text{CV}_1 = 35{,}63\,\%$ gegenüber $\text{CV}_2 = 1{,}04\,\%$, was den relativen Unterschied klar sichtbar macht.

> [!warning] Grenze des Variationskoeffizienten
> Liegt der Mittelwert $\bar{x}$ nahe bei $0$ (oder kommen negative und positive Werte gemischt vor), wird der Variationskoeffizient unzuverlässig, weil durch eine sehr kleine Zahl dividiert wird.

| Kennzahl | Formel | Einheit | Robust gegen Ausreißer | Typischer Einsatz |
| :--- | :--- | :--- | :--- | :--- |
| Spannweite $R$ | $x_{\max} - x_{\min}$ | Original | Nein | Schneller Überblick, einfache Regelkarten |
| Interquartilabstand $\text{IQR}$ | $Q_3 - Q_1$ | Original | Ja | Schiefe Verteilungen, Boxplot, Tukey-Grenzen |
| Mittlere abs. Abweichung $\text{MAD}$ | $\frac{1}{n}\sum \|x_i - x_{\text{med}}\|$ | Original | Moderat | Lineare Abweichung ohne Quadrierung |
| Standardabweichung $s$ | $\sqrt{\frac{1}{n-1}\sum (x_i - \bar{x})^2}$ | Original | Nein | Symmetrische Verteilungen, z-Scores, Inferenz |
| Variationskoeffizient $\text{CV}$ | $s / \bar{x}$ | Keine ($\%$) | Nein | Vergleich verschiedener Niveaus oder Einheiten |

## z-Standardisierung und Ausreißer-Kriterium

Will man Werte aus unterschiedlichen Kontexten vergleichen — etwa Klausurergebnisse in zwei Fächern mit verschiedenem Mittelwert und verschiedener Streuung — oder die Lage eines einzelnen Werts innerhalb seiner Verteilung einordnen, rechnet man die Beobachtungen in **z-Scores** um.

> [!info] z-Standardisierung und z-Score-Kriterium
> Für eine Stichprobe $x_1, \dots, x_n$ mit Mittelwert $\bar{x}$ und Standardabweichung $s > 0$ ist der **z-Score** (oder *z-Wert*) der $i$-ten Beobachtung definiert als
> $$z_i = \frac{x_i - \bar{x}}{s}.$$
>
> Die standardisierten Werte $z_1, \dots, z_n$ sind einheitenlos, haben stets den **Mittelwert $0$** und die **Standardabweichung $1$**. Das Vorzeichen zeigt an, ob eine Beobachtung oberhalb ($z_i > 0$) oder unterhalb ($z_i < 0$) des Mittelwerts liegt; der Betrag misst den Abstand in Einheiten der Standardabweichung.
>
> Nach dem **z-Score-Kriterium für Ausreißer** gilt:
> - $|z_i| > 2$: **unüblicher Wert** (potentieller Ausreißer)
> - $|z_i| > 3$: **extremer Ausreißer**

Die Schwelle $|z_i| > 3$ (äquivalent zu $|x_i - \bar{x}| > 3s$) geht auf die Drei-Sigma-Regel für annähernd symmetrische, glockenförmige Verteilungen zurück: Bei einer Normalverteilung tritt eine Abweichung von mehr als drei Standardabweichungen rein zufällig in weniger als $0{,}3\,\%$ der Fälle auf.

Dass die $z$-Scores immer $\bar{z} = 0$ und $s_z = 1$ besitzen, folgt unmittelbar aus den Regeln für lineare Transformationen, denn $z_i = \frac{1}{s} x_i - \frac{\bar{x}}{s}$ entspricht $a = \frac{1}{s}$ und $b = -\frac{\bar{x}}{s}$.

> [!warning] Selbstkaschierung beim z-Score-Kriterium
> Da sowohl $\bar{x}$ als auch $s$ empfindlich auf Ausreißer reagieren, kann ein einzelner extremer Wert den Mittelwert stark in seine Richtung ziehen und zugleich die Standardabweichung vervielfachen. Dadurch verkleinert der Ausreißer seinen eigenen z-Score und „kaschiert“ sich selbst. Bei Verdacht auf Extremwerte sollte daher stets auch das robuste [[location-and-quantiles#Interquartilsabstand und Ausreißerkriterium nach Tukey|Tukey-Kriterium]] (über Quartile und IQR) herangezogen werden.

> [!example]- Ausreißer-Identifikation und Selbstkaschierung (Buch Beispiel 2.3.1)
> Betrachtet werden die Jahresgehälter (in Tausend Euro) von $n = 11$ Beschäftigten einer Abteilung:
> $$28,\; 30,\; 31,\; 32,\; 34,\; 35,\; 37,\; 39,\; 41,\; 42,\; 110.$$
> Für die gesamte Stichprobe ergeben sich $\bar{x} \approx 41{,}73$ und $s \approx 23{,}09$. Damit erhält der Extremwert $x_{(11)} = 110$ den z-Score:
> $$z_{(11)} = \frac{110 - 41{,}73}{23{,}09} \approx 2{,}96.$$
> Wegen $|z_{(11)}| = 2{,}96 > 2$ stuft das Kriterium den Wert zwar als unüblich ein, doch er bleibt knapp unter der Grenze von $3$ für extreme Ausreißer — obwohl $110$ fast dreimal so hoch ist wie der zweithöchste Wert ($42$). Ursache ist der Verzerrungseffekt: Ohne den Ausreißer lägen $\bar{x} \approx 34{,}9$ und $s \approx 4{,}77$; der einzelne Extremwert verfünffacht $s$ und drückt damit seinen eigenen z-Score unter $3$.

## Formmaße: Schiefe (Skewness)

Während Lagemaße das Zentrum und Streuungsmaße die Breite erfassen, beschreiben **Formmaße** die geometrische Gestalt einer Verteilung. Die erste Leitfrage lautet, ob eine Verteilung symmetrisch aufgebaut ist oder sich zu einer Seite neigt.

### Lageregeln und Pearson-Schiefe

Bei einer metrischen, eingipfeligen (*unimodalen*) Verteilung liefert bereits die relative Lage von arithmetischem Mittel, Median und Modus einen direkten Hinweis auf die Schiefe. Extreme Werte in einem langen Auslauf (*Tail*) ziehen das ausreißerempfindliche arithmetische Mittel am stärksten zu sich, während der Median weniger stark und der Modus als Häufigkeitsgipfel gar nicht mitgezogen wird.

![[assets/sta-ds-dispersion-and-shape-skewness.svg]]

Daraus folgen die drei **Lageregeln für unimodale Verteilungen**:

- **Symmetrische Verteilung:** $\bar{x} \approx x_{\text{med}} \approx x_{\text{mod}}$
- **Rechtsschiefe (linkssteile) Verteilung:** $\bar{x} > x_{\text{med}} > x_{\text{mod}}$ (langer Auslauf nach rechts)
- **Linksschiefe (rechtssteile) Verteilung:** $\bar{x} < x_{\text{med}} < x_{\text{mod}}$ (langer Auslauf nach links)

Als einfache visuelle Merkhilfe zeigt der lange Rand (*Tail*) bei negativer Schiefe nach links in den negativen Bereich der $x$-Achse und bei positiver Schiefe nach rechts.

Aus dem standardisierten Abstand zwischen Mittelwert und Median ergibt sich die **Pearson-Schiefe** $S_P$ als schnelle Faustformel:

$$S_P = \frac{3(\bar{x} - x_{\text{med}})}{s}.$$

Sie nimmt bei symmetrischen Verteilungen Werte nahe $0$ an, ist bei rechtsschiefen Verteilungen positiv ($S_P > 0$) und bei linksschiefen negativ ($S_P < 0$).

### Schiefe nach Fisher

Um Asymmetrie präziser als über die bloße Differenz von Mittelwert und Median zu quantifizieren, nutzt die **Schiefe nach Fisher** die dritte Potenz der $z$-Scores. Ungerade Potenzen bewahren das Vorzeichen von $(x_i - \bar{x})$: Bei symmetrischen Verteilungen heben sich positive und negative Terme gegenseitig auf, während weit entfernte Werte auf einer Seite durch die dritte Potenz stark ins Gewicht fallen.

> [!info] Schiefe nach Fisher ($S_F$)
> Für eine Stichprobe vom Umfang $n \ge 3$ mit Mittelwert $\bar{x}$ und Standardabweichung $s$ ist die **Schiefe nach Fisher** definiert als
> $$S_F = \frac{n}{(n - 1)(n - 2)} \sum_{i=1}^n z_i^3 = \frac{n}{(n - 1)(n - 2)} \sum_{i=1}^n \left(\frac{x_i - \bar{x}}{s}\right)^3.$$
>
> - $S_F = 0$: Die Verteilung ist symmetrisch.
> - $S_F > 0$: Die Verteilung ist **rechtsschief (linkssteil)** — der rechte Rand ist länger.
> - $S_F < 0$: Die Verteilung ist **linksschief (rechtssteil)** — der linke Rand ist länger.

> [!example]- Rechtsschiefe in Praxisdaten: Einkommen und COVID-19-Inkubationszeit (Buch Beispiele 2.4.1 & 2.4.3)
> **Einkommensverteilung:** Volkswirtschaftliche Einkommen sind stark rechtsschief, da viele Haushalte geringe bis mittlere Einkommen erzielen und wenige Spitzenverdiener den Mittelwert nach oben ziehen. In Deutschland lag 2024 das arithmetische Mittel bei $50.250\,\text{€}$ brutto pro Jahr, der Median jedoch bei $43.750\,\text{€}$ ($6.500\,\text{€}$ niedriger). In Debatten betonen Arbeitnehmervertreter häufig den Median (die Hälfte verdient weniger), während Arbeitgeber- oder Regierungsvertreter eher den Mittelwert zitieren — beide Angaben sind statistisch korrekt, beleuchten aber unterschiedliche Aspekte derselben schiefen Verteilung.
>
> **Inkubationszeiten (`Covid.jmp`):** Bei $n = 250$ Patientinnen und Patienten betrug die mittlere Inkubationszeit $\bar{x} = 7{,}34$ Tage bei einem Median von $x_{\text{med}} = 6{,}80$ Tagen und einer Fisher-Schiefe von $S_F = 0{,}73$. Weil sich der Großteil der Fälle im linken Bereich konzentriert und das $90\,\%$-Quantil bei $c_{0{,}90} \approx 14{,}2$ Tagen lag, genügte in der Praxis eine 14-tägige Quarantäne, um rund $90\,\%$ der Infektionsketten zu unterbrechen.

## Formmaße: Wölbung (Kurtosis)

Die zweite Leitfrage der Formanalyse richtet sich auf die Ränder (*Tails*) einer Verteilung: Treten weit vom Zentrum entfernte Werte häufiger oder seltener auf als bei einer Normalverteilung?

Hierfür werden die $z$-Scores in die **vierte Potenz** erhoben. Durch den geraden Exponenten werden sämtliche Vorzeichen positiv, und Beobachtungen weit außerhalb des Zentrums ($|z_i| > 2$) erhalten ein überproportional hohes Gewicht.

![[assets/sta-ds-dispersion-and-shape-kurtosis.svg]]

> [!info] Wölbung (Kurtosis $K$) einer Stichprobe
> Für eine Stichprobe vom Umfang $n \ge 4$ mit Mittelwert $\bar{x}$ und Standardabweichung $s$ ist die **Wölbung** (oder **Kurtosis**, im Lehrbuch und in JMP bereits auf die Normalverteilung zentriert) definiert als
> $$K = \frac{n(n + 1)}{(n - 1)(n - 2)(n - 3)} \sum_{i=1}^n \left(\frac{x_i - \bar{x}}{s}\right)^4 - \frac{3(n - 1)^2}{(n - 2)(n - 3)}.$$
>
> - $K = 0$: Die Stärke der Ränder entspricht einer **Normalverteilung**.
> - $K > 0$: **Schwere Ränder** (*heavy tails*) — große Abweichungen und Ausreißer treten häufiger auf als bei einer Normalverteilung.
> - $K < 0$: **Leichte / dünne Ränder** (*light tails*) — große Abweichungen treten seltener auf als bei einer Normalverteilung; die Verteilung wirkt abgeflacht.

Der Subtrahend $\frac{3(n-1)^2}{(n-2)(n-3)}$ normiert die Kennzahl so, dass eine Normalverteilung genau $K = 0$ ergibt. In der praktischen Datenanalyse dient eine stark positive Kurtosis als Hinweis auf ausgeprägte Ausreißer oder Extremereignisse, während eine deutlich negative Kurtosis häufig ein Alarmsignal für eine **Mischverteilung** oder einen **driftenden Prozess** darstellt.

> [!example]- Schwere vs. leichte Ränder: `Kevlar.jmp` und `ProductionQuality.jmp` (Buch Beispiele 2.3.2, 2.4.2, 2.4.4 & 2.4.5)
> **Schwere Ränder (`Kevlar.jmp`):** Bei $n = 10$ Stresstests zur Lebensdauer von Kevlar (in Stunden) ergibt sich eine Varianz von $s^2 = 36314{,}72\,\text{h}^2$, also $s = 190{,}56\,\text{h}$ bei $\bar{x} = 192{,}89\,\text{h}$ ($\text{CV} = 98{,}79\,\%$). Einzelne Proben überleben extrem lange (über $600\,\text{h}$). Dies führt sowohl zu starker Rechtsschiefe ($S_F = 2{,}07$) als auch zu einer stark positiven Wölbung: Mit $\sum_{i=1}^{10} z_i^4 = 40{,}7066$ folgt
> $$K = \frac{10 \cdot 11}{9 \cdot 8 \cdot 7} \cdot 40{,}7066 - \frac{3 \cdot 9^2}{8 \cdot 7} = 4{,}545.$$
>
> **Leichte Ränder durch Prozessdrift (`ProductionQuality.jmp`):** In einer automatisierten Fertigung werden stündlich $n = 5$ Bauteile geprüft. Innerhalb jeder Stunde bleibt die Streuung konstant ($\sigma = 0{,}02\,\text{mm}$), doch durch thermische Ausdehnung wandert der Mittelwert im Tagesverlauf von $50{,}00\,\text{mm}$ auf $50{,}35\,\text{mm}$. Fasst man alle $150$ Tageswerte zusammen, entsteht eine abgeflachte Mischverteilung mit $K = -1{,}168$. In der Qualitätssicherung ist eine solch negative Kurtosis Anlass, die Daten über die Zeitachse aufzuschlüsseln, um den Drift zu lokalisieren.

## Umsetzung in JMP

In JMP stehen sämtliche Streuungs- und Formmaße direkt in der Plattform `Analyze > Distribution` zur Verfügung (wie in Blatt 04 am Datensatz `Studienalltag.xlsx` geübt):

- **Kennzahlen einblenden:** Nach `Analyze > Distribution` (Variable auf `Y, Columns`) öffnet das rote Dreieck neben `Summary Statistics` den Dialog `Customize Summary Statistics`. Dort lassen sich gezielt `Variance`, `CV`, `Interquartile Range`, `Range`, `Skewness` (Fisher-Schiefe $S_F$) und `Kurtosis` ($K$) zuschalten.
- **z-Scores als [[jmp-basics#Spalten-, Zeilen- und Tabelleneigenschaften|Formelspalte]]:** Über `Cols > New Columns` → `Column Properties > Formula` lassen sich die z-Scores einer Spalte (etwa `Miete`) spaltenweit mit `(:Miete - Col Mean(:Miete)) / Col Std Dev(:Miete)` berechnen, um Werte mit $|z_i| > 2$ bzw. $|z_i| > 3$ direkt zu identifizieren.
- **Ausreißer-Sensitivität prüfen:** Markiert man eine extreme Beobachtung und schließt sie über `Rows > Exclude` aus, zeigt eine neu berechnete `Distribution`-Analyse unmittelbar, dass der Median nahezu unverändert bleibt, während Mittelwert, Standardabweichung, Schiefe und Kurtosis deutlich reagieren.

> [!tip] Fehlende Werte bei Kennzahlen in JMP
> Enthält eine Spalte fehlende Werte (wie in `Studienalltag.xlsx` die Variable `Miete`, wenn Studierende bei den Eltern wohnen), berechnet JMP alle Kennzahlen automatisch nur über die vorhandenen Beobachtungen. Ein Blick auf `N` in den `Summary Statistics` klärt sofort, wie viele Werte tatsächlich in die Berechnung eingegangen sind.

## Kontrollfragen

> [!question]- In einer Klausur mit maximal $60$ Punkten liegen der Mittelwert bei $\bar{x} = 42$ und die Standardabweichung bei $s = 8$. Wie wirken sich zwei verschiedene Eingriffe auf $\bar{x}$, $s$ und den Variationskoeffizienten $\text{CV}$ aus: (1) Umrechnung aller Punktzahlen in Prozent der Maximalpunktzahl; (2) Vergabe von $3$ pauschalen Bonuspunkten für jede Person?
> 1. **Umrechnung in Prozent ($y = \frac{100}{60} x$, also $a = \frac{5}{3}$, $b = 0$):** Sowohl der Mittelwert als auch die Standardabweichung skalieren mit demselben positiven Faktor $a$: $\bar{y} = 42 \cdot \frac{100}{60} = 70\,\%$ und $s_y = 8 \cdot \frac{100}{60} \approx 13{,}33\,\%$. Im Variationskoeffizienten kürzt sich der Faktor heraus ($\text{CV}_y = \frac{a s_x}{a \bar{x}} = \text{CV}_x \approx 19{,}05\,\%$) — reine Einheitenwechsel verändern den Variationskoeffizienten nicht.
> 2. **Pauschale Bonuspunkte ($y = x + 3$, also $a = 1$, $b = 3$):** Der Mittelwert steigt auf $\bar{y} = 45$ Punkte, während die Standardabweichung unverändert bei $s_y = 8$ Punkten bleibt. Dadurch **sinkt** der Variationskoeffizient von $\frac{8}{42} \approx 19{,}05\,\%$ auf $\frac{8}{45} \approx 17{,}78\,\%$, weil die absolute Streuung konstant bleibt, das Gesamtniveau aber steigt.

> [!question]- Warum kann ein massiver einzelner Ausreißer in einer kleinen Stichprobe vom z-Score-Kriterium ($|z_i| > 3$) übersehen werden, obwohl er im Boxplot nach dem Tukey-Kriterium eindeutig als Ausreißer erscheint?
> Das z-Score-Kriterium berechnet $z_i = (x_i - \bar{x}) / s$ mithilfe zweier nicht-robuster Kennzahlen. Ein extremer Wert zieht $\bar{x}$ in seine eigene Richtung (der Zähler $|x_i - \bar{x}|$ schrumpft) und vergrößert gleichzeitig $s$ über das Quadrat der Abweichung enorm (der Nenner wächst stark). Beide Effekte drücken $|z_i|$ nach unten — der Ausreißer kaschiert sich selbst. Das Tukey-Kriterium im [[univariate-and-bivariate-plots|Boxplot]] stützt sich dagegen auf $Q_1$, $Q_3$ und $\text{IQR}$, die von einem einzelnen Extremwert unbeeinflusst bleiben.

> [!question]- In einer Gesamtauswertung von Fertigungsmaßen über eine ganze Schicht ergibt sich eine Kurtosis von $K = -1{,}2$ bei nahezu symmetrischem Histogramm. Warum wäre der Schluss „die Maschine arbeitet besonders präzise und ohne Ausreißer“ voreilig, und welcher Diagnoseschritt ist stattdessen geboten?
> Eine deutlich negative Kurtosis ($K < 0$, dünne Ränder, abgeflachtes Plateau) entsteht in der Praxis oft nicht durch besonders enge Streuung, sondern durch eine **Mischverteilung** — etwa wenn der Prozessmittelwert über die Zeit langsam abdriftet (thermische Ausdehnung) oder zwei verschiedene Maschinen bzw. Chargen mit unterschiedlichen Mittelwerten zusammengeworfen wurden. Der gebotene nächste Schritt ist daher das Aufschlüsseln der Daten nach Zeitachse oder Gruppierungsvariable, um einen verborgenen Drift oder Teilgruppen sichtbar zu machen.
