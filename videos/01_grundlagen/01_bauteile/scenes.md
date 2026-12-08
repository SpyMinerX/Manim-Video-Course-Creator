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

Duration: 44
Visual: controls

### Animation

Steuerflächen farbig markieren; Querruder links/rechts, Höhenruder und Seitenruder (Seitenruder in Seitenansicht); Flap/Spoiler/Tab als Zusatzflächen.

### Voice-over

An den Tragflächen und am Leitwerk befinden sich bewegliche Steuerflächen. Gegenläufige Ausschläge der Querruder erzeugen vor allem ein Rollmoment. Das Höhenruder verändert das Nickmoment. Das Seitenruder erzeugt ein Giermoment. Daneben gibt es Landeklappen, die Auftrieb und Widerstand verändern, und Spoiler, die Auftrieb verringern und Widerstand erhöhen können. Trimmklappen helfen, Steuerkräfte zu reduzieren. Die primären Steuerflächen wirken also vor allem auf die Drehbewegung; die tatsächliche Bewegung hängt zusätzlich von Flugzustand und Kopplung der Achsen ab.

## 01_03 — Der Flug als Höhenprofil

Duration: 45
Visual: flight

### Animation

Höhenprofil abschnittsweise zeichnen; Abzweigung für Go-around vor der Landung.

### Voice-over

Betrachten wir einen Flug als Höhenverlauf über der Zeit. Phase null ist das Rollen am Boden. Es folgen Start und Anfangssteigflug, weiterer Steigflug und Reiseflug. Nach dem Sinkflug schließen sich Landeanflug, Endanflug und Landung an. Phase acht ist wieder das Rollen am Boden. Wenn der Anflug abgebrochen wird, führt Phase neun, das Durchstarten, zurück in einen Steigflug. Das Höhenprofil ist rein schematisch und nicht maßstabsgetreu. Überlegt euch jetzt: Welche Steuerflächen beeinflussen primär welche Drehbewegung?


## 01_04 — Warum Tragflächen und Leitwerk Kräfte erzeugen

Duration: 75
Visual: forces

### Animation

Draufsicht mit Auftriebsvektoren, Schwerpunkt und Hebelarm; Kraftpaar als Rollmoment visualisieren.

### Voice-over

Ein Flugzeug ist kein Punkt, sondern ein Körper mit räumlich verteilten Kräften. Wir zeichnen zunächst zwei Auftriebskräfte an den Tragflächen ein. Sind sie gleich groß und symmetrisch verteilt, heben sich ihre Rollmomente im vereinfachten Modell auf. Ändert sich der Auftrieb einer Tragfläche relativ zur anderen, entsteht ein Drehmoment um die Längsachse. Entscheidend ist dabei nicht nur die Kraft, sondern auch ihr Abstand zur Drehachse. Ein kleiner Kraftunterschied weit außen kann dasselbe Moment erzeugen wie ein größerer Kraftunterschied nahe am Rumpf. Die mathematische Beschreibung lautet: Moment gleich Ortsvektor Kreuz Kraft. Das Kreuzprodukt gibt uns sowohl die Größe als auch die Richtung des Moments. Diese Darstellung lässt sich später auf alle drei Körperachsen übertragen. Wir ignorieren hier die aerodynamische Kopplung, damit die physikalische Ursache klar bleibt.

## 01_05 — Klappen, Spoiler und Trimmung

Duration: 72
Visual: secondary_controls

### Animation

Vergleich dreier schematischer Flügelprofile; Klappe nach unten, Spoiler nach oben, Trimmklappe am Ruder; Kräfte qualitativ.

### Voice-over

Die primären Steuerflächen dienen überwiegend der Änderung der Fluglage. Daneben gibt es Flächen mit anderen Aufgaben. Schauen wir zuerst auf einen vereinfachten Flügelquerschnitt. Eine ausgefahrene Landeklappe ändert die Profilgeometrie und erhöht bei geeigneten Flugzuständen den erreichbaren Auftrieb. Gleichzeitig steigt typischerweise der Widerstand. Dadurch kann das Flugzeug bei Start und Landung langsamer fliegen. Ein Spoiler hingegen stört die Strömung über dem Flügel, verringert den Auftrieb und erhöht meist den Widerstand. Am Boden kann damit die Last auf dem Fahrwerk vergrößert werden. Eine Trimmklappe am Ruder beeinflusst das Scharniermoment, sodass für einen stationären Zustand weniger dauerhafte Steuerkraft erforderlich ist. Die Skizzen geben nur Wirkungsrichtungen an, keine quantitativen aerodynamischen Kennwerte. Welche Bauform tatsächlich verwendet wird, hängt vom Flugzeugtyp ab.

## 01_06 — Rechenbeispiel: Moment einer Auftriebsdifferenz

Duration: 85
Visual: roll_example

### Animation

Hebelarm und Kraftvektoren mit 6 m, 12 kN und 10 kN; Rechnung erst nach Denkpause; Vorzeichen am Ende.

### Voice-over

Jetzt wenden wir das Hebelarmprinzip auf ein einfaches Zahlenbeispiel an. Beide Auftriebskräfte greifen idealisiert jeweils sechs Meter vom Schwerpunkt entfernt an. Auf der linken Seite wirken zwölf Kilonewton nach oben, auf der rechten zehn Kilonewton. Was ist das resultierende Rollmoment? Haltet das Video kurz an und versucht zunächst, beide Einzelmomente zu bestimmen. Wir verwenden die positive x-Achse nach vorne, y nach rechts und z nach unten. Die Kraft wirkt also in negative z-Richtung. Links ist auch die y-Koordinate negativ. Das Moment um x hat dort ein positives Vorzeichen. Rechts ist es negativ. Wir erhalten zweiundsiebzig minus sechzig Kilonewtonmeter, also plus zwölf Kilonewtonmeter. Das Flugzeug beginnt im Modell nach rechts zu rollen, sofern keine anderen Momente entgegenwirken. Wichtig: Wir haben damit ein Moment berechnet, keinen Rollwinkel. Für die zeitliche Bewegung benötigen wir zusätzlich die Trägheit des Flugzeugs.

## 01_07 — Nächste Folge: Das flugzeugfeste Koordinatensystem

Duration: 12
Visual: teaser

### Animation

Großer Pfeil nach rechts mit dem Hinweis „Nächste Folge“; Titel der folgenden Folge als Überschrift.

### Voice-over

Im nächsten Video legen wir ein Koordinatensystem ins Flugzeug und klären, was Rollen, Nicken und Gieren mit Drehraten und Freiheitsgraden zu tun haben.
