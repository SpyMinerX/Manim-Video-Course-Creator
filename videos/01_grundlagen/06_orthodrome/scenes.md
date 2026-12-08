# 06 · Orthodrome, Loxodrome und WGS 84

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 06_01 — Zwei Wege auf einer Kugel

Duration: 45
Visual: routes

### Animation

Tatsächlich berechnete slerp-Kurve und Breitenkreis-Loxodrome auf Mercator-Gitter; gleiche Endpunkte.

### Voice-over

Ein Großkreis entsteht durch den Schnitt einer Kugel mit einer Ebene durch ihren Mittelpunkt. Die kürzere Verbindung zweier nicht antipodaler Punkte auf diesem Kreis ist die Orthodrome. Sie ist auf dem Kugelmodell die kürzeste Verbindung. Eine Loxodrome schneidet dagegen alle Meridiane unter konstantem Kurswinkel. Auf der Mercatorkarte erscheint sie als Gerade, auf der Kugel ist sie im Allgemeinen länger. Wir betrachten zwei Punkte gleicher Breite: Die Loxodrome verläuft entlang des Breitenkreises, die Orthodrome biegt polwärts ab.

## 06_02 — Die Großkreisentfernung

Duration: 53
Visual: distance

### Animation

Formel schrittweise, JFK/LHR-Koordinaten und Ergebnis. Radiant sichtbar hervorheben.

### Voice-over

Wir beschreiben beide Orte durch Breite und Länge. Der sphärische Kosinussatz liefert den Mittelpunktswinkel Sigma. Innerhalb des Arkuskosinus stehen das Produkt der beiden Breitensinus und das Produkt der beiden Breitenkosinus mit dem Kosinus der Längendifferenz. Die Bogenlänge ist Erdradius mal Sigma, wobei Sigma im Bogenmaß eingesetzt wird. Für JFK nach London Heathrow verwenden wir die Koordinaten aus der Mitschrift. Mit dem Äquatorradius als Kugelradius ergibt sich ungefähr null Komma acht sieben acht drei Radiant und damit fünftausendsechshundertzwei Kilometer oder dreitausendfünfundzwanzig Seemeilen. Das ist eine Modellrechnung, keine operationelle Flugplanung.

## 06_03 — Vom Kugelmodell zum Referenzellipsoid

Duration: 44
Visual: ellipsoid

### Animation

Kreis zu deutlich abgeplattetem Ellipsoid transformieren; a, c, f und WGS-84-Werte; Datum als Bezugsrahmen.

### Voice-over

Die Erde ist keine perfekte Kugel. WGS vierundachtzig verwendet ein Referenzellipsoid mit der großen Halbachse sechs Millionen dreihundertachtundsiebzigtausend einhundertsiebenunddreißig Metern und einer kleineren polaren Halbachse. Die Abplattung f ist die Differenz der Halbachsen geteilt durch die große Halbachse. Für WGS vierundachtzig ist sie ungefähr eins zu zweihundertachtundneunzig. Ein Kartendatum definiert darüber hinaus die Zuordnung des Modells zur Erde. Unterschiedliche Bezugssysteme können deshalb für denselben Ort unterschiedliche Koordinaten liefern. Die Abplattung in unserer Grafik ist stark übertrieben.

## 06_04 — Rechenübung: Nürnberg – Hof

Duration: 48
Visual: exercise

### Animation

Koordinaten, Dezimalwerte und Ergebnis nach Denkpause; kurzer Ausblick auf Druckmessung.

### Voice-over

Zum Abschluss rechnet ihr die Entfernung Nürnberg nach Hof. Die beiden Positionen stehen in Grad und Dezimalminuten. Wandelt zuerst die Minuten in Dezimalgrad um. Setzt anschließend beide Breiten und die Längendifferenz in den sphärischen Kosinussatz ein. Haltet das Video an und rechnet selbst. Die Kontrolle: Der Mittelpunktswinkel beträgt ungefähr null Komma neun drei fünf Grad. In Radiant sind das etwa null Komma null eins sechs drei. Daraus folgen mit unserem Kugelradius rund einhundertvier Kilometer beziehungsweise sechsundfünfzig Komma zwei Seemeilen.


## 06_05 — Warum das Skalarprodukt den Großkreiswinkel liefert

Duration: 85
Visual: dot_derivation

### Animation

Zwei Radiusvektoren, eingeschlossener Winkel; Einheitsvektor in kartesischen Komponenten, Skalarprodukt ausmultiplizieren.

### Voice-over

Wir können die Formel für die Großkreisentfernung direkt aus der Vektorgeometrie gewinnen. Jeder Ort auf der Kugel besitzt einen Radiusvektor. Normieren wir beide Vektoren auf die Länge eins, ist ihr Skalarprodukt gleich dem Kosinus des eingeschlossenen Winkels Sigma. Wir müssen also nur noch die Einheitsvektoren aus Breite und Länge zusammensetzen. Die x-Komponente lautet Kosinus Phi mal Kosinus Lambda, die y-Komponente Kosinus Phi mal Sinus Lambda und die z-Komponente Sinus Phi. Multiplizieren wir die entsprechenden Komponenten und addieren sie, können wir die beiden Terme mit den Längenwinkeln zusammenfassen. Dazu verwenden wir die trigonometrische Identität für den Kosinus einer Winkeldifferenz. Damit entsteht genau der sphärische Kosinussatz aus der Mitschrift. Der Arkuskosinus liefert den Mittelpunktswinkel. Multiplizieren wir ihn im Bogenmaß mit dem gewählten Radius, erhalten wir die Bogenlänge. Die Formel ist also eine Anwendung des Skalarprodukts, kein isolierter Merksatz.

## 06_06 — Kartendatum: gleiche Zahlen, anderer Ort

Duration: 78
Visual: datum_demo

### Animation

Zwei leicht versetzte Ellipsen mit je eigenem Ursprung und Referenzpunkt; gleiches Koordinatenpaar als unterschiedliche Punkte; nicht maßstäblich.

### Voice-over

Ein Referenzellipsoid legt zunächst eine geometrische Form fest. Ein geodätisches Datum beziehungsweise ein Bezugsrahmen legt außerdem fest, wie Koordinaten auf die reale Erde bezogen werden. Zeichnen wir zwei stark vereinfachte, leicht gegeneinander verschobene Ellipsoide. Derselbe Zahlenwert für Breite und Länge kann in unterschiedlichen Bezugssystemen einen anderen realen Punkt bezeichnen. Umgekehrt kann ein fester Ort in zwei Bezugssystemen verschiedene Zahlenwerte erhalten. In älteren Karten findet man etwa European neunzehnhundertfünfzig oder Massawa. Moderne satellitengestützte Navigation arbeitet häufig mit WGS vierundachtzig. Die Unterschiede in unserer Skizze sind absichtlich stark vergrößert; sie stellen keine konkreten Transformationsparameter dar. Für eine exakte Umrechnung sind die jeweiligen Bezugssysteme und geeignete Transformationsparameter erforderlich. Die praktische Konsequenz: Prüft bei Koordinaten immer die Einheit, die Reihenfolge der Werte und das geodätische Bezugssystem. Damit haben wir die geometrische Grundlage für die folgenden Navigationskapitel gelegt.

## 06_07 — Nächste Folge: Barometrische Instrumente

Duration: 12
Visual: teaser

### Animation

Großer Pfeil nach rechts mit dem Hinweis „Nächste Folge“; Titel der folgenden Folge als Überschrift.

### Voice-over

Mit Kapitel zwei beginnt die Instrumentenkunde: Wir leiten her, wie aus Luftdruck Höhe und Fahrt werden, von der Normalatmosphäre bis zum Höhenmesser.
