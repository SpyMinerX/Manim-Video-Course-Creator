# 05 · Geografische Koordinaten und Entfernungen

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 05_01 — Breite und Länge

Duration: 40
Visual: globe

### Animation

Projizierte Kugel mit Äquator, Nullmeridian, Punkt und getrennten Winkelbögen; Kugelmodell explizit markieren.

### Voice-over

Auf einer idealisierten Kugel geben wir eine Position durch geografische Breite Phi und geografische Länge Lambda an. Die Breite wird vom Äquator nach Norden positiv und nach Süden negativ gemessen. Die Länge wird vom Nullmeridian nach Osten positiv und nach Westen negativ gemessen. In diesem Kugelmodell gehen beide Winkel vom Erdmittelpunkt aus. Auf einem Ellipsoid wird die geodätische Breite über die Flächennormale definiert. Bei einem Koordinatenpaar nennen wir zuerst die Breite und dann die Länge.

## 05_02 — Grad, Minuten und Sekunden

Duration: 39
Visual: dms

### Animation

DMS-Terme einzeln in Dezimalgrad umwandeln; Kontrollaufgabe nach kurzer Pause.

### Voice-over

Ein Grad besteht aus sechzig Winkelminuten, eine Winkelminute aus sechzig Winkelsekunden. Deshalb teilen wir Minuten durch sechzig und Sekunden durch dreitausendsechshundert. Für neun Grad, dreißig Minuten und dreißig Sekunden Nord ergibt sich neun Komma fünf null acht drei drei Grad. Bei West oder Süd bekommt der gesamte Betrag ein negatives Vorzeichen. Rechnet als Übung neunundvierzig Grad und neunundzwanzig Komma zweiundneunzig Minuten um. Das Ergebnis ist neunundvierzig Komma vier neun acht sechs sieben Grad, gerundet neunundvierzig Komma vier neun neun Grad.

## 05_03 — Seemeile und Abweitung

Duration: 46
Visual: departure

### Animation

Zwei Breitenkreise und zwei Meridianbögen; Radiusprojektion und Kosinusformel, Beispiel 0°/60°.

### Voice-over

Die Seemeile ist exakt als eintausendachthundertzweiundfünfzig Meter definiert. Historisch entspricht sie ungefähr der Bogenlänge einer Breitenminute. Zwei Längengrade haben hingegen je nach Breite einen unterschiedlichen Abstand. Der Radius eines Breitenkreises ist im Kugelmodell der Erdradius mal Kosinus der Breite. Daraus folgt näherungsweise die Abweitung in Seemeilen: sechzig mal Betrag der Längendifferenz in Grad mal Kosinus der Breite. Bei zehn Grad Längendifferenz sind das am Äquator sechshundert Seemeilen, bei sechzig Grad Breite nur dreihundert.

## 05_04 — Meridiankonvergenz

Duration: 37
Visual: convergence

### Animation

Polnahe Meridianlinien mit lokalen Nordpfeilen; Formel und Beispiel, Näherungszeichen betonen.

### Voice-over

Meridiane laufen zu den Polen hin zusammen. Das bedeutet, dass auch die lokalen Nordrichtungen an verschiedenen Orten nicht parallel sind. Für eine begrenzte Strecke lässt sich die Kurskonvergenz näherungsweise als Längendifferenz mal Sinus der mittleren Breite berechnen. Bei zehn Grad Längendifferenz und sechzig Grad mittlerer Breite erhalten wir ungefähr acht Komma sechs sechs Grad. Diese Näherung ersetzt bei großen Distanzen nicht die exakte Rechnung der Anfangs- und Endkurse.


## 05_05 — Vom Erdradius zur Seemeile

Duration: 70
Visual: nm_derivation

### Animation

Kreisbogen mit 1 Winkelminute, U=2πr, Division durch 360·60, Vergleich mit exakter Definition.

### Voice-over

Woher kommt der Zusammenhang zwischen Winkel und Seemeile? Wir nehmen zunächst eine Kugel mit dem Äquatorradius aus der Mitschrift. Ihr Umfang beträgt zwei Pi mal Radius, ungefähr vierzigtausendfünfundsiebzig Kilometer. Eine volle Umdrehung hat dreihundertsechzig Grad; jeder Grad enthält sechzig Winkelminuten. Wenn wir den Umfang durch einundzwanzigtausendsechshundert teilen, erhalten wir für eine Winkelminute etwa eintausendachthundertfünfundfünfzig Meter. Das liegt nahe am Definitionswert der Seemeile, aber nicht genau darauf. Die internationale Seemeile ist exakt eintausendachthundertzweiundfünfzig Meter lang. Außerdem ist die Erde keine perfekte Kugel. Wir verwenden die Zuordnung von sechzig Seemeilen pro Grad in den folgenden Näherungen bewusst als praktische Rechenregel. Achtet darauf, bei einer exakten Umrechnung die definierte Seemeile zu verwenden und bei einer geometrischen Modellrechnung die Radiusannahme anzugeben.

## 05_06 — Abweitung als Projektion

Duration: 73
Visual: departure_geometry

### Animation

Kugelquerschnitt mit r, φ und r cos φ; Breitenkreis und Kreisbogen, Ableitung der Näherung.

### Voice-over

Die Kosinusabhängigkeit der Abweitung lässt sich geometrisch verstehen. Schneiden wir unser Kugelmodell durch einen Meridian. Die Breite ist der Winkel zwischen dem Radius zum betrachteten Ort und der Äquatorebene. Projizieren wir diesen Radius auf die Ebene des Breitenkreises, erhalten wir den Radius dieses Kreises: Erdradius mal Kosinus der Breite. Ein Längenunterschied entspricht auf dem Breitenkreis einem Bogen. Seine Länge ist der Breitenkreisradius mal dem Winkel im Bogenmaß. Wenn wir die Winkel in Grad verwenden und die Näherung von sechzig Seemeilen pro Grad am Äquator einsetzen, ergibt sich die bekannte Formel. Bei sechzig Grad beträgt der Kosinus ein halb. Derselbe Längendifferenzwinkel erzeugt dort also ungefähr die halbe Bogenlänge wie am Äquator. Am Pol verschwindet der Breitenkreisradius. Diese Rechnung beschreibt den Weg auf dem Breitenkreis, nicht im Allgemeinen den kürzesten Kugelweg.

## 05_07 — Rechenaufgabe mit zwei Meridianen

Duration: 78
Visual: geo_quiz

### Animation

Orte auf 50° N, Δλ=8°; Abweitung und Konvergenz als getrennte Fragen, Rechenwerte 308.5 NM und 6.13°.

### Voice-over

Zwei Orte liegen auf fünfzig Grad nördlicher Breite. Ihre Längengrade unterscheiden sich um acht Grad. Wir wollen zwei Größen näherungsweise bestimmen: den Abstand entlang des Breitenkreises und die Kurskonvergenz. Rechnet zunächst ohne die Lösung einzublenden. Für die Abweitung multiplizieren wir sechzig mit acht und dem Kosinus von fünfzig Grad. Das ergibt etwa dreihundertacht Komma fünf Seemeilen. Für die Kurskonvergenz verwenden wir dagegen den Sinus der mittleren Breite. Acht Grad mal Sinus von fünfzig Grad ergeben ungefähr sechs Komma eins drei Grad. Die Ergebnisse haben verschiedene Einheiten und Bedeutungen: Die Abweitung ist eine Länge, die Konvergenz ein Winkel. Die Formel für die Konvergenz ist eine Näherung. Die tatsächliche Großkreisentfernung und die genauen Anfangs- und Endkurse behandeln wir in der nächsten Folge. Diese Unterscheidung ist wichtiger, als beide Formeln einfach auswendig zu lernen.

## 05_08 — Nächste Folge: Orthodrome und Großkreise

Duration: 12
Visual: teaser

### Animation

Großer Pfeil nach rechts mit dem Hinweis „Nächste Folge“; Titel der folgenden Folge als Überschrift.

### Voice-over

Zum Abschluss des Kapitels fragen wir, warum der kürzeste Weg zwischen zwei Orten auf der Erde fast nie eine gerade Linie auf der Karte ist.
