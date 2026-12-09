# 35 · Primärradar

Quelle: [TSF Kapitel 7](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/07_radar_primaer.tex) · Eigenständiges Lehrskript.

## 35_01 — Ortung durch Reflexion

Duration: 64
Visual: e35_echo

### Animation

Radarstation links am Boden, Flugzeug in der Luft. Ein gebündelter Wellenzug läuft zum Flugzeug, ein schwächeres, breit gestreutes Echo läuft zurück. Rechts erscheinen die Merkmale des Primärradars: passiv aus Sicht des Ziels, keine codierte Antwort, autonom ohne Transponder.

### Voice-over

Willkommen im letzten Kapitel unseres Kurses: Radar. Wir beginnen mit dem Primärradar. Stellt euch eine Bodenstation vor, die einen kurzen Funkimpuls in Richtung eines Flugzeugs schickt. Das Flugzeug sendet dabei selbst nichts. Es reflektiert lediglich einen Teil der eintreffenden Welle, und dieses schwache Echo läuft zurück zur Station. In der Vorlesung wird das Primärradar deshalb als passives Ortungsverfahren bezeichnet. Passiv bezieht sich hier auf das Ziel: Es liefert keine eigene, codierte Antwort, sondern wirft nur das Radarsignal zurück. Für die Bodenstation ist das ein großer Vorteil. Das Verfahren ist gegenüber den Luftfahrzeugen autonom. Es braucht keinen Transponder an Bord und erfasst deshalb auch Flugzeuge, die nicht mitarbeiten oder deren Bordanlage ausgefallen ist.

## 35_02 — Wie sich Radarwellen nutzen lassen

Duration: 63
Visual: e35_waves

### Animation

Antenne links. Nacheinander: gerader Strahl (geradlinige Ausbreitung), kurzer Impuls auf einer kleinen Zeitachse, gebündelte Antennenkeule, Hindernis mit kleinem zurückgestreutem Anteil. Rechts die drei Eigenschaften als Liste.

### Voice-over

Warum funktioniert das überhaupt? Die Vorlesung nennt drei Eigenschaften elektromagnetischer Wellen, die das Radar ausnutzt. Erstens breiten sie sich annähernd geradlinig aus. Die Richtung, aus der ein Echo kommt, verrät also die Richtung zum Ziel. Zweitens lassen sie sich als kurze Impulse aussenden. Ein kurzer Impuls hat einen klaren Anfang, sodass wir den Sendezeitpunkt und später den Empfangszeitpunkt des Echos markieren können. Drittens kann man sie mit gerichteten Antennen bündeln. Statt in alle Richtungen zu strahlen, konzentriert die Antenne die Energie in einer schmalen Keule. Trifft der Impuls auf ein Hindernis, wird ein Teil der Energie zurückgestreut. Nur dieser kleine Teil kommt wieder beim Radar an und wird dort ausgewertet.

## 35_03 — Laufzeit und Entfernung

Duration: 70
Visual: e35_range

### Animation

Oben Radar und Ziel mit Hinweg- und Rückwegpfeil sowie der einfachen Entfernung D. Unten eine Zeitachse mit Sendeimpuls, Echopuls und der Laufzeit Δt. Rechts die Herleitung D = cΔt/2 und die Umrechnung 1 µs ≈ 300 m Weg ≈ 150 m Entfernung.

### Voice-over

Jetzt messen wir. Auf der Zeitachse markieren wir den Sendeimpuls und etwas später den Echopuls. Den Abstand dazwischen nennen wir Delta t, die gesamte Laufzeit des Echos. In dieser Zeit legt die Welle mit Lichtgeschwindigkeit c den Weg c mal Delta t zurück. Dieser Weg ist aber nicht die Entfernung zum Ziel, sondern Hinweg und Rückweg zusammen. Die einfache Entfernung D ist deshalb die Hälfte: D gleich c mal Delta t durch zwei. Die Zwei im Nenner vergisst man leicht, also merkt euch die Notation aus der Mitschrift. Delta t ist immer die gesamte Laufzeit, c mal Delta t die Länge von Hin- und Rückweg und D die einfache Entfernung. Eine Mikrosekunde Laufzeit entspricht ungefähr dreihundert Metern Weg, also hundertfünfzig Metern Entfernung.

## 35_04 — Die Messkette

Duration: 54
Visual: e35_chain

### Animation

Blockkette Front-End → Radarkopf; abgestrahlte Pulse laufen zum Ziel, Echopulse zurück; aus Δt entsteht in der Auswertung die Entfernung D.

### Voice-over

Wie ist ein solches Primärradar aufgebaut? Die Vorlesung beschreibt die Messkette mit wenigen Begriffen. Am Anfang steht das Front-End, also die Elektronik, die die Impulse erzeugt und die Echos verarbeitet. Daran schließt sich der Radarkopf mit der Antenne an. Er strahlt die Pulse ab und empfängt die zurückkommenden Echopulse. Aus dem Zeitabstand Delta t zwischen Sende- und Echopuls wird die Entfernung D berechnet. Senden und Empfangen laufen hier über dieselbe Antenne. Während der kurze Puls unterwegs ist, hört der Radarkopf auf das Echo. Genau diese gemeinsame Antenne nehmen wir später auch in der Radargleichung an.

## 35_05 — Azimut und Höhenwinkel

Duration: 63
Visual: e35_elevation

### Animation

Schräg gesehene Azimutkreisfläche mit N, O, S, W; Radar im Zentrum, Ziel darüber. Azimutwinkel auf der Kreisfläche, Höhenwinkel vom Horizont nach oben (positiv), gestrichelt eine Richtung unter dem Horizont (negativ).

### Voice-over

Die Entfernung allein legt einen Ort noch nicht fest. Ein Echo aus einer bestimmten Entfernung kann aus jeder Richtung kommen. Das Radar braucht also zusätzlich die Richtung, aus der das Echo eintrifft. Weil die Antenne gebündelt abstrahlt, ist das die Richtung, in die sie gerade zeigt. In der Horizontalen ist das der Azimut, dargestellt auf einer Kreisfläche mit den Bezügen Nord, Ost, Süd und West. In der Vertikalen messen wir den Höhenwinkel. Seine Nullrichtung ist der Horizont. Winkel oberhalb des Horizonts zählen positiv, Winkel darunter negativ. Der englische Begriff lautet Elevation, abgekürzt E L. Mit Entfernung, Azimut und Höhenwinkel ist die Position des Ziels relativ zur Radarstation im Raum bestimmt.

## 35_06 — Vom Echo zur Flugspur

Duration: 53
Visual: e35_track

### Animation

Rundsicht-Radarbild mit Entfernungsringen und rotierendem Strahl. Bei jedem Umlauf leuchtet ein neues Echo auf, ältere verblassen; danach werden die Punkte zu einer Flugspur verbunden.

### Voice-over

Ein rotierendes Primärradar überstreicht den Luftraum immer wieder. Bei jedem Umlauf liefert ein Flugzeug ein neues Echo an einer etwas anderen Stelle. Die Vorlesung beschreibt, wie aufeinanderfolgende Positionen zu einer Flugspur zusammengefasst werden, englisch Track. Aus einzelnen Punkten wird so eine Bewegung mit Richtung. Diese Tracks lassen sich gemeinsam mit Daten anderer Quellen anzeigen. Eine solche Quelle lernt ihr in Folge achtunddreißig kennen: das Sekundärradar, das Kennung und Höhe liefert. Als Kernaussage gilt: Das Primärradar gewinnt die Entfernung aus der Laufzeit des Echos und erkennt ein Ziel an der Energie, die zurückkommt.

## 35_07 — Kontrollfrage

Duration: 47
Visual: e35_quiz

### Animation

Aufgabe Δt = 100 µs, Denkpause, dann Rechenweg cΔt = 30 km und D = 15 km; zweite Frage zum Transponder mit Antwort.

### Voice-over

Zeit für eine Kontrollfrage. Ein Echo trifft hundert Mikrosekunden nach dem Sendeimpuls ein. Wie weit ist das Ziel entfernt? Haltet kurz an und rechnet selbst. Die Lösung: c mal Delta t ergibt drei mal zehn hoch acht Meter pro Sekunde mal hundert Mikrosekunden, also dreißig Kilometer. Das ist der gesamte Weg hin und zurück. Die Entfernung ist die Hälfte, also fünfzehn Kilometer. Zweite Frage: Kann ein Primärradar ein Flugzeug ohne Transponder orten? Ja, denn es nutzt nur die Reflexion und ist deshalb autonom.

## 35_08 — Nächste Folge: Radarimpulse

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

In der nächsten Folge senden wir ganze Impulsfolgen und klären, warum ein weit entferntes Echo plötzlich viel zu nah erscheinen kann.
