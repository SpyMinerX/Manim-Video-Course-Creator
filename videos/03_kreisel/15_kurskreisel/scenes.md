# 15 · Kurskreisel

Quelle: [TSF Kapitel 3](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/03_kreisel.tex) · Eigenständiges Lehrskript.

## 15_01 — Die Aufgabe des Kurskreisels

Duration: 51
Visual: e15_heading_task

### Animation

Kursskala mit Flugzeugsymbol und Nulllinie; das Flugzeug kurvt, die Skala dreht sich unter der Nulllinie; daneben die raumfeste, waagrechte Laufachse in der Draufsicht.

### Voice-over

Der Kurskreisel, englisch heading indicator, dient zur stabilen Anzeige der Flugrichtung, also des Azimuts. Im Instrument liegt die Laufachse des Läufers waagrecht in einer kardanischen Lagerung. Die Achse behält ihre Raumrichtung. Dreht das Flugzeug, dreht sich das Gehäuse um die Kursskala herum, und ihr lest den neuen Kurs an der feststehenden Nulllinie ab. Der Kreisel kennt allerdings keine Nordrichtung. Er hält nur die Richtung, die er einmal hat. Deshalb braucht er einen Nordbezug von außen, und er muss gegen Drift korrigiert werden. Genau darum geht es in dieser Folge.

## 15_02 — Aufbau im Explosionsmodell

Duration: 48
Visual: e15_exploded

### Animation

Zusammengesetztes Instrument fliegt auseinander: CASING, GIMBALS, GYRO, Kursskala, SLIP CLUTCH und SET KNOB; danach dreht der Einstellknopf über die Kupplung die Skala.

### Voice-over

Ein mechanischer Heading Indicator besteht aus wenigen Hauptteilen. Im Explosionsmodell erkennt ihr den Kreisel selbst, englisch GYRO, also den Läufer. Er sitzt in den Kardanrahmen, den GIMBALS: Der Läufer ist innen gelagert, außen sitzt der äußere Kardanrahmen. Alles steckt im Gehäuse, dem CASING. Vorne liegen die Kursskala mit der Nulllinie und der Einstellknopf, der SET KNOB. Mit ihm passt ihr den Kurs von Hand an, zum Beispiel an den Kompasskurs. Dazwischen liegt eine Rutschkupplung, die SLIP CLUTCH. Sie entkoppelt bestimmte Einstellbewegungen von der Lagerungsmechanik.

## 15_03 — Ideal und real

Duration: 50
Visual: e15_real_errors

### Animation

Lagerung mit exzentrischem Schwerpunkt: Beschleunigungskraft am Hebelarm erzeugt ein Moment, die Laufachse wandert langsam aus; rechts die realen Störquellen.

### Voice-over

In Folge dreizehn haben wir die ideale kardanische Lagerung beschrieben. Reale Instrumente weichen davon ab. Schwerpunkte liegen exzentrisch oder verlagern sich thermisch. Lager haben Reibung, Kugellager sind unvollkommen. Elastische Stromzuführungen und Verformungen unter Vibration leiten Kräfte ein. Antrieb und Lagerung erzeugen Störmomente. Jedes dieser Momente wirkt nach dem Drallsatz auf den Kreisel und lässt ihn präzedieren. Das ist reale Drift und realer Kippfehler. Unterscheidet sie sauber von der scheinbaren Drift aus der letzten Folge: Die scheinbare Drift entsteht durch die Erdrotation, die reale Drift durch Unvollkommenheiten des Geräts.

## 15_04 — Drei Fehlerklassen

Duration: 71
Visual: e15_drift_classes

### Animation

Schematisches Diagramm Störmoment über Beschleunigung: Gerade durch den Ursprung, Parabel und Konstante; Marker bei +a und −a zeigen das Vorzeichen des Moments.

### Voice-over

Reale Drift lässt sich nach ihrer Abhängigkeit von der Beschleunigung einteilen. Erste Klasse: beschleunigungsproportionale Drift. Verlaufen die Rahmenachsen nicht durch die gemeinsamen Schwerpunkte der getragenen Bauteile, wirken Beschleunigungskräfte über einen Hebelarm als Drehmoment. Ursachen sind etwa mangelhafte statische Auswuchtung oder ungleichmäßig verteiltes Schmiermittel. Kehrt sich die Beschleunigung um, kehrt sich auch das Moment um. Zweite Klasse: beschleunigungsquadratische Drift. Hier verformen sich Bauteile durch Kräfte und Momente, etwa durch Vibrationen oder unausgewuchtete Läufer. Das Besondere: Das Störmoment kann seine Richtung behalten, selbst wenn die Beschleunigung ihre Richtung umkehrt. Dritte Klasse: beschleunigungsunabhängige Drift durch elastische Stromzuführungen, unvollkommene Kugellager, Turbinenmomente in druckluftgetragenen Lagern oder elektromagnetische Wechselwirkungen. Ein Beispiel ist die Day-to-Day Drift: Ein Wellenlager verschiebt sich thermisch und bildet sich beim Abkühlen wegen der Reibung nicht vollständig zurück.

## 15_05 — Stützung in der Horizontalebene

Duration: 58
Visual: e15_support_horizontal

### Animation

Laufachse kippt aus der gestrichelten Horizontalebene; Lotfühler meldet die Neigung; Korrekturmoment um die Hochachse, dL zeigt nach unten, die Achse präzediert zurück in die Waagrechte.

### Voice-over

Wegen scheinbarer und realer Drift braucht der Kurskreisel Korrekturen. Die Vorlesung nennt zwei Regelungsaufgaben: Stützung und Führung. Beginnen wir mit der Stützung in der Horizontalebene. Die Laufachse soll waagrecht liegen. Kippt sie aus der Horizontalebene heraus, stellt ein Lotfühler diese Neigung fest. Nun kommt die Präzession ins Spiel. Ein Korrekturmoment soll die Achse nicht direkt zurückdrücken, sondern sie zurück präzedieren lassen. Nach dem Drallsatz zeigt d L in Richtung des Moments. Die Achsspitze soll sich nach unten bewegen, also muss das Moment um die Hochachse wirken. Ist die Achse wieder waagrecht, meldet der Lotfühler keine Neigung mehr, und das Moment verschwindet.

## 15_06 — Stützung in der Fahrzeugebene

Duration: 39
Visual: e15_support_frame

### Animation

Innenrahmen läuft aus dem rechten Winkel zum Außenrahmen heraus, die Laufachse nähert sich der äußeren Rahmenachse; die Stützung stellt die 90° wieder her.

### Voice-over

Eine zweite Stützung betrifft die Rahmen selbst. Die Stützung in der Fahrzeugebene stellt sicher, dass Innen- und Außenrahmen ihre rechtwinklige Lage zueinander behalten. Warum ist das wichtig? Kippt der Innenrahmen aus dem rechten Winkel heraus, nähert sich die Laufachse der äußeren Rahmenachse. Fallen beide zusammen, liegen die Rahmen in einer Ebene, und ein Drehfreiheitsgrad geht verloren. Die Stützung hält den Winkel zwischen den Rahmen deshalb bei neunzig Grad.

## 15_07 — Führung im Azimut

Duration: 56
Visual: e15_slaving

### Animation

Regelkreis: Nordgeber und Kreiselkurs werden verglichen, Regler, Drehmomentgeber, Kreisel; Signalpunkte laufen im Kreis; in Polnähe öffnet ein Schalter die magnetische Führung.

### Voice-over

Die zweite Regelungsaufgabe ist die Führung im Azimut. Die Kreiselreferenz wird laufend mit einem Nordgeber verglichen, etwa einem Magnetkompass oder einem Induktionskompass. Ihr seht den Regelkreis: Nordgeber und Kreiselkurs werden verglichen, die Differenz geht an einen Regler. Der Regler steuert einen Drehmomentgeber, und dessen Moment lässt den Kreisel im Azimut präzedieren, bis die Abweichung verschwindet. So wird die Drift nachgeführt. Ein so geführter Kreisel ist ein gefesselter Kreisel, ein slaved gyro. In Polnähe kann die magnetische Führung abgeschaltet werden, weil der magnetische Nordbezug dort unzuverlässig wird. Dann läuft der Kreisel frei, und ihr müsst mit seiner Drift rechnen.

## 15_08 — Kontrollfrage: Warum wandert der Kurs?

Duration: 49
Visual: e15_quiz

### Animation

Frage, Denkpause, dann scheinbare und reale Ursache, Führung als Korrektur und die Rolle der Stützung.

### Voice-over

Kontrollfrage: Ein Kurskreisel wandert im Kurs weg. Nennt eine scheinbare und eine reale Ursache, und sagt, welche Regelungsaufgabe die Wanderung im Azimut korrigiert. Haltet kurz an. Die scheinbare Ursache ist die Erddrehung mit fünfzehn Grad pro Stunde mal Sinus der Breite. Eine reale Ursache ist zum Beispiel ein exzentrischer Schwerpunkt, Lagerreibung oder eine elastische Stromzuführung. Korrigiert wird die Wanderung im Azimut durch die Führung mit einem Nordgeber. Die Stützung sorgt dagegen dafür, dass die Laufachse in der Horizontalebene bleibt und die Rahmen rechtwinklig zueinander stehen.

## 15_09 — Nächste Folge: Kreiselhorizont und Wendezeiger

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Ein Kreisel zeigt den Kurs. Zwei weitere Kreisel zeigen Fluglage und Drehrate, und beide nutzen dafür auf ganz unterschiedliche Weise die Präzession.
