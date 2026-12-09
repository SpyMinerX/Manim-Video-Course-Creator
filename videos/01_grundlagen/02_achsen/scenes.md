# 02 · Die sechs Freiheitsgrade des Flugzeugs

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 02_01 — Das flugzeugfeste Koordinatensystem

Duration: 43
Visual: axes

### Animation

Isometrische Projektion, x vorwärts, y rechts, z abwärts; Achsen und positive Richtungen.

### Voice-over

Wir legen den Ursprung idealisiert in den Schwerpunkt des Flugzeugs. Die positive x-Achse zeigt nach vorne, die positive y-Achse nach rechts und die positive z-Achse nach unten. Diese Konvention bildet ein rechtshändiges Koordinatensystem. Wenn sich das Flugzeug dreht, drehen sich seine körperfesten Achsen mit. Für eine Ortsangabe auf der Erde benötigen wir später ein anderes Bezugssystem. Behaltet diesen Unterschied im Hinterkopf: Eine Geschwindigkeit in Körperkoordinaten ist nicht automatisch eine Geschwindigkeit in Nord- und Ostrichtung.

## 02_02 — Roll, Pitch und Yaw

Duration: 48
Visual: rotations

### Animation

Drei räumliche Drehungen einer projizierten Flugzeugsilhouette; je Achse Name, Achsbezeichnung (Längs-, Quer-, Hochachse), Wirkung und Drehrate; Hin- und Rückbewegung.

### Voice-over

Ein starrer Körper kann sich um jede seiner drei Achsen drehen. Rollen, englisch roll, ist die Drehung um die Längsachse x. Nicken, pitch, ist die Drehung um die Querachse y, und Gieren, yaw, die Drehung um die Hochachse z. Die positiven Drehrichtungen folgen der Rechte-Hand-Regel. Ein positives Rollen senkt in dieser Konvention die rechte Tragfläche; positives Nicken hebt die Nase und positives Gieren dreht die Nase nach rechts. Wir betrachten jede Drehung isoliert, damit die Zuordnung klar bleibt. In einem realen Flug sind Bewegungen oft gekoppelt. Die Winkelgeschwindigkeiten heißen p, q und r.

## 02_03 — Geschwindigkeiten, Kräfte und Momente

Duration: 57
Visual: notation

### Animation

Tabelle wie in der Vorlesung: Spalten x, y, z; Zeilen nacheinander Geschwindigkeit, Drehrate, Kraft, Moment; Hinweis Drehrate ungleich Lagewinkel.

### Voice-over

Zusätzlich zu den drei Drehfreiheitsgraden gibt es drei translatorische Freiheitsgrade. Entlang x, y und z heißen die Geschwindigkeitskomponenten u, v und w. Die Drehraten um diese Achsen sind p, q und r. Die entsprechenden Kraftkomponenten heißen X, Y und Z. Um dieselben Achsen wirken die Momente L, M und N. Jede Spalte der Tabelle bezieht sich also auf dieselbe Flugzeugachse. Die Drehraten p, q und r sind nicht mit den Lagewinkeln Phi, Theta und Psi gleichzusetzen. Insbesondere bei allgemeinen dreidimensionalen Bewegungen sind die Ableitungen der Eulerwinkel nicht einfach identisch mit den körperfesten Drehraten. Genau diese Notation brauchen wir später beim INS.


## 02_04 — Körperfest oder erdfest?

Duration: 75
Visual: moving_frame

### Animation

Kleines erdfestes Nord-Ost-Kreuz oben links, Flugzeug mit Geschwindigkeitspfeil; Kursänderung um 90 Grad; Geschwindigkeitsvektor bleibt körperfest nach vorne, Weltkomponenten ändern sich.

### Voice-over

Warum brauchen wir überhaupt verschiedene Koordinatensysteme? Stellen wir uns vor, ein Flugzeug fliegt mit einer Geschwindigkeit von hundert Metern pro Sekunde nach Norden. Im körperfesten System ist nur die Vorwärtskomponente u ungleich null, wenn wir Seiten- und Vertikalbewegung vernachlässigen. Nun dreht sich das Flugzeug um neunzig Grad nach rechts und fliegt nach Osten. Die Vorwärtsgeschwindigkeit u kann weiterhin hundert Meter pro Sekunde betragen. Im erdfesten Nord-Ost-System hat sich der Vektor dagegen vollständig geändert: Vorher hatte er eine Nordkomponente, jetzt eine Ostkomponente. Die physikalische Geschwindigkeit wird nicht durch die Wahl des Bezugssystems verändert; nur die Zahlen, mit denen wir sie beschreiben, hängen von den Achsen ab. Genau deshalb müssen Navigationsrechner Sensordaten transformieren. Im INS-Kapitel werden wir die zugehörigen Drehmatrizen systematisch herleiten. Hier genügt die geometrische Vorstellung.

## 02_05 — Drehrate ist nicht Drehwinkel

Duration: 72
Visual: rate_angle

### Animation

Zeitdiagramm mit konstanter Rollrate und ansteigendem Winkel, dann Rate null und Winkel konstant; Flächenprinzip.

### Voice-over

Ein häufiger Fehler besteht darin, eine Drehrate mit einem Winkel zu verwechseln. Stellen wir uns einen vereinfachten reinen Rollvorgang vor. Das Flugzeug beginnt in horizontaler Lage. Für vier Sekunden beträgt die Rollrate konstant fünf Grad pro Sekunde. Nach Ablauf dieser Zeit ist die Lage um zwanzig Grad gerollt. Wenn die Rollrate anschließend null ist, ändert sich der Winkel nicht weiter. Das Flugzeug ist also weiterhin geneigt. Der Zusammenhang ergibt sich aus der Integration der Drehrate über die Zeit. Im Diagramm entspricht die Winkeländerung der Fläche unter der Kurve. Diese Aussage gilt hier für die isolierte Drehung um eine feste Rollachse. Bei gleichzeitigem Rollen, Nicken und Gieren sind die körperfesten Raten und die Eulerwinkelableitungen durch eine Transformation verknüpft. Genau dieser Unterschied erklärt, warum ein Wendezeiger und ein Kreiselhorizont verschiedene Informationen liefern.

## 02_06 — Sechs Freiheitsgrade: Kontrollaufgabe

Duration: 80
Visual: dof_quiz

### Animation

Flugzustand mit u=80, v=0, w=0 und q=3°/s, Moment M; Auflösung schrittweise, Vergleich X und L.

### Voice-over

Überprüfen wir, ob wir die Notation wirklich verstanden haben. In einem vereinfachten Flugzustand beträgt die körperfeste Vorwärtsgeschwindigkeit achtzig Meter pro Sekunde, die Seiten- und Vertikalgeschwindigkeiten sind null. Gleichzeitig messen wir eine positive Nickrate von drei Grad pro Sekunde. Welche der sechs Geschwindigkeitskomponenten sind ungleich null? Welche Bezeichnung hat das Moment um die Nickachse? Haltet das Video an und schreibt die Komponenten getrennt auf. Die translatorischen Geschwindigkeiten lauten u gleich achtzig, v gleich null und w gleich null. Die Drehrate q beträgt drei Grad pro Sekunde. In unserem isolierten Beispiel sind p und r null. Das Nickmoment heißt M. Die Kraft in Vorwärtsrichtung heißt hingegen X und das Rollmoment L. Kraft, Geschwindigkeit, Moment und Drehrate sind unterschiedliche physikalische Größen. Eine gemessene Nickrate allein sagt nicht, welches Nickmoment gerade wirkt. Dazu wäre ein dynamisches Modell nötig.

## 02_07 — Nächste Folge: Avionik und Cockpit

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Als Nächstes öffnen wir das Cockpit: Wir vergleichen Six Pack und Glascockpit und fragen, welches Instrument welche Frage über den Flugzustand beantwortet.
