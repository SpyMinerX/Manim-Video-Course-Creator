# 05 · Geografische Koordinaten und Entfernungen

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 05_01 — Breite und Länge

Duration: 51
Visual: globe

### Animation

Projizierte Kugel mit Äquator und Nullmeridian; Beispielort Kiel (54° N, 10° E) mit Breitenbogen und Längenbogen; Wertebereiche und Reihenfolge.

### Voice-over

Positionen auf der Erdoberfläche geben wir durch die geografische Breite Phi, englisch Latitude, und die geografische Länge Lambda, Longitude, an. Die Breite wird vom Äquator aus bis plus oder minus neunzig Grad gemessen: Nord positiv, Süd negativ. Die Länge wird vom Nullmeridian durch Greenwich nach Osten oder Westen bis hundertachtzig Grad gezählt: Ost positiv, West negativ. Bei einem Koordinatenpaar steht zuerst die Breite, dann die Länge. Das Beispiel der Vorlesung: Kiel liegt ungefähr bei vierundfünfzig Grad Nord und zehn Grad Ost. Für genaue Angaben braucht man Minuten und Sekunden oder Dezimalminuten.

## 05_02 — Grad, Minuten und Sekunden

Duration: 61
Visual: dms

### Animation

Umrechnungsformel; Beispiele der Vorlesung 9°30'30'' N, 12°45'15'' W (negativ) und 49°29,92' nacheinander.

### Voice-over

Ein Grad besteht aus sechzig Winkelminuten, eine Winkelminute aus sechzig Winkelsekunden. Deshalb teilen wir Minuten durch sechzig und Sekunden durch dreitausendsechshundert. Für neun Grad, dreißig Minuten und dreißig Sekunden Nord ergibt sich neun Komma fünf null acht drei drei Grad, gerundet neun Komma fünf eins Grad Nord. Bei West oder Süd bekommt der gesamte Betrag ein negatives Vorzeichen: Zwölf Grad, fünfundvierzig Minuten und fünfzehn Sekunden West sind ungefähr minus zwölf Komma sieben fünf vier eins sieben Grad. Rechnet als Übung neunundvierzig Grad und neunundzwanzig Komma zweiundneunzig Minuten um. Hier gibt es keine Sekunden; wir teilen nur die Dezimalminuten durch sechzig und erhalten ungefähr neunundvierzig Komma vier neun neun Grad.

## 05_03 — Seemeile und Abweitung

Duration: 41
Visual: departure

### Animation

Zwei Breitenkreisbögen gleicher Längendifferenz am Äquator und bei 60° N; Kosinusformel und Zahlenbeispiel.

### Voice-over

Die Seemeile ist exakt als eintausendachthundertzweiundfünfzig Meter definiert. Historisch entspricht sie ungefähr der Bogenlänge einer Breitenminute. Zwei Längengrade haben hingegen je nach Breite einen unterschiedlichen Abstand. Der Radius eines Breitenkreises ist im Kugelmodell der Erdradius mal Kosinus der Breite. Daraus folgt näherungsweise die Abweitung in Seemeilen: sechzig mal Betrag der Längendifferenz in Grad mal Kosinus der Breite. Bei zehn Grad Längendifferenz sind das am Äquator sechshundert Seemeilen, bei sechzig Grad Breite nur dreihundert.

## 05_04 — Meridiankonvergenz

Duration: 77
Visual: convergence

### Animation

Zwei Meridiane auf dem Globus; am Äquator parallele Nordpfeile (c = 0); bei 60° N laufen die Tangenten an die Meridiane in einem Punkt über dem Pol zusammen (c > 0); Formel mit mittlerer Breite und Beispiel New York – London.

### Voice-over

Meridiane laufen an den Polen zusammen; sie sind nicht parallel. Das bedeutet, dass auch die lokalen Nordrichtungen an verschiedenen Orten nicht parallel sind. Am Äquator zeigen die Nordpfeile zweier Meridiane in dieselbe Richtung: Die Konvergenz ist null. Weiter im Norden laufen die Tangenten an die Meridiane in einem Punkt über dem Pol zusammen, und am Pol selbst entspricht die Konvergenz der Längendifferenz. Für die näherungsweise Kurskonvergenz gilt deshalb: c ist ungefähr Delta Lambda mal Sinus Phi m. Delta Lambda ist die Längendifferenz in Grad, Phi m die mittlere Breite, also der Mittelwert der beiden Breiten. Das Beispiel der Vorlesung ist New York nach London: Delta Lambda ist vierundsiebzig Komma eins sieben fünf Grad, Phi m sechsundvierzig Komma null fünf sieben Grad. Damit wird c ungefähr dreiundfünfzig Komma vier eins Grad. Anfangs- und Endkurs können sich also deutlich unterscheiden.


## 05_05 — Vom Erdradius zur Seemeile

Duration: 70
Visual: nm_derivation

### Animation

Kreisbogen mit 1 Winkelminute, Äquatorradius, U = 2πr, Division durch 360·60 = 21 600, Ergebnis 1,8553 km gegen exakte Definition 1852 m.

### Voice-over

Woher kommt der Zusammenhang zwischen Winkel und Seemeile? Wir nehmen zunächst eine Kugel mit dem Äquatorradius aus der Mitschrift, sechstausenddreihundertachtundsiebzig Komma eins drei sieben Kilometer. Ihr Umfang beträgt zwei Pi mal Radius, ungefähr vierzigtausendfünfundsiebzig Kilometer. Eine volle Umdrehung hat dreihundertsechzig Grad; jeder Grad enthält sechzig Winkelminuten. Wenn wir den Umfang durch einundzwanzigtausendsechshundert teilen, erhalten wir für eine Winkelminute etwa eins Komma acht fünf fünf drei Kilometer. Das liegt nahe am Definitionswert der Seemeile, aber nicht genau darauf. Die internationale Seemeile ist exakt eintausendachthundertzweiundfünfzig Meter lang. Außerdem ist die Erde keine perfekte Kugel. Wir verwenden die Zuordnung von sechzig Seemeilen pro Grad in den folgenden Näherungen bewusst als praktische Rechenregel. Achtet darauf, bei einer exakten Umrechnung die definierte Seemeile zu verwenden und bei einer geometrischen Modellrechnung die Radiusannahme anzugeben.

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

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Zum Abschluss des Kapitels fragen wir, warum der kürzeste Weg zwischen zwei Orten auf der Erde fast nie eine gerade Linie auf der Karte ist.
