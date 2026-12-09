# 30 · LORAN-C

Quelle: [TSF Kapitel 6](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/06_funknavigation.tex) · Eigenständiges Lehrskript.

## 30_01 — Ein historisches Langwellensystem

Duration: 59
Visual: e30_intro
### Animation

Schematische Karte mit Master M und Slaves W, X und Y; von jedem Sender laufen nacheinander Pulsgruppen als Kreiswellen aus; ein Empfänger dazwischen. Rechts die Kernpunkte mit dem Hinweis „historisch“.

### Voice-over

LORAN-C ist ein historisches System. Das US-amerikanische Netz wurde zweitausendzehn stillgelegt. Wir behandeln es trotzdem, weil es ein wichtiges Beispiel für ein Prinzip ist: Navigation mit Zeitdifferenzen. LORAN-C arbeitet mit synchronisierten Langwellensendern auf hundert Kilohertz. Eine Kette besteht aus einem Hauptsender, dem Master, und mehreren Nebensendern, den Slaves. Die Nebensender werden häufig mit W, X, Y und Z bezeichnet. Die Sender strahlen definierte Pulsgruppen aus, sogenannte Bursts. Der Empfänger misst nicht die Laufzeit zu einem einzelnen Sender, denn er kennt den genauen Sendezeitpunkt nicht. Er misst die Zeitunterschiede zwischen den Empfangszeitpunkten der verschiedenen Sender. Die Vorlesung nennt Reichweiten von ungefähr fünfhundert bis dreitausend Seemeilen.

## 30_02 — Konstante Zeitdifferenz ergibt eine Hyperbel

Duration: 66
Visual: e30_hyperbola
### Animation

Zwei Sender als Brennpunkte; ein Punkt wandert auf einer Hyperbel, die Abstände r₁ und r₂ ändern sich, ihre Differenz bleibt konstant (Zahlenwerte in Zeichnungseinheiten). Danach erscheint eine ganze Schar von Hyperbeln mit der Mittelsenkrechten für Δt = 0.

### Voice-over

Warum entstehen Hyperbeln? Nehmen wir zwei Sender, die gleichzeitig senden. Eine Zeitdifferenz zwischen den Empfangszeitpunkten bedeutet, mit c null multipliziert, eine Entfernungsdifferenz. Der Empfänger ist vom einen Sender um einen bestimmten Betrag weiter entfernt als vom anderen. Alle Punkte, für die die Differenz der Abstände zu zwei festen Punkten konstant ist, bilden genau eine Hyperbel. Die beiden Sender sind ihre Brennpunkte. Seht ihr den wandernden Punkt? Beide Abstände ändern sich, aber ihre Differenz bleibt gleich. Für jede andere Zeitdifferenz gibt es eine andere Hyperbel. So entsteht eine ganze Schar von Standlinien. Auf der Mittelsenkrechten zwischen den Sendern ist die Differenz null. Je größer die Zeitdifferenz, desto näher rückt die Hyperbel an den näheren Sender heran.

## 30_03 — Zwei Standlinien, ein Ort

Duration: 54
Visual: e30_fix
### Animation

Master und zwei Slaves; die Hyperbel aus der Messung Master–X und die aus Master–Y erscheinen nacheinander, ihr Schnittpunkt wird als Position markiert.

### Voice-over

Eine Zeitdifferenz liefert nur eine Standlinie, genauso wie eine einzelne Peilung beim NDB. Für einen Ort brauchen wir eine zweite. Deshalb arbeitet der Master mit mehreren Slaves zusammen. Die Zeitdifferenz zwischen Master und Slave X liefert die erste Hyperbel. Die Zeitdifferenz zwischen Master und Slave Y liefert eine zweite Hyperbel mit anderen Brennpunkten. Der Schnitt der beiden hyperbolischen Standlinien ist die Position. Das ist dasselbe Prinzip wie bei der Kreuzpeilung, nur mit gekrümmten Linien. Ein Sender kann übrigens Mitglied mehrerer Ketten sein und dabei in der einen Kette Master und in der anderen Slave sein.

## 30_04 — Laufzeiten und Verzögerungen

Duration: 90
Visual: e30_equations
### Animation

Zeitachse ab Mastersendung: Master sendet, Slave empfängt nach τ_BTT, sendet nach zusätzlichem τ_CD; der Empfänger misst T_M und T_X. Darunter die Geometrie mit Basislinie; rechts die drei Gleichungen und das Zahlenbeispiel 10 ms.

### Voice-over

In der Praxis senden Master und Slave nicht gleichzeitig. Der Slave empfängt zuerst das Mastersignal. Das braucht die Baseline Travel Time, Tau BTT, also die Laufzeit entlang der Basislinie zwischen beiden Sendern. Danach wartet der Slave zusätzlich eine Codierverzögerung, das Coding Delay Tau CD, und sendet erst dann. Beide Empfangszeiten zählen wir hier ab dem Sendezeitpunkt des Masters. Für den Empfänger gilt: Die Entfernung zum Master ist R M gleich c null mal T M. Die Entfernung zum Slave ist R X gleich c null mal Klammer T X minus Tau BTT minus Tau CD, denn in dieser Zeit war das Slave-Signal noch gar nicht zum Empfänger unterwegs. Die Differenz ist R X minus R M gleich c null mal Klammer T X minus T M minus Tau BTT minus Tau CD. Messbar ist nur diese Differenz, und nur nach Abzug der bekannten Verzögerungen. Ein Zahlenbeispiel der Vorlesung verwendet für Tau BTT plus Tau CD zusammen zehn Millisekunden.

## 30_05 — Bursts und Trägerzyklen

Duration: 67
Visual: e30_burst
### Animation

Pulsgruppe aus acht Pulsen; ein Puls wird vergrößert mit Hüllkurve und etwa 27 Trägerzyklen; Markierung am Nulldurchgang der dritten Schwingung; ein Zyklus Versatz ergibt 10 µs bzw. 3 km.

### Voice-over

Wie misst der Empfänger die Zeitpunkte genau? Eine LORAN-C-Pulsgruppe besteht typischerweise aus acht Einzelpulsen. Jeder Einzelpuls enthält etwa siebenundzwanzig Trägerzyklen. Bei hundert Kilohertz dauert ein Zyklus zehn Mikrosekunden. Die Hüllkurve steigt an und klingt wieder ab. Der Empfänger kann die Zeitverschiebung zum Beispiel am Nulldurchgang der dritten Sinusschwingung bestimmen oder über die Phasendifferenz. Der dritte Zyklus liegt früh im Puls, also bevor später eintreffende, reflektierte Anteile die Form stark verfälschen. Doch was passiert, wenn der Empfänger den falschen Zyklus erwischt? Dann liegt er um genau eine Periode daneben, also um zehn Mikrosekunden. Mit c null multipliziert sind das rund drei Kilometer Entfernungsfehler. Genau diesen Wert nennt die Vorlesung für den Verlust oder die falsche Zuordnung des ersten Sendezyklus.

## 30_06 — Ketten, Technik und Fehler

Duration: 62
Visual: e30_chains
### Animation

Schematische Lage der Sender Værlandet, Sylt, Lessay und Soustons; zwei Ketten als farbige Dreiecke, Sylt und Lessay gehören zu beiden. Rechts Technikdaten und Fehlerquellen.

### Voice-over

Einige technische Lehrwerte: Der Träger hat hundert Kilohertz, verwendet wird Impulsamplitudenmodulation, die Polarisation ist vertikal. Die Impulsleistungen liegen um ein Megawatt, die Antennen sind um dreihundert Meter hoch. In Europa gab es zum Beispiel eine Kette mit Sylt, Lessay und Værlandet und eine weitere mit Lessay, Soustons und Sylt. Sylt und Lessay gehören also zu beiden Ketten. Die Lage auf der Skizze ist nur schematisch. Welche Fehler treten auf? Erstens Mehrwegeausbreitung. Zweitens eine veränderliche Ausbreitungsgeschwindigkeit: Über Land, Schnee, Süßwasser und salzhaltigem Meer läuft die Welle unterschiedlich schnell. Das verschiebt die gemessene Zeitdifferenz und damit die Hyperbel. Drittens die falsche Zykluszuordnung, die wir gerade mit drei Kilometern beziffert haben.

## 30_07 — Von LORAN-A bis zur Abschaltung

Duration: 51
Visual: e30_history
### Animation

Zeitstrahl mit den Stationen der Entwicklung: LORAN-A im Zweiten Weltkrieg, LORAN-B experimentell, LORAN-C 1957 und 1958, Entscheidung 1974, Ankündigung 2009, Abschaltung am 1. September 2010.

### Voice-over

Ein kurzer Blick auf die Geschichte, wie sie die Vorlesung beschreibt. LORAN-A wurde im Zweiten Weltkrieg entwickelt. LORAN-B blieb experimentell. LORAN-C war in den USA ab neunzehnhundertsiebenundfünfzig einsatzbereit und wurde seit neunzehnhundertachtundfünfzig von der US Coast Guard betrieben. Nach einer Entscheidung von neunzehnhundertvierundsiebzig ersetzte es schrittweise LORAN-A. Zweitausendneun wurde die Abschaltung angekündigt. Am ersten September zweitausendzehn stellte die letzte Station der US-Küstenwache in Caribou, Maine, den Betrieb ein. Merkt euch vor allem das Prinzip der Zeitdifferenzmessung. Laufzeiten und gemeinsame Zeitfehler begegnen uns bei der Satellitennavigation in anderer Form wieder.

## 30_08 — Kontrollfrage: Hyperbel und Zyklus

Duration: 50
Visual: e30_quiz
### Animation

Zwei Fragen mit Denkpause und Lösung: Warum Hyperbeln? Welcher Fehler bei falscher Zykluszuordnung?

### Voice-over

Zwei Kontrollfragen zu LORAN-C. Erstens: Warum sind die Standlinien Hyperbeln und keine Kreise? Weil der Empfänger keine absolute Laufzeit misst, sondern eine Zeitdifferenz zwischen zwei Sendern. Eine konstante Zeitdifferenz bedeutet eine konstante Entfernungsdifferenz, und die Punkte mit konstanter Entfernungsdifferenz zu zwei Brennpunkten bilden eine Hyperbel. Zweitens: Der Empfänger ordnet den Trägerzyklus falsch zu und liegt eine Periode daneben. Wie groß ist der Fehler? Eine Periode bei hundert Kilohertz sind zehn Mikrosekunden, mit c null multipliziert rund drei Kilometer. Ein kleiner Zeitfehler wird also zu einem großen Ortsfehler.

## 30_09 — Nächste Folge: ILS und VASI

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal landen wir: Zwei Töne mit neunzig und hundertfünfzig Hertz führen das Flugzeug seitlich und vertikal genau zur Landebahn.
