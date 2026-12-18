---
course: STA_DS
topics:
  - Lagemaße
  - Quantile
  - Ausreißererkennung nach Tukey
aliases:
  - Lagemaße und Quantile
  - Location and Quantiles
  - Modus
  - Median
  - Arithmetisches Mittel
  - Geometrisches Mittel
  - Getrimmtes Mittel
  - Quantile
  - Interquartilsabstand
  - Tukey-Kriterium
sources:
  - originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf
  - originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/blatt03.pdf
  - originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/blatt04.pdf
  - originals/sem1/STA_DS/Woche 3： Kapitel 2 Statistische Kennzahlen/Studienalltag.xlsx
---

# Lagemaße und Quantile

> [!abstract] Überblick
> Lagemaße verdichten eine Stichprobe $x_1, \dots, x_n$ auf einen einzigen repräsentativen Wert, der die typische Lage der Beobachtungen beschreibt. Welches Maß zulässig und aussagekräftig ist, richtet sich nach dem [[statistics-basics-and-scales#Merkmale und Skalenniveaus|Skalenniveau]] des Merkmals sowie nach Ausreißern und der Struktur des zugrunde liegenden Prozesses. Quantile verallgemeinern die Idee des Medians auf beliebige Anteile der geordneten Daten und liefern mit dem Interquartilsabstand ($\text{IQR}$) die Grundlage für das robuste Ausreißerkriterium nach Tukey.

## Skalenniveau und Wahl des Lagemaßes

In der deskriptiven Statistik lassen sich nicht alle Kennzahlen für jede Variable sinnvoll berechnen. Bei nominalen Merkmalen existieren weder Rangfolge noch Abstände, sodass arithmetische Operationen ausgeschlossen sind; bei ordinalen Merkmalen lässt sich die natürliche Reihenfolge nutzen, um eine Mitte zu bestimmen; erst bei metrischen (quantitativen) Variablen steht das gesamte Spektrum der Lagemaße offen.

```mermaid
flowchart TD
    S["Skalenniveau des Merkmals"] --> N["Nominal<br/>(nur Kategorien)"]
    S --> O["Ordinal<br/>(natürliche Rangfolge)"]
    S --> M["Metrisch<br/>(Abstände sinnvoll)"]
    N --> MOD["Modus"]
    O --> O2["Modus<br/>Median"]
    M --> Q{"Struktur der Daten?"}
    Q -->|"Additiv, kaum Ausreißer"| AM["Arithmetisches Mittel"]
    Q -->|"Ausreißer oder schief"| ROB["Median oder<br/>Getrimmtes Mittel"]
    Q -->|"Multiplikativ / Wachstumsfaktoren"| GM["Geometrisches Mittel"]
```

## Klassische Lagemaße: Modus, Median und arithmetisches Mittel

### Modus

Bei einer Umfrage unter Studierenden nach dem bevorzugten Streamingdienst oder dem eigenen Studiengang lässt sich kein Durchschnitt aus Kategorien berechnen. Um dennoch die typische Ausprägung anzugeben, zählt man schlicht die Häufigkeiten. Für eine Stichprobe vom Umfang $n$ mit $k$ Klassen bezeichnet $f_i$ die **absolute Häufigkeit** der $i$-ten Klasse und $f_i / n$ deren **relative Häufigkeit**, wobei $\sum_{i=1}^k f_i = n$ und $\sum_{i=1}^k f_i / n = 1$ gelten.

> [!info] Definition: Modus
> Der **Modus** (Modalwert) $x_{\text{mod}}$ einer Stichprobe ist diejenige Merkmalsausprägung, die am häufigsten beobachtet wird, also die größte absolute oder relative Häufigkeit besitzt.

Ein einzelnes klares Maximum liefert einen eindeutigen Modus (unimodale Verteilung). Treten zwei oder mehr ausgeprägte Gipfel mit gleicher oder ähnlicher maximaler Häufigkeit auf, spricht man von einer **bimodalen** beziehungsweise **multimodalen** Verteilung. Für nominale Merkmale ist der Modus das einzig anwendbare Lagemaß; in Balken- oder Pareto-Diagrammen entspricht er unmittelbar dem höchsten Balken.

### Median

Sobald Beobachtungen eine natürliche Rangfolge besitzen, lässt sich das Zentrum der Verteilung bestimmen, ohne Beträge zu addieren. Sortiert man eine Stichprobe $x_1, \dots, x_n$ der Größe nach, entsteht die **Ordnungsstatistik** $x_{(1)} \le x_{(2)} \le \dots \le x_{(n)}$ mit dem Minimum $x_{(1)} = x_{\min}$ und dem Maximum $x_{(n)} = x_{\max}$. Der Median teilt diese geordnete Reihe in zwei etwa gleich große Hälften — wegen mehrfach auftretender Werte müssen es nicht exakt $50\,\%$ streng unterhalb und oberhalb sein.

> [!info] Definition: Median und Minimaleigenschaft
> Der **Median** (Zentralwert) $x_{\text{med}}$ einer geordneten Stichprobe $x_{(1)} \le \dots \le x_{(n)}$ ist definiert als:
> - **Ungerades $n$:** $x_{\text{med}} = x_{\left(\frac{n+1}{2}\right)}$
> - **Gerades $n$ mit $x_{(n/2)} = x_{(n/2 + 1)}$:** $x_{\text{med}} = x_{(n/2)}$
> - **Gerades $n$ mit $x_{(n/2)} \neq x_{(n/2 + 1)}$:** $x_{\text{med}} = \frac{1}{2}\left(x_{(n/2)} + x_{(n/2 + 1)}\right)$, sofern die Mittelung auf der Skala sinnvoll interpretierbar ist.
>
> Zudem minimiert der Median die mittlere absolute Entfernung zu allen Datenpunkten:
> $$\frac{1}{n}\sum_{i=1}^{n} |x_i - c| \quad \text{wird minimal für } c = x_{\text{med}}.$$

Da der Median nur die Sortierposition und nicht die numerische Größe der Randwerte berücksichtigt, ist er ausgesprochen **robust** gegenüber Ausreißern. Bei ordinalen Daten mit geradem Stichprobenumfang und zwei unterschiedlichen mittleren Kategorien (wie den US-Noten `A, A, B, C, D, D`) lässt sich zunächst kein direkter Mittelwert bilden; erst durch eine numerische Rangkodierung (etwa `A = 4` bis `F = 0`) erhält man einen Median der Ränge (`2,5`), dessen Interpretierbarkeit stets im Einzelfall geprüft werden muss.

### Arithmetisches Mittel

Für metrische Daten ist das arithmetische Mittel das zentrale Lagemaß. Es fließt jeder beobachtete Wert mit seinem vollen numerischen Gewicht ein.

> [!info] Definition: Arithmetisches Mittel und Schwerpunkteigenschaft
> Für $n$ Beobachtungen $x_1, \dots, x_n$ lautet das **arithmetische Mittel**:
> $$\bar{x} = \frac{1}{n}(x_1 + x_2 + \dots + x_n) = \frac{1}{n}\sum_{i=1}^{n} x_i.$$
> Liegen die Daten bereits als Häufigkeitstabelle mit $k$ verschiedenen Werten $a_1, \dots, a_k$ und zugehörigen relativen Häufigkeiten $r_1, \dots, r_k$ vor, gilt gleichwertig:
> $$\bar{x} = \sum_{j=1}^{k} a_j r_j.$$
>
> Für jeden metrischen Datensatz gilt die **Schwerpunkteigenschaft**:
> $$\sum_{i=1}^{n} (x_i - \bar{x}) = 0.$$

Physikalisch entspricht $\bar{x}$ dem Gleichgewichtspunkt einer Zahlenachse, auf der an jeder Beobachtung $x_i$ ein gleiches Gewicht liegt. Genau diese Eigenschaft macht das arithmetische Mittel jedoch anfällig für Ausreißer und starke [[dispersion-and-shape|Schiefe]]: Ein einzelner sehr großer Wert am rechten Rand wirkt wie ein Gewicht an einem langen Hebelarm und zieht $\bar{x}$ stark von der Mehrheit der Daten weg. Zudem muss $\bar{x}$ bei diskreten ganzzahligen Variablen (wie der Anzahl von No-Shows pro Flug) keine ganze Zahl sein.

> [!warning] Arithmetisches Mittel bei kodierten Ordinaldaten
> In der Praxis werden ordinale Stufen häufig in Zahlen übersetzt — etwa beim US-amerikanischen *Grade Point Average* (GPA, `0` bis `4`) oder bei einer Mensa-Bewertung von `1` (*sehr schlecht*) bis `5` (*sehr gut*). Das anschließende Berechnen eines arithmetischen Mittels ist inhaltlich jedoch nur dann sinnvoll interpretierbar, wenn man **gleiche Abstände (Äquidistanz)** zwischen allen benachbarten Stufen unterstellt.

> [!example]- Ausreißerempfindlichkeit bei Pendelzeiten (Blatt 03, Aufgabe 2)
> Für $n = 9$ Studierende wurden die Pendelzeiten (in Minuten) gemessen und sortiert:
> $$8,\; 12,\; 15,\; 18,\; 20,\; 22,\; 25,\; 30,\; 40.$$
> - **Ohne Ausreißer ($n = 9$):** Der Median steht an Stelle $(9+1)/2 = 5$, also $x_{\text{med}} = 20\text{ min}$. Das arithmetische Mittel beträgt $\bar{x} = 190 / 9 \approx 21{,}11\text{ min}$. Beide Werte liegen eng beieinander.
> - **Mit einer zehnten Person ($95\text{ min}$, $n = 10$):** Der Median verschiebt sich kaum auf $\frac{1}{2}(x_{(5)} + x_{(6)}) = \frac{1}{2}(20 + 22) = 21{,}0\text{ min}$. Das arithmetische Mittel springt dagegen um über sieben Minuten auf $\bar{x} = 285 / 10 = 28{,}5\text{ min}$.
>
> Für die Beschreibung einer „typischen“ Pendelzeit ist daher der Median deutlich besser geeignet, weil der einzelne Extremwert den Schwerpunkt unverhältnismäßig nach oben zieht.

## Schichtenbildung und lineare Transformationen

In der Praxis liegen Daten häufig bereits nach Gruppen zusammengefasst vor, oder Messwerte müssen in eine andere Einheit umgerechnet werden. Beide Operationen lassen sich direkt auf dem arithmetischen Mittel ausführen, ohne auf die Einzelwerte zurückzugreifen.

> [!info] Schichtenmittelwert und lineare Transformation
> 1. **[[data-collection-and-cleaning#Stichprobenziehung und Repräsentativität|Geschichtete Stichprobe]]:** Zerfällt eine Stichprobe vom Umfang $n$ in $r$ disjunkte Schichten $E_1, \dots, E_r$ mit Umfängen $n_1, \dots, n_r$ ($\sum_{j=1}^r n_j = n$) und Schichtmittelwerten $\bar{x}_1, \dots, \bar{x}_r$, so ist das Gesamtmittel das nach Gruppengrößen gewichtete Mittel:
>    $$\bar{x} = \frac{1}{n}\sum_{j=1}^{r} n_j \bar{x}_j.$$
> 2. **Lineare Transformation:** Entsteht eine neue Variable durch $y_i = a x_i + b$ (Skalierung um $a$, Verschiebung um $b$), so transformiert sich das arithmetische Mittel nach exakt derselben Vorschrift:
>    $$\bar{y} = a\bar{x} + b.$$

Dabei repräsentiert $a$ typischerweise einen Einheitenwechsel (wie Kilometer in Meilen, Monats- in Wochenmiete mit $a = 12/52$ oder Klausurpunkte in Prozent) und $b$ eine konstante Verschiebung (wie $+3$ Bonuspunkte oder den Offset $+32$ bei der Umrechnung von Grad Celsius in Fahrenheit).

> [!warning] Ungewichteter Durchschnitt von Gruppenmittelwerten
> Das einfache arithmetische Mittel $\frac{1}{r}\sum_{j=1}^r \bar{x}_j$ über mehrere Gruppenmittelwerte ist im Allgemeinen **falsch**, weil kleinere und größere Teilgruppen gleich stark gewichtet würden. Nur wenn alle Schichten denselben Stichprobenumfang besitzen ($n_1 = n_2 = \dots = n_r$), stimmen gewichtetes und ungewichtetes Mittel überein.

> [!example]- Gesamtmittel aus drei Studiengängen (Blatt 03, Aufgabe 5)
> Eine Umfrage unter $n = 100$ Studierenden ergibt folgende mittlere Monatsmieten: Informatik ($n_1 = 40$, $\bar{x}_1 = 410\,\text{€}$), BWL ($n_2 = 25$, $\bar{x}_2 = 450\,\text{€}$) und Maschinenbau ($n_3 = 35$, $\bar{x}_3 = 380\,\text{€}$).
>
> Das korrekte gewichtete Gesamtmittel beträgt:
> $$\bar{x} = \frac{40 \cdot 410 + 25 \cdot 450 + 35 \cdot 380}{100} = \frac{16400 + 11250 + 13300}{100} = 409{,}50\,\text{€}.$$
> Der ungewichtete Durchschnitt $(410 + 450 + 380)/3 \approx 413{,}33\,\text{€}$ überschätzt die mittlere Miete, weil die kleinste Gruppe (BWL mit der höchsten Miete) übergewichtet wird.

## Spezielle Lagemaße: Geometrisches und getrimmtes Mittel

Nicht jede quantitative Fragestellung lässt sich mit dem klassischen arithmetischen Mittel adäquat beantworten. Zwei Sonderfälle erfordern eigene Lagemaße: multiplikative Wachstumsprozesse und ausreißerbelastete Daten, bei denen der Median zu viel Information im Zentrum verschenken würde.

### Geometrisches Mittel

Entwickelt sich ein Bestand $B_0$ über $n$ Perioden durch jährliche Wachstumsfaktoren $x_i = B_i / B_{i-1}$ zu $B_n$, wirken die Veränderungen nicht additiv, sondern multiplikativ ($B_n = B_0 \cdot x_1 \cdot x_2 \cdots x_n$). Ein durchschnittlicher Periodenfaktor muss daher bei $n$-maliger Multiplikation denselben Endbestand erzeugen.

> [!info] Definition: Geometrisches Mittel
> Das **geometrische Mittel** $\bar{x}_g$ von $n$ positiven reellen Zahlen $x_1, \dots, x_n$ ist die $n$-te Wurzel aus deren Produkt:
> $$\bar{x}_g = \sqrt[n]{x_1 \cdot x_2 \cdots x_n} = \left(\prod_{i=1}^{n} x_i\right)^{\frac{1}{n}}.$$
> Für aufeinanderfolgende Bestände $B_0$ und $B_n$ vereinfacht sich dies direkt zu $\bar{x}_g = \sqrt[n]{B_n / B_0}$.

> [!example]- Mittlere jährliche ETF-Rendite (Blatt 03, Aufgabe 7)
> Ein ETF erzielt in vier Jahren die Renditen $+20\,\%$, $-10\,\%$, $+15\,\%$ und $-5\,\%$. Die zugehörigen Wachstumsfaktoren lauten $1{,}20$, $0{,}90$, $1{,}15$ und $0{,}95$.
> - **Gesamtwachstumsfaktor:** $1{,}20 \cdot 0{,}90 \cdot 1{,}15 \cdot 0{,}95 = 1{,}1799$ (insgesamt $+17{,}99\,\%$).
> - **Mittlere jährliche Rendite:** $\bar{x}_g = \sqrt[4]{1{,}1799} \approx 1{,}0422$, also rund $+4{,}22\,\%$ pro Jahr.
> - **Prüfung des arithmetischen Mittels:** Der einfache Durchschnitt der Prozentwerte ergibt $(20 - 10 + 15 - 5)/4 = +5\,\%$. Wüchse das Kapital tatsächlich vier Jahre lang um $5\,\%$, wäre der Endfaktor $1{,}05^4 \approx 1{,}2155$ — deutlich höher als der reale Wert $1{,}1799$.

### Getrimmtes arithmetisches Mittel

Während das arithmetische Mittel empfindlich auf einzelne Randwerte reagiert, ignoriert der Median sämtliche Abstände im Inneren der Verteilung. Das getrimmte (gestutzte) arithmetische Mittel bildet einen robusten Kompromiss: Es schneidet an beiden Rändern einen festen Anteil der extremsten Beobachtungen ab und mittelt über das verbleibende Zentrum.

> [!info] Definition: Getrimmtes arithmetisches Mittel
> Sei $x_{(1)} \le \dots \le x_{(n)}$ die geordnete Stichprobe und $\alpha \in [0;\, 0{,}5]$ der Kürzungsanteil (Trim-Anteil). Mit der aufgerundeten Anzahl $k = \lceil n \cdot \alpha \rceil$ an jedem Ende zu streichender Werte lautet das um $\alpha$ **getrimmte Mittel**:
> $$\bar{x}_{t,\alpha} = \frac{1}{n - 2k}\sum_{i=k+1}^{n-k} x_{(i)}.$$

Verbreitet ist das $10\,\%$-getrimmte Mittel ($\alpha = 0{,}10$), das in Sportbewertungen (etwa beim Eiskunstlauf oder Turmspringen) genutzt wird, um Ausreißernoten einzelner Kampfrichter abzufangen, oder bei schiefen Verteilungen wie den 21 Etappen der Tour de France (mit drei sehr kurzen Zeitfahren) sowie bei Mieten in `Studienalltag.xlsx`.

### Vergleich der Lagemaße

| Lagemaß | Mindest-Skalenniveau | Ausreißer-Robustheit | Typischer Einsatzbereich |
| :--- | :--- | :--- | :--- |
| Modus $x_{\text{mod}}$ | Nominal | Sehr hoch | Kategoriale Daten, häufigste Klasse |
| Median $x_{\text{med}}$ | Ordinal | Sehr hoch | Schiefe Verteilungen, Einkommen, Mieten, Ausreißer |
| Arithmetisches Mittel $\bar{x}$ | Metrisch | Gering | Symmetrische, ausreißerfreie Daten, Summenerhaltung |
| Getrimmtes Mittel $\bar{x}_{t,\alpha}$ | Metrisch | Hoch (bis Anteil $\alpha$) | Metrische Daten mit einzelnen Randausreißern |
| Geometrisches Mittel $\bar{x}_g$ | Metrisch ($x_i > 0$) | Gering | Wachstumsfaktoren, Renditen, multiplikative Raten |

## Quantile und lineare Interpolation

Der Median beantwortet die Frage, welcher Wert die unteren $50\,\%$ der Beobachtungen abtrennt. Häufig interessieren jedoch auch andere Anteile — etwa die unteren $25\,\%$, die oberen $20\,\%$ oder das $90\,\%$-Niveau. Bei kleinen Stichproben entsteht dabei ein praktisches Problem: Bei $n = 10$ springt der Anteil der erfassten Datenpunkte mit jeder weiteren Beobachtung um mindestens $10\,\%$, sodass Zwischenwerte wie das $25\,\%$- oder $80\,\%$-Quantil nicht unmittelbar auf einem einzelnen Datenpunkt liegen.

> [!info] Definition: Quantil und Berechnungsverfahren über lineare Interpolation
> Für $0 < p < 1$ ist das **$(100 \cdot p)\,\%$-Quantil** $c_p$ einer Stichprobe $x_1, \dots, x_n$ eine reelle Zahl, sodass etwa $(100 \cdot p)\,\%$ der Beobachtungen kleiner oder gleich $c_p$ sind (mit $c_0 = x_{\min}$ und $c_1 = x_{\max}$).
>
> Zur konkreten Berechnung aus der Ordnungsstatistik $x_{(1)} \le \dots \le x_{(n)}$ wird folgende zweistufige Interpolation verwendet:
> 1. **Position bestimmen:** $q = p(n + 1)$
> 2. **Zerlegen und linear interpolieren:** Zerlege $q = a + f$ in eine natürliche Zahl $a \in \mathbb{N}$ und einen Nachkommaanteil $0 \le f < 1$. Dann gilt:
>    $$c_p = (1 - f) \cdot x_{(a)} + f \cdot x_{(a+1)}.$$

Die drei wichtigsten Quantile tragen eigene Namen als **Quartile**:
- **Erstes Quartil:** $Q_1 = c_{0{,}25}$ ($25\,\%$-Quantil),
- **Zweites Quartil (Median):** $Q_2 = c_{0{,}50} = x_{\text{med}}$ ($50\,\%$-Quantil),
- **Drittes Quartil:** $Q_3 = c_{0{,}75}$ ($75\,\%$-Quantil).

Für $p = 0{,}5$ stimmt diese Interpolationsformel sowohl bei ungeradem als auch bei geradem $n$ exakt mit der Definition des Medians überein. Unterschiedliche Softwarepakete nutzen teils leicht abweichende Interpolationsregeln; bei wachsendem Stichprobenumfang $n$ nähern sich diese Verfahren einander immer weiter an.

## Interquartilsabstand und Ausreißerkriterium nach Tukey

Einzelne Beobachtungen, die stark von der Mehrheit der Daten abweichen, werden als **Ausreißer** bezeichnet. Ihre Ursachen reichen von Mess- oder Tippfehlern über Abweichungen im Versuchsablauf bis hin zu seltenen, aber sachlich korrekten Extremereignissen (wie außergewöhnlich hohen Einkommen oder Mieten). Weil klassische Maße wie Mittelwert und [[dispersion-and-shape#Varianz und Standardabweichung|Standardabweichung]] selbst durch Ausreißer verzerrt werden, stützt sich das Kriterium von John W. Tukey auf die robusten Quartile $Q_1$ und $Q_3$.

![[assets/sta-ds-location-and-quantiles-tukey-and-pull.svg]]

> [!info] Definition: Interquartilsabstand und Tukey-Grenzen
> Mit dem ersten und dritten Quartil $Q_1$ und $Q_3$ definiert man:
> 1. **Interquartilsabstand (IQR):**
>    $$\text{IQR} = Q_3 - Q_1.$$
>    Er misst die Spannweite der mittleren $50\,\%$ der Daten.
> 2. **Ausreißergrenzen nach Tukey:**
>    $$U = Q_1 - 1{,}5 \cdot \text{IQR} \qquad \text{und} \qquad O = Q_3 + 1{,}5 \cdot \text{IQR}.$$
>    Jeder Datenwert $x_i$ außerhalb des regulären Intervalls $[U, O]$ (also $x_i < U$ oder $x_i > O$) gilt nach Tukey als **Ausreißer**.

Der reguläre Bereich $[U, O]$ besitzt stets eine Gesamtbreite von $4 \cdot \text{IQR}$ (jeweils $1{,}5 \cdot \text{IQR}$ unterhalb von $Q_1$ und oberhalb von $Q_3$ plus der $\text{IQR}$ zwischen beiden Quartilen). Bei einer Normalverteilung fallen lediglich $0{,}7\,\%$ der Beobachtungen außerhalb dieser Grenzen. Im [[univariate-and-bivariate-plots|Boxplot]] werden die Punkte außerhalb von $[U, O]$ einzeln markiert, während die Whisker nur bis zum letzten regulären Datenwert innerhalb der Grenzen reichen.

> [!example]- Quantile, lineare Interpolation und Tukey-Grenzen (Blatt 03, Aufgabe 3)
> Für die wöchentlichen Nebenjob-Stunden von $n = 11$ Studierenden liegt folgende Ordnungsstatistik vor:
> $$0,\; 4,\; 5,\; 6,\; 8,\; 8,\; 10,\; 12,\; 12,\; 15,\; 38.$$
> 1. **Quartile und IQR:** Mit $n + 1 = 12$ ergeben sich ganzzahlige Positionen:
>    - $Q_1$: $q = 0{,}25 \cdot 12 = 3 \Rightarrow Q_1 = x_{(3)} = 5$
>    - $Q_2 = x_{\text{med}}$: $q = 0{,}50 \cdot 12 = 6 \Rightarrow Q_2 = x_{(6)} = 8$
>    - $Q_3$: $q = 0{,}75 \cdot 12 = 9 \Rightarrow Q_3 = x_{(9)} = 12$
>    - $\text{IQR} = Q_3 - Q_1 = 12 - 5 = 7$.
> 2. **Lineare Interpolation für das $80\,\%$-Quantil:**
>    $$q = 0{,}80 \cdot 12 = 9{,}6 \quad \Rightarrow \quad a = 9,\; f = 0{,}6$$
>    $$c_{0{,}80} = (1 - 0{,}6) \cdot x_{(9)} + 0{,}6 \cdot x_{(10)} = 0{,}4 \cdot 12 + 0{,}6 \cdot 15 = 4{,}8 + 9{,}0 = 13{,}8.$$
> 3. **Tukey-Grenzen:**
>    $$U = 5 - 1{,}5 \cdot 7 = -5{,}5, \qquad O = 12 + 1{,}5 \cdot 7 = 22{,}5.$$
>    Da $x_{(11)} = 38 > 22{,}5$, wird dieser Wert eindeutig als Ausreißer identifiziert (während $U = -5{,}5$ unterhalb des sachlich möglichen Minimums $0$ liegt und nach unten keine Ausreißer auftreten).

> [!tip] Umsetzung in JMP (`Studienalltag.xlsx`, Blatt 04)
> Fast alle Lagemaße und Quantile erscheinen über `Analyze > Distribution` (bei bereits aggregierten Häufigkeitstabellen wird die Häufigkeitsspalte zusätzlich in die Rolle `Freq` gezogen). Zusätzliche Maße wie `Median`, `Geometric Mean` oder `Trimmed Mean` (mit Eingabefeld für den Prozentsatz, z. B. `10`) werden über das rote Dreieck unter `Summary Statistics > Customize Summary Statistics` eingeblendet. Bei ordinalen Spalten wie `Mensa` sollte vorab der `Modeling Type` auf *Ordinal* gestellt und unter [[jmp-basics#Spalten-, Zeilen- und Tabelleneigenschaften|Column Info und Value Order]] (`Column Info > Column Properties > Value Order`) die sinnvolle Reihenfolge (*sehr schlecht* bis *sehr gut*) festgelegt werden. Gruppenmittelwerte und Gruppengrößen für die Schichtenformel liefert `Tables > Summary` (`Group` mit Statistiken `N` und `Mean`).

## Kontrollfragen

> [!question]- Bei der Erfassung wöchentlicher Nebenjob-Stunden in `Studienalltag.xlsx` gilt $Q_1 = 0$, $x_{\text{med}} = 3$ und $\bar{x} = 4{,}98$. Was lässt sich daraus inhaltlich über die befragten Studierenden schließen, und weshalb ist eine rechnerisch negative untere Tukey-Grenze $U < 0$ kein Rechenfehler?
> Wenn $Q_1 = 0$ ist, arbeiten mindestens $25\,\%$ der Befragten $0$ Stunden pro Woche (haben also gar keinen Nebenjob). Gleichzeitig liegt der Mittelwert spürbar über dem Median, was auf eine rechtsschiefe Verteilung beziehungsweise einzelne Studierende mit sehr hoher Stundenzahl hinweist. Die formale Grenze $U = Q_1 - 1{,}5 \cdot \text{IQR}$ kann bei nicht-negativen Daten problemlos negativ werden; sie signalisiert lediglich, dass es in dieser Verteilung nach unten rechnerisch keinen Ausreißer geben kann.

> [!question]- In einer Datentabelle der Mietpreise (`Studienalltag.xlsx`) zeigen sich einige extrem hohe Mieten als Ausreißer nach oben. In welcher Größenordnung reihen sich arithmetisches Mittel $\bar{x}$, $10\,\%$-getrimmtes Mittel $\bar{x}_{t,0{,}10}$ und Median $x_{\text{med}}$ typischerweise ein, und warum?
> Typischerweise gilt $x_{\text{med}} \le \bar{x}_{t,0{,}10} \le \bar{x}$. Das arithmetische Mittel wird durch die extrem hohen Mieten am stärksten nach oben gezogen. Das $10\,\%$-getrimmte Mittel entfernt diese oberen Extremwerte (sowie die untersten $10\,\%$) und liegt dadurch deutlich näher am Zentrum, berücksichtigt aber weiterhin die Asymmetrie der verbleibenden $80\,\%$ der Daten. Der Median bleibt von den Randwerten gänzlich unberührt und liegt daher bei rechtsschiefen Verteilungen in der Regel am niedrigsten.

> [!question]- Ein Fonds steigt im ersten Jahr um $+50\,\%$ und fällt im zweiten Jahr um $-50\,\%$. Weshalb führt das arithmetische Mittel der Renditen hier zu einer falschen Einschätzung der Kapitalentwicklung, und welchen Wert liefert das geometrische Mittel?
> Das arithmetische Mittel der Prozentänderungen beträgt $(+50\,\% - 50\,\%)/2 = 0\,\%$ und suggeriert fälschlicherweise Werterhalt. Tatsächlich wirken die Faktoren multiplikativ: $1{,}50 \cdot 0{,}50 = 0{,}75$, sodass das Kapital um $25\,\%$ geschrumpft ist. Das geometrische Mittel erfasst diesen Effekt korrekt: $\bar{x}_g = \sqrt{1{,}50 \cdot 0{,}50} = \sqrt{0{,}75} \approx 0{,}866$, was einer mittleren jährlichen Rendite von rund $-13{,}4\,\%$ entspricht.
