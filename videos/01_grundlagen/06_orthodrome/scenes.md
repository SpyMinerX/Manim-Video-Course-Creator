# 06 · Orthodrome, Loxodrome und WGS 84

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 06_01 — Zwei Wege auf einer Kugel

Duration: 45
Visual: routes

### Animation

Winkeltreues Mercator-Gitter (0° bis 60° N); tatsächlich berechnete Großkreiskurve und Breitenkreis-Loxodrome zwischen zwei Punkten auf 40° N.

### Voice-over

Ein Großkreis entsteht durch den Schnitt einer Kugel mit einer Ebene durch ihren Mittelpunkt. Die kürzere Verbindung zweier nicht antipodaler Punkte auf diesem Kreis ist die Orthodrome. Sie ist auf dem Kugelmodell die kürzeste Verbindung. Sie schneidet die Meridiane gewöhnlich unter wechselnden Winkeln. Eine Loxodrome schneidet dagegen alle Meridiane unter konstantem Winkel. Auf der Mercatorkarte erscheint sie als Gerade, auf der Kugel ist sie im Allgemeinen nicht die kürzeste Verbindung. Wir betrachten zwei Punkte gleicher Breite: Die Loxodrome verläuft entlang des Breitenkreises, die Orthodrome biegt polwärts ab.

## 06_02 — Die Großkreisentfernung

Duration: 60
Visual: distance

### Animation

Formel mit cos(λ2 − λ1) schrittweise, Umrechnung Grad in Radiant, JFK/LHR-Koordinaten, σ in Grad und Radiant, Ergebnis.

### Voice-over

Wir beschreiben beide Orte durch Breite und Länge. Der sphärische Kosinussatz liefert den Mittelpunktswinkel Sigma. Innerhalb des Arkuskosinus stehen das Produkt der beiden Breitensinus und das Produkt der beiden Breitenkosinus mit dem Kosinus der Längendifferenz. Die Bogenlänge ist Kugelradius mal Sigma, wobei Sigma im Bogenmaß eingesetzt wird. Wer Sigma in Grad erhält, multipliziert vorher mit Pi durch hundertachtzig. Für JFK nach London Heathrow verwenden wir die Dezimalkoordinaten aus der Mitschrift. Mit dem Äquatorradius als Kugelradius ergibt sich Sigma ungefähr fünfzig Komma drei zwei vier Grad, also null Komma acht sieben acht drei Radiant, und damit fünftausendsechshundertzwei Kilometer oder dreitausendfünfundzwanzig Seemeilen. Das ist eine Modellrechnung, keine operationelle Flugplanung.

## 06_03 — Vom Kugelmodell zum Referenzellipsoid

Duration: 59
Visual: ellipsoid

### Animation

Kreis zu deutlich abgeplattetem Ellipsoid transformieren; Halbachsen a = b und c; WGS-84-Werte für a, f und c = a(1 − f).

### Voice-over

Die Erde ist keine perfekte Kugel. Für präzisere Positionsangaben verwendet man Referenzellipsoide. Bei WGS vierundachtzig sind die beiden äquatorialen Halbachsen a und b gleich, nämlich sechs Millionen dreihundertachtundsiebzigtausend einhundertsiebenunddreißig Meter. Die Abplattung f ist die Differenz aus a und der polaren Halbachse c, geteilt durch a: genau eins durch zweihundertachtundneunzig Komma zwei fünf sieben zwei zwei drei fünf sechs drei. Daraus folgt c gleich a mal eins minus f, ungefähr sechs Millionen dreihundertsechsundfünfzigtausend siebenhundertzweiundfünfzig Meter. Die polare Halbachse ist also kürzer: a ist größer als c. Eine Skizze in den Vorlesungsunterlagen zeigt hier fälschlich das umgekehrte Zeichen. Die Abplattung in unserer Grafik ist stark übertrieben.

## 06_04 — Rechenübung: Nürnberg – Hof

Duration: 63
Visual: exercise

### Animation

Koordinaten in Grad und Dezimalminuten, Pause, Dezimalgrad beider Orte, Mittelpunktswinkel und Ergebnis.

### Voice-over

Zum Abschluss rechnet ihr die Entfernung Nürnberg nach Hof. Die beiden Positionen stehen in Grad und Dezimalminuten. Wandelt zuerst die Minuten in Dezimalgrad um. Setzt anschließend beide Breiten und die Längendifferenz in den sphärischen Kosinussatz ein. Haltet das Video an und rechnet selbst. Die Kontrolle: Nürnberg liegt bei neunundvierzig Komma vier neun neun Grad Breite und elf Komma null sieben acht Grad Länge, Hof bei fünfzig Komma zwei acht neun und elf Komma acht fünf fünf Grad. Der Mittelpunktswinkel beträgt ungefähr null Komma neun drei fünf Grad. In Radiant sind das etwa null Komma null eins sechs drei. Daraus folgen mit unserem Kugelradius rund einhundertvier Komma eins Kilometer beziehungsweise sechsundfünfzig Komma zwei Seemeilen.


## 06_05 — Warum das Skalarprodukt den Großkreiswinkel liefert

Duration: 76
Visual: dot_derivation

### Animation

Zwei Radiusvektoren, eingeschlossener Winkel; Einheitsvektor in kartesischen Komponenten, Skalarprodukt ausmultiplizieren.

### Voice-over

Wir können die Formel für die Großkreisentfernung direkt aus der Vektorgeometrie gewinnen. Jeder Ort auf der Kugel besitzt einen Radiusvektor. Normieren wir beide Vektoren auf die Länge eins, ist ihr Skalarprodukt gleich dem Kosinus des eingeschlossenen Winkels Sigma. Wir müssen also nur noch die Einheitsvektoren aus Breite und Länge zusammensetzen. Die x-Komponente lautet Kosinus Phi mal Kosinus Lambda, die y-Komponente Kosinus Phi mal Sinus Lambda und die z-Komponente Sinus Phi. Multiplizieren wir die entsprechenden Komponenten und addieren sie, können wir die beiden Terme mit den Längenwinkeln zusammenfassen. Dazu verwenden wir die trigonometrische Identität für den Kosinus einer Winkeldifferenz. Damit entsteht genau der sphärische Kosinussatz aus der Mitschrift. Der Arkuskosinus liefert den Mittelpunktswinkel. Multiplizieren wir ihn im Bogenmaß mit dem gewählten Radius, erhalten wir die Bogenlänge. Die Formel ist also eine Anwendung des Skalarprodukts, kein isolierter Merksatz.

## 06_06 — Kartendatum: gleiche Zahlen, anderer Ort

Duration: 70
Visual: datum_demo

### Animation

Zwei leicht versetzte Ellipsen mit je eigenem Ursprung und Referenzpunkt; gleiches Koordinatenpaar als unterschiedliche Punkte; nicht maßstäblich.

### Voice-over

Ein Referenzellipsoid legt zunächst eine geometrische Form fest. Ein geodätisches Kartendatum besteht aber nicht nur aus dieser Form, sondern auch aus der Lage und Orientierung des Ellipsoids gegenüber einem globalen Bezugsrahmen. Zeichnen wir zwei stark vereinfachte, leicht gegeneinander verschobene Ellipsoide. Derselbe Zahlenwert für Breite und Länge kann in unterschiedlichen Bezugssystemen einen anderen realen Punkt bezeichnen. Umgekehrt kann ein fester Ort in zwei Bezugssystemen verschiedene Zahlenwerte erhalten. Verschiedene historische und lokale Kartenbezugssysteme nutzen unterschiedliche Ellipsoide und Verschiebungen. Beispiele sind WGS vierundachtzig, Massawa und European neunzehnhundertfünfzig. Die Unterschiede in unserer Skizze sind absichtlich stark vergrößert; sie stellen keine konkreten Transformationsparameter dar. Für eine exakte Umrechnung sind die jeweiligen Bezugssysteme und geeignete Transformationsparameter erforderlich. Die praktische Konsequenz: Prüft bei Koordinaten immer die Einheit, die Reihenfolge der Werte und das geodätische Bezugssystem.

## 06_07 — Großkreise und Kleinkreise

Duration: 38
Visual: e06_circles

### Animation

Kugel in Schrägansicht mit Mittelpunkt; Äquator und ein Meridianpaar als Großkreise (grün), ein Breitenkreis bei 50° N als Kleinkreis (gelb) mit seinem Mittelpunkt auf der Erdachse; Rückseiten blass.

### Voice-over

Warum liegt die Orthodrome auf einem Großkreis? Schneiden wir die Kugel mit einer Ebene. Geht die Ebene durch den Kugelmittelpunkt, entsteht ein Großkreis. Schnittebenen, die nicht durch den Mittelpunkt verlaufen, erzeugen Kleinkreise. Der Äquator ist ein Großkreis. Zwei gegenüberliegende Meridiane bilden zusammen ebenfalls einen Großkreis. Die meisten Breitenkreise sind dagegen Kleinkreise: Ihr Mittelpunkt liegt auf der Erdachse, aber nicht im Erdmittelpunkt. Die Orthodrome ist ein Bogen eines Großkreises.

## 06_08 — Anfangs- und Endkurs der Orthodrome

Duration: 62
Visual: e06_course_change

### Animation

Winkeltreue Mercator-Skizze JFK nach LHR: Loxodrome als Gerade, Orthodrome als berechnete Kurve; Nordpfeile an Start und Ziel; Kurswinkel 77,93°, 51,23° und 104,63° als Modellwerte.

### Voice-over

Die Meridiankonvergenz erklärt, warum sich der Kurs entlang einer Orthodrome ändert. Bleiben wir bei New York JFK nach London Heathrow. Die Konvergenz beträgt mit der Näherung ungefähr dreiundfünfzig Komma vier null neun Grad. Der loxodromische Kurs, also der konstante Kurs der Kursgleiche, wird in der Musterrechnung mit siebenundsiebzig Komma neun drei Grad angegeben. Für die vereinfachte Rechnung verschiebt man Anfangs- und Endkurs der Orthodrome symmetrisch um die halbe Konvergenz. Der Anfangskurs ist dann etwa einundfünfzig Komma zwei drei Grad, der Endkurs etwa hundertvier Komma sechs drei Grad. Das sind Modellwerte für die Kugel- und Konvergenznäherung. Entscheidend ist: Der Steuerkurs einer Orthodrome ändert sich entlang des Großkreisbogens relativ zum örtlichen Meridian.

## 06_09 — Kursbestimmung mit zwei Meridianen

Duration: 57
Visual: e06_two_meridians

### Animation

Qualitative Zeichnung nach der Vorlesung: Breitenkreise 30° N und 50° N, Meridiane durch A und B, Großkreisstrecke und gestrichelte Kursgleiche; Winkelwerte 35° und 6,5° am Start, 228° am Ziel; nicht maßstäblich.

### Voice-over

Eine weitere zeichnerische Kursaufgabe aus der Vorlesung: A liegt bei dreißig Grad Nord und zehn Grad West, B bei fünfzig Grad Nord und elf Grad Ost. Eingezeichnet sind die Großkreisstrecke und eine davon abweichende Kursgleiche. Die Winkelscheibe am Start trägt die Werte fünfunddreißig Grad und sechs Komma fünf Grad. Am Ziel ist ein Kurswinkel von zweihundertachtundzwanzig Grad markiert, gemessen von der dortigen Nordrichtung. Er zeigt nach Südwesten, also zurück in Richtung A. Die Zeichnung zeigt: Anfangskurs, Endkurs und konstanter loxodromischer Kurs dürfen nicht gleichgesetzt werden, ohne die Richtung anzugeben, also A nach B oder B nach A. Die Winkel in der Zeichnung sind nicht maßstabsgetreu.

## 06_10 — Kartendatum: Verschiebungen gegenüber WGS 84

Duration: 58
Visual: e06_datum_table

### Animation

Tabelle der Vorlesung: Kartendatum, Ellipsoid, Translation X, Y, Z in Metern, Gebiet; die beiden Zeilen European 1950 markieren; Folgerungen unten.

### Voice-over

Die Vorlesung stellt einige Bezugsrahmen mit ihren Translationsparametern X, Y und Z in Metern gegenüber. WGS vierundachtzig ist die weltweite Referenz mit null, null, null. Massawa verwendet das Bessel-Ellipsoid von achtzehnhunderteinundvierzig und gilt für Äthiopien. European neunzehnhundertfünfzig verwendet das internationale Ellipsoid von neunzehnhundertvierundzwanzig, erscheint aber zweimal: für Tunesien und für Portugal und Spanien mit anderen Parametern. Ein regional angepasstes Ellipsoid kann in seinem Gebiet gut zum Geoid passen und anderswo schlechter. Die Zahlen sind deshalb ohne Transformationsrichtung und Modell keine universellen Umrechnungsparameter. Bei falscher Datumwahl zeigt eine Karte einen sichtbaren Positionsversatz. Für die Flugnavigation müssen GNSS-Empfänger und Navigationskarte auf dasselbe Kartendatum abgestimmt sein.

## 06_11 — Nächste Folge: Die Normalatmosphäre

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Mit Kapitel zwei beginnt die Instrumentenkunde: Wir bauen die Normalatmosphäre auf und sehen, wie aus Luftdruck, Temperatur und Dichte eine Höhenangabe wird.
