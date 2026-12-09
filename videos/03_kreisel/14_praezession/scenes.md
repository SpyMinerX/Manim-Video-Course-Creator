# 14 · Präzession, Nutation und Drift

Quelle: [TSF Kapitel 3](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/03_kreisel.tex) · Eigenständiges Lehrskript.

## 14_01 — Ein Moment ändert den Drall

Duration: 65
Visual: e14_dl_vector

### Animation

Vektorbild aus der Mitschrift: L(t), senkrechtes dL, L(t+dt); danach viele kleine Schritte, die Spitze von L läuft auf einem Kreis.

### Voice-over

Im kräftefreien Fall bleibt der Drall konstant. Greift dagegen ein äußeres Drehmoment M an, ändert sich der Drehimpuls. Das ist der Drallsatz: M gleich d L nach d t. Lest die Gleichung als Vektorgleichung. In einem kurzen Zeitabschnitt d t kommt zum Drall L von t die Änderung d L hinzu, und d L zeigt in Richtung des Moments. Steht das Moment senkrecht auf dem Drall, wird L dabei kaum länger. Der Vektor dreht sich vor allem. Aus L von t wird L von t plus d t, mit fast gleicher Länge, aber neuer Richtung. Wiederholen wir diesen Schritt immer wieder, wandert die Spitze von L auf einem Kreis. Genau das ist die Präzession.

## 14_02 — Präzession am schweren Kreisel

Duration: 60
Visual: e14_heavy_gyro

### Animation

Räumliche Skizze: Säule mit Stützpunkt, waagrechte Laufachse, drehender Rotor; Gewichtskraft, Hebelarm, Moment und Drall als Pfeile; die Achse schwenkt waagrecht um die Säule.

### Voice-over

Schauen wir uns ein konkretes Beispiel an. Ein Kreisel ist an einem Ende drehbar abgestützt, seine Laufachse liegt waagrecht. Am Rotor greift die Gewichtskraft F gleich m g an, im wirksamen Hebelarm l vom Stützpunkt. Das erzeugt das Moment M gleich F mal l, also m g l. Ein nicht drehender Körper würde einfach nach unten kippen. Der schnell drehende Kreisel tut etwas anderes. Das Moment zeigt waagrecht und senkrecht zur Laufachse. Also ändert sich auch der Drall waagrecht, und die Achse schwenkt in der Horizontalen um den Stützpunkt. Die Kreiselachse präzediert in einer Drehebene senkrecht zur Krafteinleitung, statt in Richtung der Kraft zu kippen.

## 14_03 — Die Präzessionsgeschwindigkeit

Duration: 68
Visual: e14_precession_rate

### Animation

Kleiner Drehwinkel dα zwischen L und L+dL; Herleitung Ω_P ≈ M/L; zwei Draufsichten: einfacher und doppelter Drall, der doppelte präzediert halb so schnell.

### Voice-over

Wie schnell präzediert die Achse? Wir bleiben beim Vektorbild. In der Zeit d t ändert sich der Drall um d L gleich M mal d t. Weil d L senkrecht auf L steht, dreht sich der Vektor dabei um den kleinen Winkel d Alpha gleich d L durch L. Setzen wir d L ein und teilen durch d t, erhalten wir die Präzessions-Winkelgeschwindigkeit: Omega P ist ungefähr M durch L. Das Ungefähr-Zeichen erinnert an die Annahmen: geeignete Orientierung und näherungsweise konstante Drallgröße. Die Formel sagt zweierlei. Ein größeres Moment lässt die Achse schneller wandern. Ein größerer Drall macht sie träger: Doppelter Drall bedeutet bei gleichem Moment halbe Präzessionsgeschwindigkeit. Auch hier zeigt sich, warum ein großer Drall die Richtung stabilisiert.

## 14_04 — Zusatzgewicht und Ausgleichsgewicht

Duration: 52
Visual: e14_counterweight

### Animation

Ausbalancierte Kreiselachse mit drehendem Rotor; ein Zusatzgewicht erzeugt ein Moment und Präzession; ein Ausgleichsgewicht stoppt die Präzession, der Rotor dreht weiter.

### Voice-over

Zur Veranschaulichung zeichnet man oft ein Zusatzgewicht und ein Ausgleichsgewicht an. Hängt ein Zusatzgewicht an der Achse, entsteht ein Moment, und die Achse präzediert. Bringt ein Ausgleichsgewicht auf der anderen Seite das Moment wieder auf null, hört die Präzession auf. Die Achse bleibt dann stehen, obwohl der Rotor weiter schnell rotiert. Daran seht ihr einen häufigen Denkfehler: Präzession ist nicht die Eigendrehung des Rotors. Die Eigendrehung ist schnell und erzeugt den Drall. Die Präzession ist die langsame Schwenkbewegung der ganzen Achse, und sie hält nur an, solange ein äußeres Moment wirkt.

## 14_05 — Nutation

Duration: 47
Visual: e14_nutation

### Animation

Räumliche Skizze mit senkrechter Raumachse R; die Spitze der Figurenachse läuft auf einem großen Kreis (P) mit überlagerten kleinen Schleifen (N).

### Voice-over

Präzession und Nutation werden oft verwechselt. Die Nutation ist eine überlagerte, kleinere Taumelbewegung. Sie tritt auf, wenn die momentane Drehachse gegenüber der Figurenachse geneigt ist. Dann taumelt die momentane Achse um die Figurenachse. In einer schematischen Darstellung unterscheidet man deshalb drei Dinge: die Raumachse R, um die herum die Präzession P als große, langsame Bewegung abläuft, und die Nutation N als kleine, schnellere Schleifen, die dieser Bahn überlagert sind. Präzession, Nutation und die Lage der Raumachse müssen also räumlich und zeitlich auseinandergehalten werden.

## 14_06 — Scheinbare Drift durch die Erddrehung

Duration: 67
Visual: e14_apparent_drift

### Animation

Zwei Draufsichten vom Nordpol aus: links ein Kreisel am Pol, unter dem sich die Erde wegdreht; rechts ein Kreisel am Äquator, der mitgeführt wird und gegenüber dem Horizont kippt; Stundenzähler bis sechs Stunden.

### Voice-over

Jetzt kommt eine Bewegung hinzu, die gar nicht vom Kreisel stammt. Ein idealer Kreisel ist raumstabil, seine Achse bleibt im Raum stehen. Wir beobachten ihn aber von der Erde aus, und die Erde dreht sich: einmal in vierundzwanzig Stunden, also etwa fünfzehn Grad pro Stunde. Für einen Beobachter auf der Erde scheint der Kreisel deshalb seine Ausrichtung zu ändern. Am Pol dreht sich der Boden unter der waagrechten Achse weg: Die Achse scheint im Azimut zu wandern, nach sechs Stunden um neunzig Grad. Zeigt die Achse am Äquator nach Osten, kippt sie dagegen mit der Zeit gegenüber dem Horizont. Wichtig: Die Erdrotation ist kein Defekt des Kreiselgeräts. Der Kreisel macht alles richtig; nur unser Bezugssystem dreht sich.

## 14_07 — Zerlegung der Erddrehrate

Duration: 64
Visual: e14_earth_components

### Animation

Meridianschnitt der Erde; am Ort mit Breite φ wird der Erddrehvektor parallel zur Erdachse angetragen und in Lot- und Nordkomponente zerlegt.

### Voice-over

Warum hängt das von der Breite ab? Wir zerlegen den Vektor der Erddrehrate am Beobachtungsort. Er liegt parallel zur Erdachse. Am Ort mit der Breite Phi zerlegen wir ihn in eine vertikale Komponente entlang der Lotrichtung und eine horizontale Komponente in Nordrichtung. Der Winkel zwischen Erdachse und Horizontalebene ist gerade die Breite. Die vertikale Komponente ist deshalb fünfzehn Grad pro Stunde mal Sinus Phi. Sie dreht den Horizont unter dem Kreisel weg und erzeugt die scheinbare Azimutdrift Psi Punkt. Die horizontale Komponente ist fünfzehn Grad pro Stunde mal Kosinus Phi. Sie kippt den Horizont und erzeugt das scheinbare Kippen Theta Punkt. In Teilen der Mitschrift heißt die Breite übrigens Delta statt Phi.

## 14_08 — Drift und Kippen über der Breite

Duration: 67
Visual: e14_drift_curve

### Animation

Diagramm über der Breite 0° bis 90°: Sinuskurve für die Azimutdrift, Kosinuskurve für das Kippen; Marker läuft bis 45°, beide Werte ≈ 10,6 °/h.

### Voice-over

Tragen wir beide Komponenten über der Breite auf. Die Sinuskurve für die Azimutdrift beginnt am Äquator bei null und erreicht an den Polen fünfzehn Grad pro Stunde. Die Kosinuskurve für das Kippen verläuft genau umgekehrt: maximal am Äquator, null an den Polen. Bei fünfundvierzig Grad Breite sind beide gleich groß, jeweils etwa zehn Komma sechs Grad pro Stunde. Ein Kurskreisel ohne Führung würde dort allein durch die Erddrehung in einer Stunde scheinbar rund zehn Grad im Kurs wandern. Für Ortsänderungen nennt die Mitschrift zusätzliche Terme plus minus Delta Lambda mal Sinus beziehungsweise Kosinus der Breite. Dort ist aber nicht eindeutig festgelegt, auf welche Zeit sich Delta Lambda bezieht. Wir deuten diese Zusatzterme deshalb nicht als eigene Drehrate.

## 14_09 — Kontrollfrage: Drei Bewegungen

Duration: 50
Visual: e14_quiz

### Animation

Frage aus der Lernfragensammlung, Denkpause, dann drei farbige Antworten mit Formeln; Zusatzfrage zum Äquator.

### Voice-over

Kontrollfrage aus der Lernfragensammlung: Wodurch unterscheiden sich Präzession, Nutation und scheinbare Drift? Denkt kurz darüber nach. Präzession ist die Ausweichbewegung der Achse auf ein äußeres Drehmoment, mit Omega P ungefähr M durch L. Nutation ist eine überlagerte, kleinere Taumelbewegung, wenn momentane Drehachse und Figurenachse nicht zusammenfallen. Die scheinbare Drift ist überhaupt keine Bewegung des Kreisels im Raum. Sie entsteht, weil wir von der rotierenden Erde aus beobachten, im Azimut mit fünfzehn Grad pro Stunde mal Sinus der Breite. Zusatzfrage: Wo verschwindet die scheinbare Azimutdrift? Richtig, am Äquator.

## 14_10 — Nächste Folge: Kurskreisel

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Scheinbare und echte Drift lassen jeden Kreisel wandern. Wie hält der Kurskreisel trotzdem seinen Kurs? Mit Stützung, Führung und einem Blick auf Fehlerquellen.
