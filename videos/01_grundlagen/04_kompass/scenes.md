# 04 · Erdmagnetfeld, Missweisung und Deviation

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 04_01 — Drei Arten von Nord

Duration: 49
Visual: north

### Animation

Erde mit Rotationsachse und geneigter Dipolachse, Dipol-Feldlinien; an einem Ort auf der Nordhalbkugel lokale Horizontale, Feldrichtung und Inklinationswinkel I.

### Voice-over

Die geografische Nordrichtung orientiert sich an der Erdrotation. Das Erdmagnetfeld lässt sich zunächst durch ein Dipolmodell beschreiben. Die magnetische Dipolachse fällt nicht mit der geografischen Rotationsachse zusammen. Die Feldlinien treten schräg in die Erdoberfläche ein. Die Inklination ist der Winkel zwischen einer Magnetfeldlinie und der örtlichen Horizontalebene. Die Missweisung oder Variation ist dagegen der horizontale Winkel zwischen geografisch und magnetisch Nord. Sie ist orts- und zeitabhängig; Isogonen verbinden Orte gleicher Missweisung. Das Flugzeug selbst erzeugt zusätzliche magnetische Störungen. Den Winkel zwischen magnetisch Nord und Kompass-Nord nennen wir Deviation.

## 04_02 — Vom rechtweisenden zum Kompasskurs

Duration: 67
Visual: compass

### Animation

Beschriftete Strahlen rwN 0°, mwN 10°, KN 5°, Kurs 70° (winkeltreu); Rechnung nacheinander; Bögen rwK, mwK und KK von der jeweiligen Nordrichtung zum Kurs.

### Voice-over

Für einen Weg von A nach B unterscheiden wir rechtweisend Nord, rwN, und missweisend Nord, mwN, sowie den rechtweisenden Kurs rwK und den missweisenden Kurs mwK. Wir legen eine eindeutige Vorzeichenkonvention fest: Östliche Missweisung und östliche Deviation sind positiv. Dann gilt mwK gleich rwK minus Mw und Kompasskurs KK gleich mwK minus Dev. Kurse messen wir im Uhrzeigersinn ab der jeweiligen Nordrichtung. Der rechtweisende Kurs sei siebzig Grad, die Missweisung plus zehn Grad und die Deviation minus fünf Grad. Der magnetische Kurs beträgt siebzig minus zehn, also sechzig Grad. Der Kompasskurs ist sechzig minus minus fünf, also fünfundsechzig Grad. Alle drei Winkel beschreiben denselben geometrischen Kurs relativ zu verschiedenen Nordrichtungen. Ergebnisse normalisieren wir auf null bis unter dreihundertsechzig Grad.

## 04_03 — Kontrollfrage: Vorzeichen

Duration: 33
Visual: compassquiz

### Animation

Aufgabe zeigen, Pause, beide Rechenzeilen enthüllen.

### Voice-over

Probiert es selbst: Der rechtweisende Kurs beträgt zweihundertvierzig Grad. Die Missweisung ist acht Grad westlich und die Deviation drei Grad östlich. Haltet das Video kurz an. Mit unserer Vorzeichenkonvention ist die Missweisung minus acht. Der magnetische Kurs ist also zweihundertachtundvierzig Grad. Davon ziehen wir drei Grad ab und erhalten den Kompasskurs zweihundertfünfundvierzig Grad. Merkt euch nicht nur eine Eselsbrücke, sondern zeichnet die Nordrichtungen.


## 04_04 — Inklination und Missweisung getrennt betrachten

Duration: 76
Visual: field_projection

### Animation

Seitenansicht: Feldvektor B zerlegt in horizontalen und vertikalen Anteil, Inklination I; Draufsicht: horizontaler Winkel Mw zwischen rwN und mwN.

### Voice-over

Das Magnetfeld ist ein dreidimensionaler Vektor. Um die beiden Winkelbegriffe nicht zu verwechseln, zerlegen wir diesen Vektor in eine horizontale und eine vertikale Komponente. Zunächst betrachten wir die Seitenansicht. Die Inklination ist der Winkel zwischen dem Feldvektor und seiner Projektion in die örtliche Horizontalebene. Sie beschreibt also die Neigung des Feldes. Wechseln wir nun in eine Draufsicht. Dort vergleichen wir die horizontale Feldrichtung mit der geografischen Nordrichtung. Dieser Winkel ist die Missweisung. Die beiden Winkel beschreiben unterschiedliche Eigenschaften desselben Feldes. An Orten mit einer großen Inklination kann die horizontale Komponente vergleichsweise klein sein. Die genaue Richtung des realen Feldes ist ortsabhängig und ändert sich auch langfristig. Auch die Inklination ist nicht allein durch die geografische Breite festgelegt. Für eine Navigationsaufgabe sollte deshalb ein zum Ort und Zeitpunkt passender Missweisungswert verwendet werden, statt einen einzigen Wert für die ganze Erde anzunehmen.

## 04_05 — Der Kompass misst im Flugzeug

Duration: 72
Visual: magnetic_sum

### Animation

Vektoraddition Erdfeld und vereinfachter Störvektor; Resultierende und Deviationswinkel beschriftet.

### Voice-over

Bisher haben wir das Erdmagnetfeld betrachtet. Ein eingebauter Magnetkompass befindet sich jedoch in einem technischen System. Die Struktur, Einbauten, elektrische Stromkreise oder die Zündung können zusätzliche magnetische Störfelder erzeugen. In einer vereinfachten Vektorskizze addieren wir zur horizontalen Komponente des Erdmagnetfelds einen Störvektor. Der Kompass reagiert auf die resultierende Feldrichtung. Dadurch kann seine Nordreferenz von der magnetischen Nordrichtung abweichen. Diese Abweichung nennen wir Deviation. Wenn sich das Flugzeug dreht, kann sich auch die relative Orientierung der flugzeugfesten Störung zum Erdmagnetfeld ändern. Deshalb ist die Deviation nicht unbedingt für alle Steuerkurse gleich. In der Praxis werden Restabweichungen beispielsweise in einer Deviationstabelle festgehalten. Für unsere Rechenbeispiele geben wir den passenden Deviationswert bereits vor. Merkt euch den Unterschied: Die Variation gehört zum Erdmagnetfeld, die Deviation entsteht durch die Umgebung des Kompasses im Flugzeug.

## 04_06 — Kursrechnung über Nord hinweg

Duration: 85
Visual: wrap_course

### Animation

Ausschnitt um Nord mit 4-fach gespreizten Winkeln: rwN, Kurs 4°, KN 9°, mwN 12°; Rechnung −8°, −5°, normalisiert 352° bzw. 355°; Bögen mwK und KK.

### Voice-over

Wir brauchen noch einen Sonderfall, der bei einer Prüfung leicht zu einem Vorzeichenfehler führt: einen Kurs nahe null Grad. Der rechtweisende Kurs beträgt vier Grad, die Missweisung ist zwölf Grad östlich, die Deviation drei Grad westlich. Damit man die Strahlen unterscheiden kann, sind die Winkel in der Grafik vierfach gespreizt gezeichnet. Berechnet zunächst den magnetischen Kurs und dann den Kompasskurs. Wir setzen die östliche Missweisung positiv ein, also vier minus zwölf gleich minus acht Grad. Ein negativer Winkel bedeutet in unserer Darstellung eine Richtung westlich von Nord. Addieren wir dreihundertsechzig Grad, erhalten wir den magnetischen Kurs dreihundertzweiundfünfzig Grad. Die westliche Deviation setzen wir als minus drei Grad ein. Damit lautet die Rechnung minus acht minus minus drei gleich minus fünf Grad. Normalisiert erhalten wir dreihundertfünfundfünfzig Grad. Kontrolliert das Ergebnis geometrisch am Kreis: Der Kompasskurs liegt fünf Grad westlich von seinem Nordbezug. Die Normalisierung verändert nur die Darstellung, nicht die Richtung.

## 04_07 — Magnetische Pole und Säkularvariation

Duration: 64
Visual: e04_poles

### Animation

Globus mit Rotationsachse und geografischen Polen; magnetischer Nord- und Südpol als nicht gegenüberliegende Punkte, Verbindungslinie verfehlt den Mittelpunkt; beide Pole wandern unterschiedlich weit; historischer Wert SS 2020.

### Voice-over

Die geografischen Pole liegen auf der Rotationsachse der Erde. Die magnetische Dipolachse verläuft anders, und sie ist nur ein vereinfachtes Modell des wirklichen Magnetfelds. Im realen Feld bilden der magnetische Nord- und Südpol kein exakt gegenüberliegendes, also antipodales Paar: Ihre Verbindungslinie geht nicht durch den Erdmittelpunkt. Die Pole wandern außerdem langsam, und diese säkulare Wanderung erfolgt nicht synchron; beide Pole können sich unabhängig verändern. In einem Lehrbeispiel aus dem Sommersemester zwanzig zwanzig wurde für den magnetischen Nordpol eine Größenordnung von rund neunzig Metern pro Tag, also etwa dreißig Kilometern pro Jahr, genannt. Das ist eine historische Momentaufnahme, kein aktueller Wert. Weil sich auch die Missweisung ändert, muss eine Isogonenkarte auf eine definierte Epoche bezogen sein.

## 04_08 — Die Deviationstabelle

Duration: 56
Visual: e04_deviation_table

### Animation

Ausschnitt der Kompass-Deviationstabelle aus der Vorlesungsabbildung: FOR 000 bis 120, STEER mit Funk ein und aus; Spalte 090 markieren; Deviation aus KK = mwK − Dev berechnen.

### Voice-over

In der Praxis wird die Deviation mit einer Kompass-Deviationstabelle berücksichtigt. Die Abbildung der Vorlesung zeigt eine solche Tabelle. In der Zeile FOR steht der gewünschte missweisende Kurs, darunter unter STEER der Kompasskurs, den man steuern muss, einmal mit eingeschaltetem und einmal mit ausgeschaltetem Funk. Für null neunzig Grad steht dort null fünfundneunzig bei eingeschaltetem und null vierundneunzig bei ausgeschaltetem Funk. Aus KK gleich mwK minus Dev folgt Dev gleich mwK minus KK. Mit Funk erhalten wir neunzig minus fünfundneunzig, also minus fünf Grad, ohne Funk minus vier Grad. Die Deviation hängt also vom Kurs und vom Betriebszustand des Flugzeugs ab.

## 04_09 — Kontrollfrage: Missweisung oder Deviation?

Duration: 40
Visual: e04_quiz

### Animation

Frage oben, Pause; Vergleichstabelle Missweisung gegen Deviation: zwischen welchen Nordrichtungen, Ursache, Abhängigkeit, wo erfasst.

### Voice-over

Eine Kontrollfrage aus der Vorlesung: Worin unterscheiden sich Missweisung und Deviation? Haltet kurz an. Die Missweisung ist der Winkel zwischen rechtweisend Nord und missweisend Nord. Sie ist ein Effekt des Erdmagnetfelds und hängt von Ort und Epoche ab; Isogonenkarten zeigen sie. Die Deviation ist der Winkel zwischen missweisend Nord und Kompass-Nord. Sie entsteht durch Störfelder am Flugzeug, hängt vom Flugzeug, vom Kurs und vom Betriebszustand ab und steht in der Deviationstabelle.

## 04_10 — Nächste Folge: Koordinaten und Entfernungen

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Im nächsten Video legen wir ein Gitter über die Erde und rechnen mit Breite, Länge, Seemeile und der Frage, warum Meridiane zu den Polen zusammenlaufen.
