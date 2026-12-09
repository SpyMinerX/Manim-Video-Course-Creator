# 13 · Drehimpuls und Kardanlager

Quelle: [TSF Kapitel 3](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/03_kreisel.tex) · Eigenständiges Lehrskript.

## 13_01 — Kreisel im Cockpit

Duration: 42
Visual: e13_cockpit

### Animation

Sechs Rundinstrumente in zwei Reihen; die drei Druckinstrumente färben sich blau, die drei Kreiselinstrumente grün mit drehendem Läufersymbol; Kompass als zusätzlicher Richtungsbezug.

### Voice-over

Im klassischen Cockpit stehen sechs Hauptinstrumente: Fahrtmesser, Kreiselhorizont, Höhenmesser, Wendezeiger, Kurskreisel und Variometer. Ein Magnetkompass liefert zusätzlich einen Richtungsbezug. Diese Instrumente gehören zu verschiedenen Messsystemen. Fahrtmesser, Höhenmesser und Variometer arbeiten mit Luftdruck. Kurskreisel, Kreiselhorizont und Wendezeiger verwenden dagegen einen schnell rotierenden Kreisel als mechanische Referenz. In diesem Kapitel klären wir, warum ein drehender Läufer überhaupt eine Referenz sein kann und wie man ihn lagert, damit sich das Flugzeug um ihn herum bewegen darf.

## 13_02 — Was ist ein Kreisel?

Duration: 42
Visual: e13_symmetric

### Animation

Kugel, Zylinder, Kegel und Rad mit gestrichelter Figurenachse; danach dreht sich ein Rad um seine Laufachse.

### Voice-over

Ein Kreisel ist ein schnell rotierender starrer Körper. Je nach Lagerung kann seine Drehachse mehrere Drehfreiheitsgrade besitzen. Besonders einfach ist der symmetrische Kreisel: Massenverteilung und Geometrie sind rotationssymmetrisch. Die Symmetrieachse nennen wir Figurenachse. Typische Formen sind Kugeln, Zylinder, Kegel und Räder. Im Instrument heißt der rotierende Körper Läufer, die Achse, um die er sich dreht, heißt Laufachse. Im idealen Instrument ist die Laufachse eine Hauptträgheitsachse des Läufers, beim symmetrischen Läufer also seine Figurenachse.

## 13_03 — Der Drall L = J·ω

Duration: 73
Visual: e13_angular_momentum

### Animation

Schräg gesehene Läuferscheibe mit zwei Massenelementen dm bei verschiedenen Radien; Scheibe dreht, Drallpfeil wächst entlang der Laufachse; Formeln L=Jω und J=∫r²dm.

### Voice-over

Die wichtigste Größe des Kreisels ist sein Drall, also sein Drehimpuls. Er ist das Produkt aus dem Trägheitsmoment J um die Figurenachse und der Winkelgeschwindigkeit Omega: L gleich J mal Omega. Omega und L zeigen dabei entlang der Laufachse. Woher kommt J? Wir zerlegen den Läufer gedanklich in kleine Massenelemente d m. Jedes Element trägt mit seiner Masse mal dem Quadrat seines Abstands r zur Achse bei. Die Summe über alle Elemente ist das Integral über r Quadrat d m. Weil der Abstand quadratisch eingeht, zählt Masse am Rand viel mehr als Masse nahe der Achse. Und je schneller der Läufer dreht, desto größer wird der Drall. Behaltet beides für die Kontrollfrage im Hinterkopf. In älterer Notation findet ihr für den Drall übrigens auch den Buchstaben T.

## 13_04 — Sechs Freiheitsgrade

Duration: 49
Visual: e13_dof

### Animation

Projizierte Flugzeugsilhouette mit Körperachsen verschiebt sich entlang x, y und z und dreht sich danach um jede Achse; rotatorische Freiheitsgrade hervorgehoben.

### Voice-over

Ein starrer Körper besitzt im Raum sechs Bewegungsfreiheitsgrade: drei translatorische, also Verschiebungen entlang x, y und z, und drei rotatorische, also Drehungen um diese Achsen. Das kennt ihr bereits von den Flugzeugachsen. Für das Kreiselinstrument sind die rotatorischen Freiheitsgrade entscheidend. Der Läufer selbst dreht sich um seine Laufachse; das ist seine Eigendrehung. Damit die Laufachse ihre Raumrichtung behalten kann, während das Flugzeug rollt, nickt und giert, braucht sie zusätzlich die Freiheit, um zwei weitere Achsen zu schwenken. Wie das mechanisch gelingt, zeigt die nächste Szene.

## 13_05 — Die kardanische Lagerung

Duration: 49
Visual: e13_gimbal

### Animation

Kardanische Lagerung von außen nach innen aufbauen: Gestell, äußere Rahmenachse, Außenrahmen, innere Rahmenachse, Innenrahmen, Läufer mit Laufachse; farbige Beschriftung rechts; gemeinsamer Schnittpunkt der Achsen.

### Voice-over

Diese Schwenkfreiheit liefert die kardanische Lagerung. Wir bauen sie von außen nach innen auf. Außen sitzt das Gestell, das fest mit dem Flugzeug verbunden ist. Im Gestell ist der Außenrahmen um die äußere Rahmenachse drehbar gelagert. Im Außenrahmen sitzt der Innenrahmen, drehbar um die innere Rahmenachse. Die beiden Rahmenachsen stehen senkrecht aufeinander. Im Innenrahmen schließlich rotiert der Läufer um seine Laufachse, die wiederum senkrecht zur inneren Rahmenachse steht. Im idealen Modell verlaufen alle Lagerachsen durch einen gemeinsamen Schwerpunkt. Die Zeichnung ist schematisch und nicht maßstäblich.

## 13_06 — Richtungsstabilität

Duration: 59
Visual: e13_rigidity

### Animation

Das Gestell giert und nickt mit dem Flugzeug; Außen- und Innenrahmen stellen sich nach, der Drallpfeil der Laufachse bleibt raumfest; gestrichelte Referenzrichtung.

### Voice-over

Warum ist ein großer Drall nützlich? Das erste Kreiselgesetz der Vorlesung beschreibt die Richtungsstabilität: Bei hinreichend großem Drall ist die Achsenrichtung gegen störende Drehmomente unempfindlicher. Im Grenzfall des ideal kräftefreien Kreisels wirkt gar kein Moment. Dann behält die Figurenachse ihre Richtung im Raum bei, auch wenn der Stützpunkt bewegt wird. Seht euch die Animation an: Das Gestell dreht und neigt sich mit dem Flugzeug, die Rahmen stellen sich nach, aber der Pfeil der Laufachse zeigt weiter in dieselbe Raumrichtung. Genau diese raumfeste Richtung nutzen die Instrumente als Referenz. Für leichte Flugzeuginstrumente setzt man einen Rotor mit möglichst geringer Masse und hoher Drehzahl ein.

## 13_07 — Was ideal heißt

Duration: 47
Visual: e13_ideal

### Animation

Statische Lagerung mit drehendem Läufer; zu jeder Voraussetzung wird das betroffene Bauteil hervorgehoben: Laufachse, gemeinsamer Schwerpunkt, Rahmen, Lager.

### Voice-over

Die ideale kardanische Lagerung beruht auf mehreren Voraussetzungen. Erstens: Die Laufachse ist eine Hauptträgheitsachse des Läufers. Zweitens: Die Rahmenachsen schneiden sich in einem gemeinsamen Schwerpunkt der getragenen Bauteile. Drittens: Alle Bauteile sind starr und ändern ihre Länge nicht mit der Temperatur. Viertens: Die Lager sind reibungsfrei, und es gibt keinen Luftwiderstand. Unter diesen Bedingungen leitet die Lagerung keine unerwünschten Momente in den Kreisel ein. Reale Instrumente erfüllen diese Bedingungen nie perfekt. Die Abweichungen erzeugen echte Drift, die wir beim Kurskreisel genauer einordnen.

## 13_08 — Frei, gefesselt oder gestützt

Duration: 43
Visual: e13_restraint

### Animation

Vier Felder: freier Kreisel mit raumfester Achse, gefesselter Kreisel mit Kompassbezug, schwerkraftgestützter Kreisel mit Pendel, Wendezeiger-Rahmen mit Rückstellfeder.

### Voice-over

Nicht jedes Kreiselinstrument nutzt die volle Freiheit. Ein freier Kreisel behält im Idealfall seine Raumrichtung. Ein gefesselter Kreisel, englisch slaved gyro, wird über einen äußeren Bezug nachgeführt, beim Kurskreisel etwa über einen Kompass. Ein schwerkraftgestützter Kreisel, englisch earth-tied gyro, wird über die Schwerkraft auf die Lotrichtung ausgerichtet; das nutzt der Kreiselhorizont. Beim Wendezeiger schließlich ist ein Drehfreiheitsgrad durch eine Rückstellfeder begrenzt. Diese Fesselung ist dort gewollt, denn gerade die Auslenkung gegen die Feder wird zur Anzeige.

## 13_09 — Kontrollfrage: Drall und Lagerung

Duration: 51
Visual: e13_quiz

### Animation

Fragen einblenden, Denkpause, dann Lösungen: doppelte Drehzahl verdoppelt L, doppelter Abstand vervierfacht den Beitrag zu J; Bauteile der Lagerung.

### Voice-over

Zeit für eine Kontrollfrage. Was passiert mit dem Drall eines Läufers, wenn ihr seine Drehzahl verdoppelt? Und was passiert mit dem Beitrag eines Massenelements zum Trägheitsmoment, wenn es doppelt so weit von der Achse entfernt sitzt? Haltet das Video kurz an. Die Lösung: Der Drall ist proportional zur Winkelgeschwindigkeit, er verdoppelt sich also. Der Beitrag zum Trägheitsmoment wächst mit dem Quadrat des Abstands, er vervierfacht sich. Zweite Frage: Welche Bauteile hat eine kardanische Lagerung? Gestell, Außenrahmen, Innenrahmen und Läufer, dazu die äußere und die innere Rahmenachse sowie die Laufachse.

## 13_10 — Nächste Folge: Präzession, Nutation und Drift

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Was passiert, wenn doch ein Moment am Kreisel angreift? Er kippt nicht einfach, sondern weicht seitlich aus: Willkommen bei der Präzession.
