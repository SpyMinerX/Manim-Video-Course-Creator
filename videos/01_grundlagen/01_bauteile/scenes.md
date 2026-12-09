# 01 · Flugzeugaufbau, Steuerflächen und Flugphasen

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 01_01 — Ein Flugzeug als technisches System

Duration: 42
Visual: parts

### Animation

Draufsicht: Rumpf, Flügel, Gondeln, Leitwerk und symbolische Fahrwerkspunkte nacheinander markieren.

### Voice-over

Beginnen wir mit der Draufsicht eines vereinfachten Flugzeugs. Der Rumpf heißt im Englischen Fuselage. An ihm sitzen die Tragflächen, Wings, und hinten das Leitwerk, Empennage. Die Triebwerksgondeln werden als Engine Nacelles bezeichnet. Das Fahrwerk, Landing Gear, trägt das Flugzeug am Boden. Das Leitwerk besteht unter anderem aus der horizontalen und vertikalen Stabilisierungsfläche. Die Skizze ist bewusst vereinfacht: Die genaue Anordnung hängt vom Flugzeugtyp ab. Entscheidend ist, die Bauteile im Gesamtsystem zuordnen zu können.

## 01_02 — Steuerflächen erzeugen Momente

Duration: 58
Visual: controls

### Animation

Steuerflächen farbig markieren wie in der Vorlesungsskizze: Querruder außen an der Flügelhinterkante, Höhenruder am Höhenleitwerk, Seitenruder an einer Seitenflosse in Seitenansicht; danach Klappen, Spoiler und Tabs als Zusatzflächen.

### Voice-over

An den Tragflächen und am Leitwerk befinden sich bewegliche Steuerflächen. Unterschiedliche Ausschläge der Querruder links und rechts bewirken ein Rollmoment um die Längsachse. Das Höhenruder am Höhenleitwerk erzeugt ein Nickmoment: Die Nase bewegt sich nach oben oder unten. Das Seitenruder erzeugt ein Giermoment um die Hochachse; es wird unter anderem genutzt, um Schiebebewegungen auszugleichen. In der Draufsicht sieht man das Seitenruder nicht, deshalb zeigen wir die Seitenflosse zusätzlich von der Seite. Daneben gibt es Landeklappen, die Auftrieb und Widerstand verändern, Spoiler, die Auftrieb verringern und Widerstand erhöhen können, und Trimmklappen, mit denen eine Steuerkraft ausgeglichen wird. Merkt euch: Querruder, Rollen. Höhenruder, Nicken. Seitenruder, Gieren.

## 01_03 — Der Flug als Höhenprofil

Duration: 50
Visual: flight

### Animation

Höhenprofil abschnittsweise zeichnen, Phasengrenzen gestrichelt, Phasennummern oben, Legende Deutsch/Englisch unten; Abzweigung für Go-around im Endanflug.

### Voice-over

Betrachten wir einen Flug als Höhenverlauf über der Zeit. Die Vorlesung nummeriert die Flugphasen. Phase null ist das Rollen am Boden, englisch Taxi. Es folgen Phase eins, Start und Anfangssteigflug, Phase zwei, der Steigflug, und Phase drei, der Reiseflug, Cruise. Nach dem Sinkflug, Phase vier, schließen sich Landeanflug, Endanflug und Landung an, also die Phasen fünf, sechs und sieben. Phase acht ist wieder das Rollen am Boden. Wird der Landeanflug abgebrochen, führt Phase neun, das Durchstarten oder Go-around, zurück in einen Steigflug. Das Höhenprofil ist rein schematisch und nicht maßstabsgetreu.


## 01_04 — Warum Tragflächen und Leitwerk Kräfte erzeugen

Duration: 75
Visual: forces

### Animation

Draufsicht mit Auftriebsvektoren, Schwerpunkt und Hebelarm; Kraftpaar als Rollmoment visualisieren.

### Voice-over

Ein Flugzeug ist kein Punkt, sondern ein Körper mit räumlich verteilten Kräften. Wir zeichnen zunächst zwei Auftriebskräfte an den Tragflächen ein. Sind sie gleich groß und symmetrisch verteilt, heben sich ihre Rollmomente im vereinfachten Modell auf. Ändert sich der Auftrieb einer Tragfläche relativ zur anderen, entsteht ein Drehmoment um die Längsachse. Entscheidend ist dabei nicht nur die Kraft, sondern auch ihr Abstand zur Drehachse. Ein kleiner Kraftunterschied weit außen kann dasselbe Moment erzeugen wie ein größerer Kraftunterschied nahe am Rumpf. Die mathematische Beschreibung lautet: Moment gleich Ortsvektor Kreuz Kraft. Das Kreuzprodukt gibt uns sowohl die Größe als auch die Richtung des Moments. Diese Darstellung lässt sich später auf alle drei Körperachsen übertragen. Wir ignorieren hier die aerodynamische Kopplung, damit die physikalische Ursache klar bleibt.

## 01_05 — Klappen, Spoiler und Trimmung

Duration: 80
Visual: secondary_controls

### Animation

Vergleich dreier schematischer Flügelprofile; Klappe nach unten, Spoiler nach oben, Trimmklappe am Ruder; darunter Ground Spoiler und Speed Brakes; Kräfte qualitativ.

### Voice-over

Die primären Steuerflächen dienen überwiegend der Änderung der Fluglage. Daneben gibt es Flächen mit anderen Aufgaben. Schauen wir zuerst auf einen vereinfachten Flügelquerschnitt. Eine ausgefahrene Landeklappe ändert die Profilgeometrie und erhöht bei geeigneten Flugzuständen den erreichbaren Auftrieb. Gleichzeitig steigt typischerweise der Widerstand. Dadurch kann das Flugzeug bei Start und Landung langsamer fliegen. Ein Spoiler hingegen stört die Strömung über dem Flügel, verringert den Auftrieb und erhöht meist den Widerstand. Die Steuerflächenskizze der Vorlesung unterscheidet dabei Ground Spoiler und Speed Brakes. Ground Spoiler werden vor allem nach dem Aufsetzen verwendet, um den Auftrieb zu vernichten. Speed Brakes können auch im Flug als Luftbremsen wirken. Eine kleine Trimmklappe am Ruder gleicht die Steuerkraft für einen gewünschten Flugzustand aus, sodass der Pilot sie nicht dauerhaft aufbringen muss. Die Skizzen geben nur Wirkungsrichtungen an, keine quantitativen aerodynamischen Kennwerte. Welche Bauform tatsächlich verwendet wird, hängt vom Flugzeugtyp ab.

## 01_06 — Rechenbeispiel: Moment einer Auftriebsdifferenz

Duration: 76
Visual: roll_example

### Animation

Hebelarm und Kraftvektoren mit 6 m, 12 kN und 10 kN; Rechnung erst nach Denkpause; Vorzeichen am Ende.

### Voice-over

Jetzt wenden wir das Hebelarmprinzip auf ein einfaches Zahlenbeispiel an. Beide Auftriebskräfte greifen idealisiert jeweils sechs Meter vom Schwerpunkt entfernt an. Auf der linken Seite wirken zwölf Kilonewton nach oben, auf der rechten zehn Kilonewton. Was ist das resultierende Rollmoment? Haltet das Video kurz an und versucht zunächst, beide Einzelmomente zu bestimmen. Wir verwenden die positive x-Achse nach vorne, y nach rechts und z nach unten. Die Kraft wirkt also in negative z-Richtung. Links ist auch die y-Koordinate negativ. Das Moment um x hat dort ein positives Vorzeichen. Rechts ist es negativ. Wir erhalten zweiundsiebzig minus sechzig Kilonewtonmeter, also plus zwölf Kilonewtonmeter. Das Flugzeug beginnt im Modell nach rechts zu rollen, sofern keine anderen Momente entgegenwirken. Wichtig: Wir haben damit ein Moment berechnet, keinen Rollwinkel. Für die zeitliche Bewegung benötigen wir zusätzlich die Trägheit des Flugzeugs.

## 01_07 — Fachbegriffe: Deutsch und Englisch

Duration: 48
Visual: e01_terms

### Animation

Begriffstabelle der Vorlesung in drei Gruppen: Antrieb, Leitwerk, Flügel; deutsche Bezeichnung links, englische in Gruppenfarbe rechts; Leitwerk zusätzlich als Seitenansicht mit fin, rudder, stabilizer und elevator.

### Voice-over

In der technischen Kommunikation braucht ihr die deutschen und die englischen Begriffe. Beginnen wir beim Antrieb: Das Triebwerk heißt engine oder powerplant, die Triebwerksgondel engine nacelle, der Propeller bleibt propeller. Am Leitwerk, der empennage, unterscheiden wir feste und bewegliche Flächen. Die Seitenflosse heißt fin, das Seitenruder daran rudder. Die Höhenflosse ist der horizontal stabilizer, das Höhenruder der elevator. Am Flügel sitzen das Querruder, aileron, die Landeklappe, flap, und die Trimmklappe, tab. Eine Trimmklappe am Querruder heißt entsprechend aileron tab. Die Skizze des Leitwerks ist schematisch.

## 01_08 — Hinter der Außenhaut

Duration: 31
Visual: e01_systems

### Animation

Draufsicht des Flugzeugs in der Mitte; sieben Baugruppen nacheinander links und rechts beschriftet und mit dünnen Linien ihrer Lage zugeordnet.

### Voice-over

Die aufgeschnittene Flugzeugdarstellung der Vorlesung zeigt, dass hinter der sichtbaren Außenhaut weitere Baugruppen liegen. Dazu gehören das Cockpit, die Rumpfstruktur und das Tragwerk, die Triebwerksanlage und das Fahrwerk. Außerdem gibt es Versorgungssysteme und die Leitwerksanlenkungen, die die Ruderausschläge übertragen. Die Darstellung dient der Zuordnung der technischen Gruppen im Gesamtluftfahrzeug; die Lage der Punkte ist nur schematisch.

## 01_09 — Kontrollfrage: Bauteile und Steuerflächen

Duration: 31
Visual: e01_quiz

### Animation

Zwei Fragen nebeneinander; deutsche Begriffe zuerst, nach einer Pause die englischen Bezeichnungen und die Zuordnung Steuerfläche zu Drehung in Farbe.

### Voice-over

Zum Abschluss zwei Kontrollfragen aus der Vorlesung. Erstens: Wie heißen Rumpf, Tragflächen, Leitwerk, Fahrwerk und Triebwerksgondel auf Englisch? Zweitens: Welche Steuerfläche bewirkt welche Drehung? Haltet das Video an und antwortet zuerst selbst. Die Lösung: fuselage, wings, empennage, landing gear und engine nacelle. Das Querruder bewirkt das Rollen, das Höhenruder das Nicken und das Seitenruder das Gieren.

## 01_10 — Nächste Folge: Das flugzeugfeste Koordinatensystem

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Im nächsten Video legen wir ein Koordinatensystem ins Flugzeug und klären, was Rollen, Nicken und Gieren mit Drehraten und Freiheitsgraden zu tun haben.
