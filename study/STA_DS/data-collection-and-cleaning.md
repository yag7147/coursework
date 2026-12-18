---
course: STA_DS
topics:
  - Studiendesign und Datenerhebung
  - Stichprobenziehung und Repräsentativität
  - Verzerrungen (Bias)
  - Datenbereinigung und Datenqualität
aliases:
  - Datengewinnung und Datenbereinigung
  - Studiendesign und Stichproben
  - Data Collection and Cleaning
  - Confounding
  - Stichprobenverfahren
  - Data Pre-processing
sources:
  - originals/sem1/STA_DS/Allgemeine Informationen zu JMP/BuchNeuauflage.pdf
  - originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/blatt02.pdf
  - originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/FENSTER.docx
  - originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/Studierendenumfrage_klein.xlsx
  - originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/Studierendenumfrage_gross.xlsx
  - originals/sem1/STA_DS/Woche 2： Abschnitte 1.2, 1.3 und 1.4/EurostatTable.xls
---

# Datengewinnung und Datenbereinigung

> [!abstract] Überblick
> Nach dem [[statistics-basics-and-scales#Der ADC–ADC-Workflow und die Analysephase|GIGO-Prinzip]] (*Garbage in, garbage out*) steht und fällt jede statistische Auswertung mit der Qualität der zugrunde liegenden Daten. Drei Säulen sichern dieses Fundament: ein passendes **Studiendesign** (Beobachtungsstudie vs. randomisiertes Experiment), ein verzerrungsarmes **Stichprobenverfahren** zur Sicherung der Repräsentativität sowie eine sorgfältige **Datenbereinigung** (*Data Pre-processing*) vor der eigentlichen Analyse.

## Studiendesign und Datenerhebung

Um Informationen über Untersuchungseinheiten zu beschaffen, führt man eine **Erhebung** durch. Die zentrale methodische Trennlinie verläuft dabei zwischen **Beobachtungsstudien** und **randomisierten Experimenten**.

Der Unterschied zeigt sich an einer konkreten Fragestellung: Soll untersucht werden, ob eine vegetarische Lebensweise die Lebenserwartung erhöht, bestehen prinzipiell zwei Wege. Man könnte ein Verzeichnis kürzlich verstorbener Personen auswerten und vergleichen, wie alt Vegetarier im Vergleich zu Omnivoren geworden sind. Da nicht in den Prozess eingegriffen wurde, handelt es sich um eine **Beobachtungsstudie**. Alternativ ließe sich (zumindest theoretisch) eine Stichprobe von $1000$ Personen ziehen und per Zufall in zwei Gruppen aufteilen: Die eine Gruppe ernährt sich fortan rein vegetarisch, die andere omnivor, und nach Jahrzehnten vergleicht man die Lebenserwartung. Ein solcher aktiver, kontrollierter Eingriff mit zufälliger Gruppenzuteilung ist ein **randomisiertes Experiment**.

```mermaid
flowchart TD
    ERH["Erhebung<br/>Informationsbeschaffung"] --> BEOB["Beobachtungsstudie<br/>Kein aktiver Eingriff · reine Beobachtung"]
    ERH --> EXP["Randomisiertes Experiment (RCT)<br/>Aktiver Eingriff · zufällige Zuteilung"]
    BEOB --> RETRO["Retrospektiv<br/>Blick in die Vergangenheit<br/>(z. B. Case-Control Study)"]
    BEOB --> QUER["Querschnittstudie<br/>Momentaufnahme zu<br/>einem Stichtag"]
    BEOB --> PROSP["Prospektiv<br/>Beobachtung in die Zukunft<br/>(z. B. Kohortenstudie)"]
    RETRO --> B_RES["Assoziation ✓ · Kausalität ✗<br/>Gefahr von Confounding"]
    QUER --> B_RES
    PROSP --> B_RES
    EXP --> E_RES["Assoziation ✓ · Kausalität ✓<br/>Störvariablen im Mittel ausgeglichen"]
```

Bei einer Beobachtungsstudie lässt sich nie vollständig ausschließen, dass eine nicht erfasste **Störvariable** (ein **Confounder**) für den beobachteten Zusammenhang verantwortlich ist. Im Ernährungsbeispiel könnten etwa deutlich mehr Vegetarier Nichtraucher sein als Omnivore, sodass der Unterschied in der Lebenserwartung eigentlich auf das Rauchverhalten zurückgeht. Ein anschauliches Alltagsbeispiel ist der statistische Zusammenhang zwischen Schuhgröße und Gehalt: Größere Füße gehen im Mittel mit höherem Gehalt einher, doch dahinter steht das Geschlecht als Confounder. Dieses Phänomen heißt **Confounding**.

Je nach zeitlichem Ablauf gliedern sich Beobachtungsstudien in drei Typen:

- **Querschnittstudie (*Cross-Sectional Study*):** An einer bestimmten Anzahl statistischer Einheiten werden zu einem festen Zeitpunkt ein oder mehrere Merkmale erfasst. Sie liefert eine Momentaufnahme zu einem Stichtag (z. B. eine Meinungsumfrage an einem bestimmten Tag).
- **Retrospektive Studie (z. B. *Case-Control Study*):** Man blickt in die Vergangenheit zurück und vergleicht eine Gruppe mit einem bestimmten Zustand (*Cases*, z. B. $100$ Personen mit Diabetes) mit einer Kontrollgruppe ohne diesen Zustand (*Controls*, $100$ Personen ohne Diabetes), um nach früheren Risikofaktoren wie dem langjährigen Zuckerkonsum zu suchen.
- **Prospektive Studie (z. B. Kohortenstudie / *Cohort Study*):** Personen werden zu Studienbeginn ausgewählt und über einen festgelegten Zeitraum in die Zukunft beobachtet. Die Gruppenzugehörigkeit wird dabei **nicht** zufällig zugeteilt, sondern anhand einer bereits bestehenden Exposition beobachtet — etwa Personen, die von sich aus täglich Aspirin einnehmen, gegenüber einer Kontrollgruppe ohne regelmäßige Einnahme, um nach fünf Jahren den Anteil an Herzinfarkten zu vergleichen. Solche Studien sind zeitaufwendig, kostspielig und leiden unter dem Verlust von Teilnehmenden (*Dropouts*), liefern durch die systematische Datenerhebung aber in der Regel zuverlässigere Ergebnisse als retrospektive Studien.

> [!warning] Assoziation ist keine Kausalität
> Auch eine sorgfältig geplante prospektive Kohortenstudie bleibt eine Beobachtungsstudie. Nehmen Personen mit bereits erhöhtem Herzinfarktrisiko häufiger Aspirin ein als gesunde Personen, verzerrt dieser Confounder den Gruppenvergleich. Bekannte Störvariablen wie Alter oder Vorerkrankungen lassen sich zwar statistisch berücksichtigen, unbekannte oder nicht erfasste Confounder bleiben jedoch bestehen. Für den Nachweis einer Ursache-Wirkungs-Beziehung ist daher ein **randomisiertes Experiment** erforderlich.

Bei einem **randomisierten Experiment** (*Randomized Controlled Trial*, RCT) werden die Untersuchungseinheiten zufällig auf Behandlungs- und Kontrollgruppe verteilt (**Randomisierung**). Dadurch verteilen sich sowohl bekannte als auch unbekannte Störvariablen im Mittel gleichmäßig auf beide Gruppen und scheiden als systematische Erklärung für Gruppenunterschiede aus. In der Praxis setzen jedoch ethische und praktische Grenzen dem Experiment Schranken: Man kann niemanden zufällig dazu verpflichten, lebenslang zu rauchen. Entsprechend stützte sich das Wissen über die Gesundheitsschäden des Rauchens jahrzehntelang auf Beobachtungsstudien.

## Stichprobenziehung und Repräsentativität

Eine **[[statistics-basics-and-scales#Grundgesamtheit, Stichprobe und Inferenz|Vollerhebung]]**, bei der jedes Element der Grundgesamtheit untersucht wird, ist nur selten möglich oder wirtschaftlich sinnvoll. Stattdessen zieht man eine Teilmenge vom Umfang $n$, die **Stichprobe**. Damit Ergebnisse aus der Stichprobe per statistischer Inferenz auf die Grundgesamtheit übertragen werden können, muss die Stichprobe **repräsentativ** sein — also ein möglichst unverzerrtes Abbild der Grundgesamtheit bezüglich der interessierenden Merkmale liefern. Entscheidend dafür ist nicht die schiere Größe der Stichprobe, sondern das **Auswahlverfahren**.

> [!info] Einfache Zufallsstichprobe (*Simple Random Sample*)
> Besitzt **jede Teilmenge** der Grundgesamtheit mit $n$ Elementen exakt dieselbe Wahrscheinlichkeit, als Stichprobe gezogen zu werden, handelt es sich um eine einfache Zufallsstichprobe.
>
> Es genügt ausdrücklich **nicht**, dass lediglich jedes einzelne Element dieselbe Auswahlwahrscheinlichkeit besitzt — auch jede Kombination von $n$ Elementen muss dieselbe Chance haben, gemeinsam gezogen zu werden.

> [!example]- Schulbeispiel: Einfache Zufallsstichprobe vs. Cluster-Stichprobe
> Eine Schule umfasst $10$ Klassen mit jeweils genau $30$ Schülern (insgesamt $300$ Schüler), aus denen eine Stichprobe vom Umfang $n = 30$ gezogen werden soll:
>
> - **Verfahren A (Cluster):** Man wählt zufällig eine einzige Klasse aus und befragt alle $30$ Schüler dieser Klasse.
> - **Verfahren B (Einfache Zufallsstichprobe):** Alle $300$ Namen kommen auf Lose in eine Urne, aus der gründlich gemischt $30$ Lose gezogen werden.
>
> In beiden Verfahren hat jeder einzelne Schüler exakt dieselbe Wahrscheinlichkeit von $1/10$, in die Stichprobe zu gelangen. Dennoch ist **nur Verfahren B** eine einfache Zufallsstichprobe: Bei Verfahren A besitzen alle Kombinationen aus Schülern verschiedener Klassen die Auswahlwahrscheinlichkeit $0$, sodass die Vielfalt der gesamten Schule schlechter abgebildet wird.

Neben der einfachen Zufallsstichprobe kommen in der Praxis weitere Verfahren zum Einsatz, um die Erhebung praktikabler zu machen oder bestimmte Teilgruppen gezielt abzudecken:

| Verfahren | Vorgehen | Typischer Einsatz / Besonderheit |
| :--- | :--- | :--- |
| **Einfache Zufallsstichprobe** (*Simple Random Sample*) | Jede $n$-elementige Teilmenge hat dieselbe Ziehungswahrscheinlichkeit (Urnenmodell). | Standardreferenz für Repräsentativität; setzt eine vollständige Auswahlliste voraus. |
| **Stratifizierte (geschichtete) Zufallsstichprobe** | Grundgesamtheit wird in disjunkte Schichten (*Strata*, z. B. Geschlecht, Altersgruppen) zerlegt; aus jeder Schicht wird eine einfache Zufallsstichprobe gezogen. | Proportional oder disproportional möglich (z. B. bei $10\,\%$ Linkshändern gezielt je $50$ Links- und Rechtshänder ziehen, um seltene Gruppen gut abzudecken). |
| **Cluster-Stichprobe** | Grundgesamtheit wird in natürliche Einheiten (*Cluster*, z. B. Schulen, Krankenhäuser, Stadtteile) geteilt; man zieht zufällig einige Cluster und erhebt darin **alle** Elemente vollständig. | Praktikabel, wenn keine Gesamtliste der Einzelelemente vorliegt (z. B. alle Blinddarm-Operationen in zufällig gewählten Krankenhäusern). |
| **Quotenauswahl** (*Quota Sampling*) | Nicht rein zufällig: Ein Quotenplan schreibt exakte Anteile nach bekannten Merkmalen der Grundgesamtheit vor (z. B. $52\,\%$ Frauen, $48\,\%$ Männer; gekreuzt mit Altersklassen und Bundesland). | Schnell, kostengünstig und ohne Adressregister (häufig in Wahlumfragen); verhindert extreme Rücklauf-Ungleichgewichte. |

> [!tip] Stichprobenziehung und Stichprobenfehler in JMP (Blatt 02)
> In JMP lassen sich die Zufallsverfahren direkt über `Tables > Subset` nachvollziehen (wie in Blatt 02 am Datensatz `Big Class.jmp` mit $40$ Personen als Grundgesamtheit und Zielgröße `height` mit Parameter $\mu$):
>
> - **Einfache Zufallsstichprobe:** `Tables > Subset` mit `Randomly select` und `Sample size` (z. B. $n = 10$). Die Abweichung $\bar{x} - \mu$ zeigt den unvermeidbaren **[[statistics-basics-and-scales#Stichprobenfehler und systematische Fehler|zufälligen Stichprobenfehler]]**.
> - **Stratifizierte Stichprobe:** Zusätzlich die Option `Stratify` aktivieren (z. B. nach `gender`, je $5$ Personen pro Geschlecht), um die Gruppenanteile stabil zu halten.
> - **Cluster-Stichprobe:** Eine natürliche Gruppe (z. B. eine zufällig ausgeloste Altersstufe) über `Rows > Row Selection > Select Where` markieren und per `Tables > Subset` vollständig übernehmen. Da Körpergröße stark vom Alter abhängt, können einzelne Alters-Cluster deutlich vom Gesamtmittel $\mu$ abweichen.

## Typische Verzerrungen bei der Datenerhebung (Bias)

Selbst eine große Stichprobe führt zu falschen Schlüssen, wenn die Erhebungsmethode eine **systematische Verzerrung (Bias)** erzeugt. Vor jeder Analyse sollte daher geprüft werden, wie die Daten zustande kamen und welche der folgenden Fehlerquellen vorliegen könnten:

| Verzerrungsart | Mechanismus | Beispiel aus der Praxis |
| :--- | :--- | :--- |
| **Self Selection Bias** | Teilnehmende wählen sich selbst zur Befragung aus; Personen mit starkem Interesse oder extremer Meinung sind überrepräsentiert. | Freiwillige Online-Umfrage auf einem Nachrichtenportal zu schärferen Grenzkontrollen. |
| **Coverage Bias** | Der Stichprobenrahmen deckt die eigentliche Zielbevölkerung nicht vollständig ab. | US-Präsidentschaftswahl 1936: Befragung über Telefon- und Automobilregister erfasste in der Wirtschaftskrise überproportional wohlhabende, konservativere Bürger. |
| **Non-Response Bias** | Selbst bei einer Zufallsstichprobe verweigern bestimmte Gruppen systematisch die Teilnahme. | Personen mit sehr hohem Einkommen, wenig Freizeit oder sensiblen Verhaltensweisen (z. B. Drogenkonsum) fehlen im Datensatz. |
| **Response Bias / Soziale Erwünschtheit** | Nicht die Auswahl, sondern das Antwortverhalten ist verzerrt: Befragte antworten gesellschaftlich erwünscht statt wahrheitsgemäß. | Fragen zu normativ aufgeladenen Themen wie Umweltschutz, Alkoholkonsum oder Wahlentscheidungen. |
| **Survivorship Bias** | Es werden nur Einheiten betrachtet, die einen Auswahlprozess „überlebt“ haben; Gescheiterte bleiben unsichtbar. | Untersuchung von Erfolgsfaktoren ausschließlich anhand heute erfolgreicher DAX-Konzerne. |
| **Convenience Sampling** | Daten werden aus Bequemlichkeit dort erhoben, wo Personen am leichtesten erreichbar sind. | Befragung von Studierenden auf dem Campus — homogen in Alter und Bildung, nicht auf die Gesamtbevölkerung übertragbar. |

## Datenbereinigung und Datenqualität (Data Pre-processing)

Rohdaten aus der Praxis sind fast nie unmittelbar auswertbar. Bevor Kennzahlen berechnet oder [[univariate-and-bivariate-plots|Graphiken]] erstellt werden, müssen Fehler systematisch identifiziert und behoben werden.

```mermaid
flowchart LR
    IMP["1. Import<br/>File &gt; Open<br/>(Import Wizard)"] --> DUP["2. Duplikate<br/>Select Duplicate Rows<br/>&amp; Delete Rows"]
    DUP --> UNPL["3. Unplausible Werte<br/>Korrigieren oder<br/>als fehlend leeren"]
    UNPL --> FMT["4. Format &amp; Text<br/>Einheiten, Kommentare,<br/>Dezimaltrennzeichen"]
    FMT --> CAT["5. Kategorien<br/>Cols &gt; Recode &amp;<br/>Value Order prüfen"]
    CAT --> TYP["6. Datentyp setzen<br/>Column Info: Numeric /<br/>Continuous, Ordinal"]
    TYP --> ANA["7. Analyse<br/>Analyze &gt; Distribution"]
```

Im Lehrbuch werden fünf wiederkehrende Problemklassen bei Rohdaten unterschieden:

1. **Duplikate:** Exakt identische Zeilen für dieselbe Untersuchungseinheit entstehen häufig beim Zusammenführen von Datenbanken und verzerren sowohl Häufigkeiten als auch [[dispersion-and-shape#Varianz und Standardabweichung|Varianzen]]. In JMP werden sie über `Rows > Row Selection > Select Duplicate Rows` markiert und per Rechtsklick (`Delete Rows`) entfernt.
2. **Fehlende Werte (*Missing Values*):** In größeren Studien fehlen fast immer einzelne Angaben, etwa bei sensiblen Fragen. Numerische fehlende Werte werden systemintern als Punkt bzw. `NaN` dargestellt, kategoriale als leere Zelle. Ein pauschales Löschen unvollständiger Zeilen verursacht Informationsverlust und führt zu Verzerrungen, sobald Werte systematisch fehlen (z. B. fehlende Einkommensangaben bei Spitzenverdienern). Für den fundierten Ersatz fehlender Einträge stehen Verfahren der **Data Imputation** zur Verfügung.
3. **Unsinnige und unplausible Angaben:** Werte außerhalb des physikalisch oder biologisch Möglichen — etwa ein Alter von $320$ Jahren oder ein negatives Körpergewicht — müssen korrigiert oder, wenn der wahre Wert nicht eindeutig rekonstruierbar ist, gelöscht und damit als fehlend markiert werden.
4. **Formatfehler:** Tragen Befragte oder Bearbeitende Maßeinheiten direkt in die Datenzellen ein (z. B. `"75 kg"` oder `"3500 EUR"`) oder hinterlassen Textkommentare (`"keine Angabe"`, `"Hier geht es weiter!"`), interpretiert die Statistik-Software die gesamte Spalte als kategorialen Text (`Character`, rotes Balken-Symbol). Numerische Berechnungen wie [[location-and-quantiles#Arithmetisches Mittel|Mittelwerte]] sind dann nicht möglich.
5. **Dezimaltrennzeichen und Datumsformat:** Da kein weltweiter Standard für Dezimaltrennzeichen (Komma vs. Punkt) und Datumsformate (Tag-Monat-Jahr vs. Monat-Tag-Jahr) existiert, führen Abweichungen zwischen Datei und Software-Voreinstellung beim Import zu fehlerhaften Werten oder Textspalten. Zeit-, Datums- und Dezimalspalten müssen deshalb direkt nach dem Import kontrolliert werden.

In der praktischen Arbeit mit größeren Umfragedatensätzen (wie `Studierendenumfrage_gross.xlsx` in Blatt 02) treten zusätzlich **uneinheitliche Schreibweisen** in kategorialen Spalten auf, die sich in JMP effizient über `Cols > Recode` zusammenfassen lassen. Außerdem sollte bei ordinalen Variablen (wie einer Bewertungsskala in der Spalte `Mensa` von *sehr schlecht* bis *sehr gut*) kontrolliert werden, ob JMP die Ausprägungen alphabetisch statt in ihrer inhaltlichen Rangfolge anzeigt — die korrekte Reihenfolge wird über [[jmp-basics#Spalten-, Zeilen- und Tabelleneigenschaften|Column Info und Value Order]] (`Column Info > Column Properties > Value Order`) festgelegt.

> [!warning] Reihenfolge bei der Umstellung auf `Numeric` in JMP
> Enthält eine als `Character` importierte Zahlenspalte noch Einheiten (`"3500 EUR"`), Textkommentare (`"keine Angabe"`) oder falsche Dezimaltrennzeichen (`"3100,50"`), müssen diese Zellen **zuerst** bereinigt werden, bevor in `Column Info` der `Data Type` auf `Numeric` und der `Modeling Type` auf `Continuous` umgestellt wird. Stellt man den Datentyp vor der Bereinigung um, kann JMP die nicht rein numerischen Zeichenketten nicht als Zahlen parsen und überschreibt sie mit fehlenden Werten — gültige Messwerte gehen dadurch unwiederbringlich verloren.

> [!example]- Schrittweise Datenbereinigung in JMP (`CustomerData.xlsx`)
> Im Lehrbuch-Beispiel 1.4.3 wird eine Kundenzufriedenheitsbefragung mit elf Zeilen (`ID`, `Geschlecht`, `Alter`, `Einkommen`, `Zufriedenheit`) in vier Schritten bereinigt:
>
> 1. **Import:** Datei über `File > Open` im Excel Import Wizard öffnen und prüfen, ob die Spaltenköpfe korrekt erkannt werden.
> 2. **Duplikate entfernen:** Kunde `ID 5` ist in Zeile $5$ und Zeile $11$ doppelt erfasst. Über `Rows > Row Selection > Select Duplicate Rows` markiert JMP die redundante Zeile $11$, die per Rechtsklick (`Delete Rows`) gelöscht wird.
> 3. **Unplausible Werte leeren:** In Zeile $6$ steht beim `Alter` der Tippfehler `"320"`. Da sich nicht sicher sagen lässt, ob $32$ oder $20$ gemeint war, wird die Zelle geleert.
> 4. **Format bereinigen und Typ umstellen:** `Einkommen` wurde wegen Einträgen wie `"3500 EUR"`, `"keine Angabe"` und `"3100,50 EUR"` als kategorial (rotes Balken-Symbol) importiert. Nach dem Entfernen der Währungszusätze und Textangaben sowie dem Anpassen des Dezimaltrennzeichens (`"3100.50"`) wird per Rechtsklick auf den Spaltenkopf unter `Column Info` zuerst `Data Type` auf `Numeric` und `Modeling Type` auf `Continuous` gesetzt. Danach erscheint das blaue Dreieck-Symbol, und Kennzahlen wie das mittlere Einkommen lassen sich berechnen.

---

> [!question]- Ein Unternehmen beobachtet $2000$ Beschäftigte über ein Jahr und stellt fest, dass Mitarbeitende, die freiwillig überwiegend im Homeoffice arbeiten, im Mittel weniger Krankheitstage aufweisen als Mitarbeitende im Büro. Warum genügt dieses Ergebnis trotz großer Stichprobe nicht für einen Kausalbeweis — und wie müsste das Studiendesign geändert werden?
> Trotz großer Stichprobe handelt es sich um eine **Beobachtungsstudie** ohne **Randomisierung**: Die Beschäftigten wählen ihre Arbeitsform selbst. Dadurch können **Confounder** wirken — etwa dass bestimmte Berufsgruppen, jüngere Teams oder Personen mit flexibleren Rahmenbedingungen häufiger Homeoffice wählen und zugleich seltener ausfallen (oder leichte Erkrankungen im Homeoffice nicht als Krankheitstag melden). Bekannte Störvariablen lassen sich zwar statistisch berücksichtigen, unbekannte jedoch nicht. Für einen Kausalbeweis wäre ein **randomisiertes Experiment (RCT)** erforderlich, bei dem die Zuteilung zu Homeoffice- und Bürogruppe per Zufall erfolgt.

> [!question]- Aus den $40$ Personen in `Big Class.jmp` wird per Würfel eine Altersstufe gezogen, und alle Personen dieses Alters bilden die Stichprobe. Warum handelt es sich dabei nicht um eine einfache Zufallsstichprobe — und welche Verzerrung droht bei der Schätzung der mittleren Körpergröße $\mu$?
> Es handelt sich um eine **Cluster-Stichprobe** (Altersstufen als natürliche Cluster). Selbst wenn jede Altersstufe mit gleicher Wahrscheinlichkeit gewürfelt wird, haben alle Kombinationen von Personen aus **verschiedenen** Altersstufen die Auswahlwahrscheinlichkeit $0$ — die Definition der einfachen Zufallsstichprobe ist damit verletzt. Da die Körpergröße stark mit dem Alter zusammenhängt, liefert eine einzelne Altersstufe (z. B. nur 12-Jährige oder nur 17-Jährige) eine stark von $\mu$ abweichende, für diese Altersgruppe systematisch nach unten oder oben verschobene Schätzung; bei ungleich großen Clustern ist die ungewichtete Cluster-Auswahl zudem selbst im Erwartungswert verzerrt.

> [!question]- Eine Marktforschungsstudie zur Kundenzufriedenheit befragt ausschließlich Kundinnen und Kunden, die dem Unternehmen seit mindestens fünf Jahren treu sind, und schließt zusätzlich alle Zeilen aus, in denen das Haushaltseinkommen nicht angegeben wurde. Welche zwei Verzerrungsmechanismen greifen hier ineinander, und warum löst ein größerer Stichprobenumfang das Problem nicht?
> Durch die Beschränkung auf langjährige Stammkunden entsteht ein **Survivorship Bias** (unzufriedene Personen haben längst gekündigt und fehlen im Datensatz). Das pauschale Löschen aller Zeilen ohne Einkommensangabe verstärkt zusätzlich einen **Non-Response Bias**, falls bestimmte Gruppen (etwa Spitzenverdiener) die Frage systematisch verweigern. Beide Fehler sind systematische Verzerrungen (Bias), die durch die Erhebungs- und Bereinigungslogik verursacht werden — eine größere Stichprobe verkleinert allein den zufälligen Stichprobenfehler, lässt beide Verzerrungen aber unverändert bestehen.
