---
course: STA_DS
topics:
  - Univariate Graphiken
  - Bivariate Graphiken
  - Kovarianz und Korrelation
  - Rangkorrelation nach Spearman
aliases:
  - Univariate und bivariate Graphiken
  - Univariate and Bivariate Plots
  - Korrelation und Kovarianz
  - Pearson-Korrelation
  - Spearman-Rangkorrelation
  - Variabilitätsdiagramm
  - Mosaik-Diagramm
sources:
  - originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf
  - originals/sem1/STA_DS/Woche 5： Normalverteilung und Konfidenzintervalle/blatt05.pdf
  - originals/sem1/STA_DS/Woche 4： Kapitel 3 Graphische Darstellungen/AL_Europa.jmp
  - originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchMeintrupData/Sauerstoff.jmp
---

# Univariate und bivariate Graphiken

> [!abstract] Überblick
> Die Wahl einer geeigneten graphischen Darstellung richtet sich stets nach der Anzahl der Variablen und deren [[statistics-basics-and-scales#Merkmale und Skalenniveaus|Skalenniveau]]. Bei einzelnen Merkmalen (univariat) machen Histogramme, Boxplots, Stabdiagramme, Dot Plots sowie Balken-, Pareto- und Mosaik-Diagramme Verteilungsform, Lage, Streuung und Ausreißer sichtbar. Bei zwei Merkmalen (bivariat) stehen Zusammenhänge und Gruppenvergleiche im Vordergrund — von Streudiagrammen mit Kovarianz, Pearson-$r$ und Spearman-$\rho$ über gruppierte Boxplots und Variabilitätsdiagramme bis zu Kontingenztabellen und zweidimensionalen Mosaik-Diagrammen.

## Auswahl der passenden Graphik nach Skalenniveau

Bevor Daten visualisiert werden, klärt man zwei Fragen: Wie viele Variablen werden gleichzeitig betrachtet, und welches Skalenniveau liegt vor? Die folgende Übersicht ordnet jeder Kombination die passenden Standarddarstellungen und Zusammenhangsmaße zu.

```mermaid
flowchart TD
    START["Datensatz analysieren"] --> UNI["Univariat (1 Variable)"]
    START --> BIV["Bivariat (2 Variablen)"]

    UNI --> U_STET["Stetig"]
    UNI --> U_DISK["Diskret quantitativ"]
    UNI --> U_KAT["Kategorial"]

    U_STET --> U_STET_P["Histogramm · Outlier-Boxplot<br/>Quantil-Boxplot"]
    U_DISK --> U_DISK_P["Stabdiagramm (Needle)<br/>Dot Plot"]
    U_KAT --> U_KAT_P["Balkendiagramm · Pareto-Diagramm<br/>Mosaik-Diagramm (Kreisdiagramm eingeschränkt)"]

    BIV --> B_SS["Stetig × Stetig"]
    BIV --> B_KS["Kategorial × Stetig"]
    BIV --> B_KK["Kategorial × Kategorial"]

    B_SS --> B_SS_P["Streudiagramm · Kovarianz s_XY<br/>Pearson r · Spearman ρ"]
    B_KS --> B_KS_P["Balkendiagramm (Mittelwerte)<br/>Gruppierte Boxplots · Variabilitätsdiagramm"]
    B_KK --> B_KK_P["Kontingenztabelle (Kreuztabelle)<br/>2D-Mosaik-Diagramm"]
```

## Univariate Darstellungen

### Stetige Variablen: Histogramme und Boxplots

Ein **Histogramm** teilt die Spannweite einer stetigen Stichprobe in aneinanderstoßende Intervalle (Klassen) auf. Die Fläche jedes Balkens entspricht der relativen Häufigkeit der jeweiligen Klasse; wählt man eine konstante Klassenbreite (*bin size*), so ist die Balkenhöhe direkt proportional zur relativen Häufigkeit und die Flächensumme beträgt $1$. Weil die Balken ohne Lücken nebeneinander stehen, wird der stetige Charakter des Merkmals visuell betont. Die Wahl der Klassenbreite ist dabei im Gegensatz zu kategorialen Balkendiagrammen frei wählbar und beeinflusst das Erscheinungsbild deutlich. Als praktische Faustregel liefert eine Balkenanzahl in der Größenordnung von $\sqrt{n}$ (bei Stichprobenumfang $n$) meist ein ausgewogenes Bild der Verteilung. Zeigt ein Histogramm eine stark [[dispersion-and-shape|schiefe Verteilung]], kann eine **Datentransformation** — besonders häufig der natürliche Logarithmus — die Verteilung symmetrischer und normalverteilungsähnlicher machen.

**Boxplots**, von John Tukey im Rahmen der explorativen Datenanalyse eingeführt, fassen die wichtigsten Lage- und Streuungskennzahlen kompakt zusammen. Die zentrale Box bildet den [[location-and-quantiles#Interquartilsabstand und Ausreißerkriterium nach Tukey|Interquartilabstand]] ($\text{IQR} = Q_3 - Q_1$) ab, dazwischen liegt der Median. In seiner Grundform visualisiert ein Boxplot die fünf Quantile der *5-number summary*: Minimum ($0\,\%$), $Q_1$ ($25\,\%$), Median ($50\,\%$), $Q_3$ ($75\,\%$) und Maximum ($100\,\%$). In [[jmp-basics#Kernplattformen für Analyse und Export|JMP]] unterscheidet man zwei Varianten:

- **Outlier-Boxplot (Standard in JMP):** Wendet das Tukey-Kriterium an. Beobachtungen, die mehr als $1{,}5 \cdot \text{IQR}$ unterhalb von $Q_1$ oder oberhalb von $Q_3$ liegen, werden als potenzielle Ausreißer einzeln markiert. Die Antennen (*Whisker*) enden am kleinsten bzw. größten Wert **innerhalb** dieser $1{,}5 \cdot \text{IQR}$-Spanne. Ergänzt wird der Plot oft durch eine **Mittelwertsraute** (*Mean Diamond*, Zentrum = Mittelwert, Breite = Konfidenzintervall des Mittelwerts) sowie eine rote Klammer (*shortest half*), die das kürzeste Intervall markiert, in dem $50\,\%$ der Datenpunkte liegen.
- **Quantil-Boxplot:** Verzichtet auf eine Ausreißerregel; die Antennen reichen strikt bis zum Minimum und Maximum. Zusätzlich werden das $10\,\%$- und das $90\,\%$-Quantil angedeutet, sodass insgesamt sieben Quantile sichtbar sind.

> [!example]- Zugfestigkeiten (`BreakingStrength.jmp`) und Tour-de-France-Etappen (`TourDeFrance.jmp`)
> **Histogramm und Transformation (`BreakingStrength.jmp`):** Für $n = 50$ Bündel aus 20 Wollfasern reicht die gemessene Zugfestigkeit von $3{,}16\text{ kg}$ bis $162{,}39\text{ kg}$. Aufgeteilt in 6 Klassen der Breite $28\text{ kg}$ (Bereich $0$ bis $168\text{ kg}$) zeigt sich eine deutlich rechtsschiefe Verteilung. Wendet man den natürlichen Logarithmus $\ln(\text{Breaking Strength})$ an, wird das Histogramm merklich symmetrischer und ähnelt einer Normalverteilung; dabei verändert bereits der Wechsel der Klassenbreite von $0{,}5$ auf $1$ die Feinheit der Darstellung erheblich.
>
> **Outlier- vs. Quantil-Boxplot (`TourDeFrance.jmp`):** Bei den 21 Etappen der Tour de France 2005 deckt der Outlier-Boxplot drei Ausreißer nach unten auf — die deutlich kürzeren Einzel- bzw. Mannschaftszeitfahren. Nach oben treten keine Ausreißer auf, da alle längeren Etappen innerhalb von $1{,}5 \cdot \text{IQR}$ oberhalb von $Q_3$ liegen. Deshalb stimmen die oberen Antennenenden von Outlier- und Quantil-Boxplot exakt überein, während sich die unteren Enden unterscheiden.

### Diskret quantitative Variablen: Stabdiagramm und Dot Plot

Für diskrete quantitative Variablen — etwa Zählgrößen mit endlich vielen ganzzahligen Ausprägungen — bieten sich zwei Darstellungen an:

- **Stabdiagramm (*Needle*):** Stellt absolute oder relative Häufigkeiten statt als breite Balken durch dünne senkrechte Linien dar. Dadurch bleibt die Graphik auch dann übersichtlich und platzsparend, wenn das Merkmal viele unterschiedliche Ausprägungen besitzt.
- **Dot Plot:** Zeichnet jede einzelne Beobachtung als eigenen Punkt und stapelt identische Werte übereinander. Die Stapelhöhe entspricht erneut der Häufigkeit, doch anders als das aggregierende Stabdiagramm bleibt der Dot Plot nah an der Urliste und macht den Stichprobenumfang $n$ direkt sichtbar (im Beispiel `NoShows.jmp` mit $n = 100$ Flügen von Brussels Airlines sind die $0$ bis $6$ nicht erschienenen Business-Class-Passagiere als einzelne Punkte erkennbar). Bei sehr großen Stichproben mit vielen Stufen werden die Punktestapel jedoch schnell unübersichtlich, sodass das Stabdiagramm vorzuziehen ist.

### Kategoriale Variablen: Balken-, Pareto-, Kreis- und Mosaik-Diagramme

Für nominale und ordinale Merkmale übersetzen **Balkendiagramme** Häufigkeitstabellen in getrennte Balken. Ob absolute oder relative Häufigkeiten abgetragen werden, ändert ausschließlich die Skalierung der $y$-Achse, nicht die Form der Verteilung. Horizontale Referenzlinien erleichtern den Vergleich mit theoretischen Erwartungswerten — etwa bei den belgischen Lottoziehungen (`Lotto.jmp`, 1984–2012) mit der theoretischen Wahrscheinlichkeit $7/42 = 1/6$ pro Zahl, um die herum die beobachteten relativen Häufigkeiten lediglich zufällig schwanken.

Ordnet man die Balken eines Balkendiagramms absteigend nach ihrer Häufigkeit und ergänzt die Kurve der **kumulierten relativen Häufigkeiten** (auf einer zweiten, rechten Achse), entsteht ein **Pareto-Diagramm**. Es wird besonders in der Qualitätskontrolle eingesetzt, um die wichtigsten Fehlerursachen sofort sichtbar zu machen. Dahinter steht die empirisch häufig beobachtete **Pareto-Regel (80/20-Regel)**: Rund $20\,\%$ der Ursachen sind oft für etwa $80\,\%$ der Fehler verantwortlich. Im Beispiel `PhoneDefects.jmp` (115 Defekte bei 2530 geprüften Smartphones) entfallen bereits auf die drei häufigsten Fehlerarten — *Incomplete* ($41{,}74\,\%$), *Scratched* ($27{,}83\,\%$) und *Cracks* ($20{,}00\,\%$) — kumuliert $89{,}57\,\%$ aller Defekte.

**Kreisdiagramme** (Tortendiagramme) sind in Berichten verbreitet, weisen jedoch klare Schwächen auf: Kleine Anteile sind kaum erkennbar, ab mehr als vier bis fünf Kategorien leidet die Lesbarkeit, und ähnlich große Segmente lassen sich visuell schlecht vergleichen. Dreidimensionale Kreisdiagramme verzerren die Proportionen zusätzlich ohne inhaltlichen Mehrwert. Eine sauberere Alternative für Anteile ist das univariate **Mosaik-Diagramm**, bei dem die Balken nicht nebeneinander, sondern übereinander gestapelt und auf die Gesamtlänge $1$ normiert werden, sodass jede Teilfläche der relativen Häufigkeit entspricht.

> [!question]- Warum endet der obere Whisker eines Outlier-Boxplots im Allgemeinen nicht genau bei $Q_3 + 1{,}5 \cdot \text{IQR}$ — und wann sind oberer Whisker von Outlier- und Quantil-Boxplot identisch?
> Der Wert $Q_3 + 1{,}5 \cdot \text{IQR}$ definiert lediglich die rechnerische Grenze (Zaun) für das Tukey-Kriterium. Der obere Whisker selbst endet stets beim **größten tatsächlich beobachteten Datenpunkt**, der noch innerhalb dieser Grenze liegt (häufig also deutlich darunter). Liegt überhaupt kein Datenpunkt oberhalb von $Q_3 + 1{,}5 \cdot \text{IQR}$ — existieren also keine Ausreißer nach oben —, fällt dieser größte Wert innerhalb der Grenze mit dem Maximum der Stichprobe zusammen; dann enden Outlier- und Quantil-Boxplot oben exakt am selben Punkt.

## Zwei stetige Variablen: Streudiagramm, Kovarianz und Korrelation

### Streudiagramm und Kovarianz

Liegen zu $n$ Beobachtungseinheiten jeweils Messwerte zweier stetiger Variablen $(x_1, y_1), \dots, (x_n, y_n)$ vor, bildet das **Streudiagramm** jedes Paar als Punkt in der Ebene ab. An der Punktwolke lässt sich unmittelbar ablesen, ob ein Zusammenhang besteht, ob er linear oder gekrümmt verläuft und ob einzelne Ausreißer das Bild verzerren.

Um Richtung und gemeinsame Variation rechnerisch zu fassen, zerlegt man das Streudiagramm gedanklich durch die Mittelwertlinien $\bar{x}$ und $\bar{y}$ in vier Quadranten. Liegt ein Punkt im ersten Quadranten ($x_i > \bar{x}$ und $y_i > \bar{y}$) oder im dritten Quadranten ($x_i < \bar{x}$ und $y_i < \bar{y}$), ist das Produkt $(x_i - \bar{x})(y_i - \bar{y})$ positiv. Liegt er im zweiten oder vierten Quadranten, ist das Produkt negativ. Mittelt man diese Abweichungsprodukte, erhält man die **Stichprobenkovarianz**:

$$s_{XY} = \frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})$$

Dabei stehen $\bar{x}$ und $\bar{y}$ für die Stichprobenmittelwerte der beiden Variablen. Überwiegen Punkte im ersten und dritten Quadranten, ist $s_{XY} > 0$ (gleichläufiger Trend); überwiegen Punkte im zweiten und vierten Quadranten, ist $s_{XY} < 0$ (gegenläufiger Trend). Berechnet man die Kovarianz einer Variable mit sich selbst, ergibt sich genau die [[dispersion-and-shape#Varianz und Standardabweichung|Stichprobenvarianz]] $s_{XX} = s_X^2$ — die Varianz ist somit ein Spezialfall der Kovarianz.

Als Maß für die *Stärke* eines Zusammenhangs hat die Kovarianz allerdings einen entscheidenden Nachteil: Sie hängt von den Maßeinheiten ab. Wird $Y$ etwa von Metern in Zentimeter umgerechnet ($\tilde{Y} = 100 \cdot Y$), wächst jeder Term $(y_i - \bar{y})$ um den Faktor $100$ und damit auch die Kovarianz ($s_{X\tilde{Y}} = 100 \cdot s_{XY}$). Der Zahlenwert der Kovarianz allein ist daher nicht sinnvoll interpretierbar.

### Korrelationskoeffizient nach Pearson

Teilt man die Kovarianz durch das Produkt der beiden Standardabweichungen $s_X$ und $s_Y$, kürzt sich jede Einheitenänderung heraus. Man erhält den **Korrelationskoeffizienten nach Pearson**:

$$r_{XY} = \frac{s_{XY}}{s_X s_Y} = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^{n} (x_i - \bar{x})^2}\;\sqrt{\sum_{i=1}^{n} (y_i - \bar{y})^2}}$$

Weil stets $|s_{XY}| \le s_X \cdot s_Y$ gilt, liegt $r_{XY}$ immer im Intervall $[-1, 1]$. Werte nahe $+1$ zeigen einen starken positiven linearen Zusammenhang, Werte nahe $-1$ einen starken negativen linearen Zusammenhang. Bei $r_{XY} = 0$ heißen die Variablen **unkorreliert**; im theoretischen Grenzfall $|r_{XY}| = 1$ liegen alle Punkte exakt auf einer Geraden $y = ax + b$. In JMP veranschaulichen **Dichteellipsen** im Streudiagramm diese Stärke direkt: Je kreisförmiger die Ellipse ist, desto schwächer ist die Korrelation; je schmaler und länglicher sie ausfällt, desto stärker korrelieren die Variablen.

> [!info] Zentrale Eigenschaften von Pearsons $r$
> - **Invarianz unter [[dispersion-and-shape#Lineare Transformation und Variationskoeffizient|linearen Transformationen]]:** Ersetzt man $y$ durch $z = ay + b$ ($a \neq 0$), gilt $s_Z = |a|\,s_Y$ und $s_{XZ} = a\,s_{XY}$, sodass $r_{XZ} = \pm r_{XY}$. Ein positives $a$ (z. B. Umrechnung von Einheiten) lässt $r$ völlig unverändert; nur ein negatives $a$ kehrt das Vorzeichen um.
> - **Symmetrie:** Kovarianz und Korrelation sind richtungslos ($s_{XY} = s_{YX}$ und $r_{XY} = r_{YX}$).
> - **Beschränkung auf Linearität:** Pearsons $r$ misst ausschließlich den Grad eines *linearen* Zusammenhangs. Die sechs Punkte $(6,1)$, $(7,4)$, $(6{,}5;\, 2{,}25)$, $(4,1)$, $(8,9)$ und $(2,9)$ folgen exakt der Parabel $y = (x - 5)^2$, ergeben aber $r_{XY} = -0{,}0955$ — rechnerisch fast unkorreliert.

> [!warning] Korrelation ist keine Kausalität
> Bereits aus der Symmetrie $r_{XY} = r_{YX}$ folgt, dass ein hoher Korrelationskoeffizient niemals eine Ursache-Wirkungs-Richtung beweist. Ein starker Zusammenhang zwischen $X$ und $Y$ kann bedeuten, dass $X$ auf $Y$ wirkt, dass $Y$ auf $X$ wirkt, dass eine dritte [[data-collection-and-cleaning#Studiendesign und Datenerhebung|Hintergrundvariable]] $Z$ beide gemeinsam steuert oder dass ein rein zufälliges Muster vorliegt.

### Rangkorrelationskoeffizient nach Spearman

Da Pearsons $r$ nur lineare Zusammenhänge zwischen quantitativen Variablen erfasst, nutzt man für beliebige **monotone** Zusammenhänge — sowie für ordinale Daten — den **Rangkorrelationskoeffizienten nach Spearman** ($\rho$). Er prüft nicht, ob die Punkte auf einer Geraden liegen, sondern ob höhere Werte in $X$ tendenziell mit höheren (oder niedrigeren) Werten in $Y$ einhergehen.

Die Berechnung erfolgt in drei Schritten:

1. Alle $x$-Werte der Größe nach sortieren und durch ihre Ränge ersetzen; treten identische Werte (Bindungen) auf, erhalten alle betroffenen Beobachtungen den **mittleren Rang**.
2. Alle $y$-Werte nach demselben Prinzip durch ihre Ränge ersetzen.
3. Den gewöhnlichen Pearson-Korrelationskoeffizienten auf diesen beiden Rangreihen berechnen.

![[assets/sta-ds-univariate-and-bivariate-plots-pearson-vs-spearman.svg]]

Die Abbildung macht die Arbeitsteilung zwischen beiden Koeffizienten sichtbar: Bei linearen Trends stimmen $r$ und $\rho$ eng überein. Bei einem streng monoton steigenden, aber gekrümmten Verlauf erreicht Spearmans $\rho$ den Maximalwert $1{,}00$ (bei streng monoton fallendem Verlauf entsprechend $-1{,}00$), während Pearsons $r$ durch die Krümmung gedämpft wird. Bei nicht-monotonen Mustern (wie einer Parabel) versagen hingegen beide Maße und liegen nahe $0$ — ein weiterer Grund, Korrelationen niemals ohne Streudiagramm zu interpretieren.

> [!example]- Korrelationen in Praxisbeispielen (`SpanishWines.jmp`, `CorrEnglishMathematics.jmp` und `Sauerstoff.jmp`)
> **Spanische Rotweine (`SpanishWines.jmp`):** Über `Analyze > Multivariate Methods > Multivariate` ergibt sich zwischen deklariertem und tatsächlich gemessenem Alkoholgehalt erwartungsgemäß eine hohe positive Korrelation ($r = 0{,}8401$, schmale Dichteellipse). Zwischen gemessenem Alkoholgehalt und Preis ist der lineare Zusammenhang mit $r = 0{,}4168$ deutlich schwächer (rundlichere Ellipse).
>
> **Klausurergebnisse (`CorrEnglishMathematics.jmp`):** Für 10 Studierende werden die Punktzahlen in Englisch und Mathematik in Ränge umgerechnet. Da Student E und Student J in Englisch beide 61 Punkte erreichen und damit die Plätze 6 und 7 belegen, erhalten beide den mittleren Rang $6{,}5$. Die Korrelation der Ränge liefert $\rho = 0{,}6687$, während die gewöhnliche Pearson-Korrelation der Rohpunkte $r = 0{,}8005$ beträgt.
>
> **Sauerstoffaufnahme beim Laufen (`Sauerstoff.jmp`, Blatt 05, Aufgabe 3):** In der Praxisaufgabe werden zunächst alle paarweisen Pearson-Korrelationen zwischen den stetigen Variablen in `Multivariate` berechnet, um die stärksten und schwächsten Zusammenhänge zu identifizieren und das Vorzeichen inhaltlich zu deuten. Für die beiden stark korrelierten Paare wird anschließend über `Nonparametric Correlations > Spearman's ρ` geprüft, wie stark $\rho$ von $r$ abweicht — geringe Abweichungen stützen einen weitgehend linearen Zusammenhang, während deutliche Differenzen auf Krümmung oder einflussreiche Ausreißer hindeuten.

> [!question]- Zwischen einer Temperatur $X$ (in °C) und einer Reaktionsrate $Y$ bestehe in einer Messreihe der exakte Zusammenhang $Y = e^X$. Wie ändern sich Pearsons $r$ und Spearmans $\rho$, wenn $X$ in Kelvin ($X_K = X + 273{,}15$) umgerechnet wird — und warum sind $r$ und $\rho$ nicht gleich groß?
> Die Umrechnung $X_K = X + 273{,}15$ ist eine lineare Transformation mit positivem Faktor $a = 1 > 0$. Daher bleibt Pearsons $r$ **exakt unverändert**; ebenso ändert sich die Rangfolge der Werte nicht, sodass auch Spearmans $\rho$ unverändert bleibt. Unterschiedlich groß sind beide Koeffizienten dennoch: Weil $Y = e^X$ streng monoton steigend ist, bleibt die Rangfolge perfekt erhalten und es gilt $\rho = 1{,}00$. Da die Exponentialfunktion aber stark gekrümmt (nicht linear) ist, liegt Pearsons $r$ strikt unter $1$.

## Eine kategoriale und eine stetige Variable

Soll eine stetige Zielgröße über mehrere Gruppen einer kategorialen Variable verglichen werden, stehen drei aufeinander aufbauende Darstellungen zur Verfügung:

| Darstellung | Was gezeigt wird | Stärke | Grenze |
| :--- | :--- | :--- | :--- |
| **Balkendiagramm** | Eine Gruppenkennzahl (Standard: Mittelwert) je Kategorie | Sehr einfach lesbar; Gruppenrangfolge auf einen Blick | Sehr geringe Informationsdichte: Streuung, Stichprobengröße $n$ und Ausreißer bleiben verborgen |
| **Gruppierte Boxplots** | Verteilung je Kategorie (Median, IQR, Antennen, Ausreißer) | Zeigt Lage, Streuung, Schiefe und Ausreißer im direkten Vergleich | Einzelpunkte und separate Streuungsdiagramme fehlen |
| **Variabilitätsdiagramm** | Boxplots + alle Einzelpunkte + zweite Grafik der Gruppen-Standardabweichungen | Deckt Streuungsursachen über mehrere Gruppierungsstufen hinweg auf | Komplexer als einfache Balken oder Boxplots |

Gerade beim Vergleich mehrerer Gruppen reicht der reine Mittelwertvergleich im Balkendiagramm (wie in `Teaching.jmp` für drei Lehrmethoden) oft nicht aus. In der statistischen Qualitätssicherung steht die Suche nach Streuungsursachen im Mittelpunkt — nach W. Edwards Deming gilt: *Uncontrolled variation is the enemy of quality.* **Variabilitätsdiagramme** (*Variability Gauge Charts*) teilen einen Datensatz hierarchisch nach einer oder mehreren kategorialen Variablen auf und machen drei Streuungsarten systematisch trennbar:

1. **Streuung innerhalb der Gruppen** (*within variation*),
2. **Streuung zwischen den Gruppen** (*between variation*),
3. **Streuung über die Zeit** (*variation over time*).

> [!example]- Flugverspätungen (`DelaysForThreeAirports.jmp`) und Solarproduktion (`Yield.jmp`)
> **Flugverspätungen nach Brüssel (`DelaysForThreeAirports.jmp`, $n = 615$):** Im Balkendiagramm zeigt der Balken für Budapest nach unten (mittlere Verspätung $-8{,}14\text{ min}$, also im Mittel frühere Ankunft), während Bordeaux ($14{,}67\text{ min}$) und Florenz ($21{,}88\text{ min}$) positiv sind. Erst gruppierte Boxplots machen sichtbar, dass alle drei Verteilungen stark rechtsschief sind (Schiefe: Bordeaux $3{,}95$, Budapest $2{,}12$, Florenz $3{,}09$) und Bordeaux (Max. $202\text{ min}$) sowie Florenz (Max. $238\text{ min}$) extreme Verspätungsausreißer aufweisen, während Budapest unter $100\text{ min}$ bleibt (Max. $74\text{ min}$). Nimmt man im Variabilitätsdiagramm zusätzlich den Monat (`Month`, April bis Oktober 2003) als zweite Gruppierungsvariable auf, erkennt man die Streuung über die Zeit: Budapest hält eine konstant kleine Standardabweichung, wohingegen Florenz stark zwischen guten Monaten (z. B. August) und schlechten Monaten (z. B. Mai) schwankt.
>
> **Produktionsstandorte (`Yield.jmp`):** Ein Vergleich eines deutschen Werks mit zwei Werken in Malaysia (je drei Produktionsstraßen) zeigt im Variabilitätsdiagramm nicht nur leicht niedrigere Mittelwerte in Malaysia (ca. $10\,\%$ gegenüber ca. $12\,\%$ in Deutschland), sondern deckt das eigentliche Qualitätsproblem auf: Während Deutschland und Malaysia A ähnliche, über die Linien konstante Streuungen zeigen, weist Malaysia B eine drastisch größere Streuung auf.

## Zwei kategoriale Variablen: Kontingenztabellen und Mosaik-Diagramme

Bei zwei kategorialen Variablen bilden **Vierfeldertafeln** (jeweils zwei Stufen, z. B. Raucher ja/nein × Herzinfarkt ja/nein) den Ausgangspunkt. Haben eine oder beide Variablen mehr als zwei Stufen, spricht man allgemein von **Kontingenztabellen** (Kontingenztafeln oder Kreuztabellen).

In JMP enthält jede Zelle einer Kontingenztabelle (`Analyze > Fit Y by X`) vier Werte, ergänzt um die jeweiligen Randsummen:

1. die **absolute Häufigkeit** der Merkmalskombination,
2. die **relative Gesamthäufigkeit** bezogen auf alle Datenpunkte,
3. die **Spaltenprozent** (relative Häufigkeit innerhalb der Spalte),
4. die **Zeilenprozent** (relative Häufigkeit innerhalb der Zeile).

Im Datensatz `SpanishWines.jmp` (2 Preisklassen × 6 Bewertungsstufen = 12 Zellen) fallen beispielsweise 14 Weine in die Kombination *Expensive* und *fair (F)*. Dies entspricht $20\,\%$ aller Weine, $40\,\%$ aller *fair* bewerteten Weine und $42{,}42\,\%$ aller teuren Weine.

Die zugehörige graphische Darstellung ist das **zweidimensionale Mosaik-Diagramm**. Die Breite jeder vertikalen Säule ist proportional zum Gesamtanteil der jeweiligen $X$-Kategorie, während die Höhe der gestapelten Segmente innerhalb einer Säule den bedingten Anteil der $Y$-Kategorien innerhalb dieser $X$-Gruppe angibt. Dadurch ist die **Fläche** jedes Rechtecks direkt proportional zum gemeinsamen relativen Anteil der jeweiligen Kombination. Im Wein-Beispiel erkennt man unmittelbar an den nahezu gleich breiten Säulen, dass der Datensatz etwa gleich viele günstige wie teure Weine enthält, gut die Hälfte der günstigen Weine nur *fair (F)* bewertet wurde und anteilig mehr günstige als teure Weine die Bestnote *exzellent (E)* erhielten.

> [!question]- In der Kontingenztabelle von `SpanishWines.jmp` stehen in der Zelle „teuer & fair (F)“ die Prozentwerte $20\,\%$, $40\,\%$ und $42{,}42\,\%$. Woran lässt sich ohne Legende ablesen, welcher Wert der Gesamtanteil ist — und wie spiegeln sich Gesamtanteil und bedingter Anteil im 2D-Mosaik-Diagramm wider?
> Der **Gesamtanteil** ist stets der kleinste der drei Prozentwerte (hier $20\,\%$), weil er dieselbe Zellhäufigkeit (14) durch die größte Bezugsgröße — die Gesamtzahl aller Beobachtungen ($n = 70$) — teilt, während Zeilen- und Spaltenanteile nur durch eine Teilmenge teilen. Im zweidimensionalen Mosaik-Diagramm (mit Preisklasse auf der $X$-Achse) entspricht der **Gesamtanteil** ($20\,\%$) der **Fläche** des betreffenden Rechtecks relativ zur Gesamtfläche, während der bedingte Anteil innerhalb der teuren Weine ($42{,}42\,\%$) der **Höhe** dieses Segments innerhalb der Säule „teuer“ entspricht.

## Umsetzung in JMP

> [!tip] Wichtigste JMP-Pfade für univariate und bivariate Graphiken
> | Ziel / Darstellung | Menüpfad in JMP | Wichtige Optionen |
> | :--- | :--- | :--- |
> | Histogramm & Boxplots | `Analyze > Distribution` | Rotes Dreieck: `Histogram Options > Set Bin Width`, `Show Percents`, `Quantile Box Plot` |
> | Stabdiagramm / Dot Plot | `Graph > Graph Builder` | `Bar` → `Bar Style: Needle` (Stab) bzw. `Jitter Side: Positive` (Dot Plot) |
> | Balken-, Kreis-, Mosaik-, Streudiagramm, gruppierte Boxplots | `Graph > Graph Builder` | Variablen auf `X`/`Y`/`Freq` ziehen; oben Icon (`Bar`, `Pie`, `Mosaic`, `Boxplot`, Punkte) wählen; beim Streudiagramm ggf. `Smoother` abwählen |
> | Pareto-Diagramm | `Analyze > Quality and Process > Pareto Plot` | Ursache → `Y, Cause`, Häufigkeit → `Freq` |
> | Kovarianz, Pearson-$r$ & Spearman-$\rho$ | `Analyze > Multivariate Methods > Multivariate` | Rotes Dreieck: `Covariance Matrix` bzw. `Nonparametric Correlations > Spearman's ρ` |
> | Variabilitätsdiagramm | `Analyze > Quality and Process > Variability/Attribute Gauge Chart` | Zielgröße → `Y, Response`, Gruppen → `X, Grouping`; `Show Box Plots`, `Show Group Means`, `Show Grand Mean` |
> | Kontingenztabelle & 2D-Mosaik | `Analyze > Fit Y by X` | Beide Variablen kategorial (`X, Factor` und `Y, Response`); zur Anpassung von Kategorie-Reihenfolgen im 2D-Mosaik auch `Graph > Graph Builder` (`Mosaic` + `Legend Settings...`) |
