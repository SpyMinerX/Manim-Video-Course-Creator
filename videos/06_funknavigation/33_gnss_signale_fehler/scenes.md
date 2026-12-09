# 33 · GNSS-Signale und Fehler

Quelle: [TSF Kapitel 6](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/06_funknavigation.tex) · Eigenständiges Lehrskript.

## 33_01 — Der Pseudozufallscode

Duration: 66
Visual: e33_prn
### Animation

Oben die empfangene Codefolge, darunter die Kopie im Empfänger, die zeitlich verschoben wird; unten wächst die Korrelationskurve mit einem deutlichen Maximum bei der richtigen Verschiebung, die Kopie rastet dort ein.

### Voice-over

Wie misst der Empfänger überhaupt eine Laufzeit? Der GPS-Träger ist mit einem Pseudozufallscode moduliert. Das ist eine Folge von Plus- und Minuszuständen, die zufällig aussieht, aber genau festgelegt und dem Empfänger bekannt ist. Der Empfänger erzeugt eine eigene Kopie dieses Codes und verschiebt sie zeitlich gegen das empfangene Signal. Bei jeder Verschiebung vergleicht er beide Folgen. Passen sie nicht zusammen, heben sich Übereinstimmungen und Abweichungen ungefähr auf, und die Korrelation ist klein. Nur bei der richtigen Verschiebung stimmen alle Stellen überein, und die Korrelation hat ein deutliches Maximum. Diese Verschiebung ist die gesuchte Laufzeit. Das Verfahren heißt Korrelationssuche. Weil jeder Satellit seinen eigenen Code hat, erlaubt der Code außerdem die Zuordnung zu einem bestimmten Satelliten.

## 33_02 — Trägerfrequenzen und Navigationsnachricht

Duration: 48
Visual: e33_message
### Animation

Laufende Trägerwelle mit aufmoduliertem Code und den Frequenzen L1 und L5; rechts erscheinen die Inhalte der Navigationsnachricht als Liste.

### Voice-over

Die Lehrunterlagen nennen für GPS zwei Trägerfrequenzen: L eins mit tausendfünfhundertfünfundsiebzig Komma vier zwei Megahertz und teilweise L fünf mit tausendeinhundertsechsundsiebzig Komma vier fünf Megahertz. Neben dem Code überträgt der Satellit die Navigationsnachricht. Sie enthält die Satellitenzeit, Synchronisationsinformation, die Ephemeriden für die genaue Bahn, Almanachdaten, Ionosphärenkorrekturen und Statusinformationen. Die Ephemeriden beschreiben die Bahn genau dieses Satelliten, der Almanach enthält gröbere Bahndaten der Konstellation. Eine Satellitenuhr stellt die hochgenaue Zeitbasis bereit. Erst zusammen ergeben Laufzeitmessung und Navigationsnachricht eine Entfernung zu einem Satelliten mit bekannter Position.

## 33_03 — Subframe, Frame, Superframe

Duration: 51
Visual: e33_frames
### Animation

Verschachtelte Balken: ein Subframe mit 300 bit, fünf Subframes zu einem Frame, 25 Frames zu einem Superframe; rechts die Zeiten aus 50 bit/s.

### Voice-over

Die Navigationsnachricht wird sehr langsam übertragen, mit fünfzig Bit pro Sekunde. Rechnen wir die Struktur nach. Ein Subframe umfasst dreihundert Bit. Dreihundert Bit durch fünfzig Bit pro Sekunde ergibt sechs Sekunden. Fünf Subframes bilden einen Frame: fünfzehnhundert Bit und fünf mal sechs, also dreißig Sekunden. Der vollständige Superframe enthält fünfundzwanzig Frames. Fünfundzwanzig mal dreißig Sekunden sind siebenhundertfünfzig Sekunden, also zwölf Komma fünf Minuten. Was folgt daraus? Ephemeriden, Almanach und Systeminformationen werden auf unterschiedlichen Zeitskalen aktualisiert. Bis ein Empfänger alle Teile der Nachricht vollständig gelesen hat, kann es also dauern.

## 33_04 — Woher die Fehler kommen

Duration: 58
Visual: e33_errors
### Animation

Satellit, Ionosphären- und Troposphärenschicht, Empfänger. Zwei Signale starten gleichzeitig: Das Vakuumsignal läuft gleichmäßig, das echte wird in den Schichten langsamer und kommt später an. Uhren an Satellit und Empfänger, gestrichelte Soll-Bahnposition; rechts die Fehlerliste.

### Voice-over

Die scheinbar gemessene Laufzeit enthält mehrere Fehlerbeiträge. Erstens die Atomuhrfehler des Satelliten. Zweitens die Empfängeruhr, die wir allerdings als vierte Unbekannte mitbestimmen. Drittens Ephemeridenfehler: die Abweichung zwischen vorhergesagter und wirklicher Satellitenbahn. Viertens die verzögerte Ausbreitung in Ionosphäre und Troposphäre. Das Signal kommt dort später an als im Vakuum, und die Strecke erscheint zu lang. Fünftens Mehrwegeempfang und Abschattung an Gelände und Gebäuden. Wichtig: Die Korrektur der Empfängeruhr allein beseitigt noch keine Ionosphären-, Troposphären- und Mehrwegefehler. Denn diese Fehler wirken nicht auf alle Satelliten gleichermaßen. Ein flach stehender Satellit hat zum Beispiel einen längeren Weg durch die Atmosphäre als einer im Zenit.

## 33_05 — Mehrwegeempfang

Duration: 61
Visual: e33_multipath
### Animation

Direkter Weg vom Satelliten zum Empfänger und ein Umweg über eine Gebäudewand; zwei Impulse laufen gleichzeitig los, der reflektierte kommt später an. Danach blockiert ein Hindernis den direkten Weg (Abschattung).

### Voice-over

Schauen wir uns den Mehrwegeempfang genauer an. Das Signal erreicht den Empfänger auf dem direkten Weg. Ein Teil wird aber an einer Gebäudewand oder am Gelände reflektiert und kommt auf einem Umweg an. Dieser Umweg ist immer länger als der direkte Weg. Überlagern sich beide Signale, misst der Empfänger eine verfälschte, meist zu lange Laufzeit. Ohne Korrektur ergibt sich eine größere scheinbare Entfernung. Da der Umweg von der Umgebung jedes einzelnen Empfängers abhängt, lässt sich dieser Fehler nicht einfach mit Daten von außen korrigieren. Abschattung ist der Extremfall: Der direkte Weg ist ganz blockiert, und der Satellit fällt aus oder liefert nur noch den reflektierten Weg.

## 33_06 — Satellitengeometrie

Duration: 64
Visual: e33_dop
### Animation

Zwei Fälle nebeneinander mit gleich breiten Entfernungsbändern: Satelliten in fast derselben Richtung ergeben eine lange, schmale Schnittfläche (großer DOP), weit verteilte Richtungen eine kleine (kleiner DOP).

### Voice-over

Die Qualität der Position hängt nicht nur von der einzelnen Laufzeitmessung ab, sondern auch von der räumlichen Anordnung der Satelliten. Stellen wir jede Entfernungsmessung mit ihrer Unsicherheit als Band dar. Wir nehmen in beiden Fällen genau dieselbe Unsicherheit. Links kommen die Signale aus nahezu derselben Richtung. Die Bänder schneiden sich unter einem spitzen Winkel, und die mögliche Fläche wird lang und schmal. Rechts kommen die Signale aus weit auseinanderliegenden Richtungen. Die Bänder kreuzen sich fast rechtwinklig, die Fläche ist klein. Derselbe Laufzeitfehler wirkt sich also je nach Blickrichtung zu den Satelliten unterschiedlich stark auf die Position aus. Dieses Maß heißt Dilution of Precision, kurz DOP. Ungünstige Geometrie vergrößert die Auswirkungen kleiner Messfehler.

## 33_07 — GDOP, PDOP, HDOP und VDOP

Duration: 64
Visual: e33_dop_types
### Animation

Rechts die DOP-Arten und Grenzwerte; links ein Himmelsdiagramm (Mitte Zenit, Rand Horizont): erst vier Satelliten eng am Zenit, dann alle tief am Horizont, schließlich einer am Zenit und drei gleichmäßig verteilt am Horizont.

### Voice-over

Es gibt mehrere DOP-Werte. GDOP umfasst die dreidimensionale Position und den Uhrenfehler. PDOP, Position Dilution of Precision, betrifft die dreidimensionale Position, HDOP deren horizontale und VDOP deren vertikale Komponente. Die Lehrbeispiele bewerten HDOP unter vier als sehr gut und über acht als schlecht. GDOP sollte in diesem Lehrmodell unter ungefähr fünf liegen. Jetzt zur Geometrie: Stehen alle Satelliten dicht zusammen nahe dem Zenit, ist der HDOP besonders ungünstig. Liegen alle Satelliten niedrig über dem Horizont, ist der VDOP oft schlechter. Eine gute PDOP-Geometrie hat zum Beispiel einen Satelliten nahe dem Zenit und drei räumlich gleichmäßig verteilte Satelliten nahe dem Horizont. Die Grenzwerte sind Einordnungen der Lehrmaterialien und kein Ersatz für aktuelle Zulassungsvorgaben.

## 33_08 — Ellipsoidhöhe und MSL-Höhe

Duration: 75
Visual: e33_geoid
### Animation

Ellipsoidlinie, wellige Geoidlinie und Gelände; Pfeile für h, H und N; rechts h = H + N, H = h − N und die Hinweise zu Geoidraster und AGL.

### Voice-over

GNSS liefert zunächst die Höhe h über dem geodätischen Referenzellipsoid, zum Beispiel WGS vierundachtzig. Für die Luftfahrt brauchen wir aber meist die Höhe über dem mittleren Meeresspiegel. Dafür steht das Geoid, eine wellige Fläche, die näherungsweise dem mittleren Meeresspiegel entspricht. Der Abstand zwischen Ellipsoid und Geoid heißt Geoidundulation N und hat ein Vorzeichen. Die Höhe über dem Geoid nennen wir H. Es gilt: h gleich H plus N, umgestellt H gleich h minus N. Achtet auf die Schreibweise: kleines h ist die Ellipsoidhöhe, großes H die Höhe über dem Geoid. Für die Anzeige interpoliert der Empfänger ein gespeichertes Geoidraster. Die Abweichung zwischen interpoliertem Modell und tatsächlichem Geoid erzeugt einen zusätzlichen Höhenfehler. Und verwechselt die Geländehöhe über dem Meeresspiegel nicht mit der Höhe eines Flugzeugs über Grund, englisch Above Ground Level, kurz AGL.

## 33_09 — Kontrollfrage: Geometrie, Fehler und Höhe

Duration: 53
Visual: e33_quiz_signals
### Animation

Drei Fragen mit Denkpause und Lösung: HDOP bei Satelliten am Zenit, Uhrkorrektur gegen Ionosphärenfehler, direkt gelieferte Höhe.

### Voice-over

Kontrollfragen. Erstens: Vier Satelliten stehen dicht beieinander nahe dem Zenit. Was erwartet ihr für den HDOP? Einen ungünstigen, großen Wert, weil die Blickrichtungen fast gleich sind und die horizontale Lage schlecht bestimmt ist. Zweitens: Warum genügt es nicht, die Empfängeruhr zu korrigieren, um den Ionosphärenfehler loszuwerden? Weil der Uhrenfehler auf alle Satelliten gleich wirkt, die Ionosphärenverzögerung aber je nach Satellit und Weg durch die Atmosphäre verschieden ist. Drittens: Welche Höhe liefert GNSS unmittelbar? Die Ellipsoidhöhe klein h. Für die Höhe über dem Geoid braucht ihr die Geoidundulation: H gleich h minus N.

## 33_10 — Nächste Folge: DGPS, SBAS und GBAS

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal sehen wir, wie eine Station mit bekannter Position die Fehler misst und Korrekturen an Flugzeuge in der Umgebung verteilt.
