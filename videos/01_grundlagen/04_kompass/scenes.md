# 04 · Erdmagnetfeld, Missweisung und Deviation

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 04_01 — Drei Arten von Nord

Duration: 42
Visual: north

### Animation

Erde mit zwei schematischen Achsen, lokale Horizontalebene und geneigte Feldlinie; getrennte Nordpfeile.

### Voice-over

Die geografische Nordrichtung orientiert sich an der Erdrotation. Das Erdmagnetfeld lässt sich vereinfacht als Dipolfeld auffassen, dessen Achse nicht mit der geografischen Rotationsachse zusammenfällt. Die Inklination ist der Winkel des Feldes zur lokalen Horizontalen. Die Missweisung oder Variation ist dagegen der horizontale Winkel zwischen geografisch und magnetisch Nord. Sie ist orts- und zeitabhängig; Isogonen verbinden Orte gleicher Missweisung. Das Flugzeug selbst erzeugt zusätzliche magnetische Störungen. Die Differenz zwischen magnetisch Nord und Kompass-Nord nennen wir Deviation.

## 04_02 — Vom rechtweisenden zum Kompasskurs

Duration: 48
Visual: compass

### Animation

Kompassstrahlen TN 0°, MN 10°, CN 5°, Kurs 70°; Bögen und Rechnung nacheinander.

### Voice-over

Wir legen eine eindeutige Vorzeichenkonvention fest: Östliche Missweisung und östliche Deviation sind positiv. Kurse messen wir im Uhrzeigersinn ab der jeweiligen Nordrichtung. Der rechtweisende Kurs sei siebzig Grad, die Missweisung plus zehn Grad und die Deviation minus fünf Grad. Der magnetische Kurs beträgt siebzig minus zehn, also sechzig Grad. Der Kompasskurs ist sechzig minus minus fünf, also fünfundsechzig Grad. Alle drei Winkel beschreiben denselben geometrischen Kurs relativ zu verschiedenen Nordrichtungen. Ergebnisse normalisieren wir auf null bis unter dreihundertsechzig Grad.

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

Seitenansicht: B-Vektor zerlegt in horizontalen und vertikalen Anteil; Draufsicht: horizontaler Winkel zur Nordrichtung.

### Voice-over

Das Magnetfeld ist ein dreidimensionaler Vektor. Um die beiden Winkelbegriffe nicht zu verwechseln, zerlegen wir diesen Vektor in eine horizontale und eine vertikale Komponente. Zunächst betrachten wir die Seitenansicht. Die Inklination ist der Winkel zwischen dem Feldvektor und seiner Projektion in die örtliche Horizontalebene. Sie beschreibt also die Neigung des Feldes. Wechseln wir nun in eine Draufsicht. Dort vergleichen wir die horizontale Feldrichtung mit der geografischen Nordrichtung. Dieser Winkel ist die Missweisung. Die beiden Winkel beschreiben unterschiedliche Eigenschaften desselben Feldes. An Orten mit einer großen Inklination kann die horizontale Komponente vergleichsweise klein sein. Die genaue Richtung des realen Feldes ist ortsabhängig und ändert sich auch langfristig. Für eine Navigationsaufgabe sollte deshalb ein zum Ort und Zeitpunkt passender Missweisungswert verwendet werden, statt einen einzigen Wert für die ganze Erde anzunehmen.

## 04_05 — Der Kompass misst im Flugzeug

Duration: 72
Visual: magnetic_sum

### Animation

Vektoraddition Erdmagnetfeld und vereinfachter Störvektor; Resultierende weicht ab; Vergleich verschiedener Richtungen.

### Voice-over

Bisher haben wir das Erdmagnetfeld betrachtet. Ein eingebauter Magnetkompass befindet sich jedoch in einem technischen System. Elektrische Leitungen, magnetisierte Bauteile oder andere lokale Einflüsse können zusätzliche Magnetfelder erzeugen. In einer vereinfachten Vektorskizze addieren wir zur horizontalen Komponente des Erdmagnetfelds einen Störvektor. Der Kompass reagiert auf die resultierende Feldrichtung. Dadurch kann seine Nordreferenz von der magnetischen Nordrichtung abweichen. Diese Abweichung nennen wir Deviation. Wenn sich das Flugzeug dreht, kann sich auch die relative Orientierung der flugzeugfesten Störung zum Erdmagnetfeld ändern. Deshalb ist die Deviation nicht unbedingt für alle Steuerkurse gleich. In der Praxis werden Restabweichungen beispielsweise in einer Deviationstabelle festgehalten. Für unsere Rechenbeispiele geben wir den passenden Deviationswert bereits vor. Merkt euch den Unterschied: Die Variation gehört zum Erdmagnetfeld, die Deviation entsteht durch die Umgebung des Kompasses im Flugzeug.

## 04_06 — Kursrechnung über Nord hinweg

Duration: 85
Visual: wrap_course

### Animation

Kompasskreis: rwK 4°, Variation +12°, Deviation −3°; rechne −8°, −5°, normalisiere auf 352° bzw. 355°.

### Voice-over

Wir brauchen noch einen Sonderfall, der bei einer Prüfung leicht zu einem Vorzeichenfehler führt: einen Kurs nahe null Grad. Der rechtweisende Kurs beträgt vier Grad, die Missweisung ist zwölf Grad östlich, die Deviation drei Grad westlich. Berechnet zunächst den magnetischen Kurs und dann den Kompasskurs. Wir setzen die östliche Missweisung positiv ein, also vier minus zwölf gleich minus acht Grad. Ein negativer Winkel bedeutet in unserer Darstellung eine Richtung westlich von Nord. Addieren wir dreihundertsechzig Grad, erhalten wir den magnetischen Kurs dreihundertzweiundfünfzig Grad. Die westliche Deviation setzen wir als minus drei Grad ein. Damit lautet die Rechnung minus acht minus minus drei gleich minus fünf Grad. Normalisiert erhalten wir dreihundertfünfundfünfzig Grad. Kontrolliert das Ergebnis geometrisch am Kreis: Der Kompasskurs liegt fünf Grad westlich von seinem Nordbezug. Die Normalisierung verändert nur die Darstellung, nicht die Richtung.

## 04_07 — Nächste Folge: Koordinaten und Entfernungen

Duration: 12
Visual: teaser

### Animation

Großer Pfeil nach rechts mit dem Hinweis „Nächste Folge“; Titel der folgenden Folge als Überschrift.

### Voice-over

Im nächsten Video legen wir ein Gitter über die Erde und rechnen mit Breite, Länge, Seemeile und der Frage, warum Meridiane zu den Polen zusammenlaufen.
