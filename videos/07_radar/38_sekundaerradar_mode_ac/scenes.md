# 38 · Sekundärradar: Mode A und C

Quelle: [TSF Kapitel 7](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/07_radar.tex) · Eigenständiges Lehrskript.

## 38_01 — Antwort statt Echo

Duration: 63
Visual: e38_psr_vs_ssr

### Animation

Radar, Flugzeug, Regenwolke und Hügel: Beim Primärradar kommen Echos von allen dreien zurück. Dann erhält das Flugzeug einen Transponder, sendet eine codierte Pulsfolge, und das Störecho verschwindet aus dem Sekundärkanal. Rechts die Unterschiede.

### Voice-over

Beim Primärradar war das Flugzeug nur ein passiver Reflektor. Beim Sekundärradar ist das anders: Ein Transponder an Bord erzeugt eine aktive Antwort. Das hat mehrere Folgen. Erstens wird die Antwort neu gesendet. In der einfachen Betrachtung fällt ihre Signalstärke auf dem Rückweg deshalb nur mit R hoch minus zwei ab, nicht mit der zweifachen Ausbreitungsdämpfung der Reflexion. Zweitens erzeugen feste Ziele und Wassertropfen keine adressierte Transponderantwort. Störechos, der sogenannte Clutter, tauchen im Sekundärradarkanal deshalb nicht auf. Drittens kann der Transponder durch Codierung Informationen mitschicken, vor allem eine Kennung und die barometrische Höhe. Der Preis dafür: Ohne funktionierenden Transponder arbeitet das Sekundärradar nicht. Anders als das Primärradar ist es nicht autonom.

## 38_02 — Interrogator und Transponder

Duration: 62
Visual: e38_system

### Animation

Zwei Kästen: Boden mit Interrogator, Flugzeug mit Transponder. Abfragepfeil 1030 MHz nach rechts, Antwortpfeil 1090 MHz nach links. Darunter die Bausteine beider Seiten und die Zuordnung zum Primärradar-Track.

### Voice-over

So ist ein Sekundärradar aufgebaut. Am Boden sendet der Interrogator eine Abfrage auf eintausenddreißig Megahertz, mit einer Impulsleistung von eins Komma fünf bis zwei Kilowatt. Seine rotierende Antenne sitzt typischerweise über der Primärradarantenne und dreht sich mit ihr. Der Transponder im Flugzeug empfängt die Abfrage und antwortet auf eintausendneunzig Megahertz. Weil Abfrage und Antwort auf verschiedenen Frequenzen laufen, lassen sie sich sauber trennen. Am Boden wertet ein Decoder die Antwortimpulse aus. Er ordnet sie dem passenden Ziel des Primärradars zu, und beides erscheint gemeinsam im Radarbild. Beide Seiten bestehen aus ähnlichen Bausteinen: Antenne, Duplexer, Empfänger, Decoder, Codierer, Sender und Display. Der Duplexer erlaubt, dass dieselbe Antenne sendet und empfängt.

## 38_03 — Abfragepulse P1 bis P3

Duration: 74
Visual: e38_interrogation

### Animation

Zwei Zeitachsen für Mode A und Mode C mit P1, P2, P3; Klammern 8 µs und 21 µs. Rechts die Tabelle der zivilen und militärischen Modi.

### Voice-over

Woher weiß der Transponder, welche Information gefragt ist? Das Air Traffic Control Radar Beacon System, kurz A T C R B S, fragt mit drei Pulsen ab: P eins, P zwei und P drei. Die Betriebsart steckt im Abstand zwischen P eins und P drei. Bei Mode A sind es acht Mikrosekunden. Damit wird die zivile Identität angefordert, der sogenannte Squawk. Bei Mode C sind es einundzwanzig Mikrosekunden, und der Transponder antwortet mit der barometrischen Höhe. Militärisch gibt es weitere Modi: Mode eins mit drei Mikrosekunden für den Einsatzcode, Mode zwei mit fünf Mikrosekunden für den Flugzeugcode und Mode drei mit acht Mikrosekunden für die militärische Identität. Mode drei hat also denselben Abstand wie Mode A. P zwei liegt zwei Mikrosekunden nach P eins. Seine Aufgabe klären wir als Nächstes.

## 38_04 — Nebenkeulenunterdrückung

Duration: 70
Visual: e38_sls

### Animation

Antennendiagramm mit Hauptkeule und Nebenkeulen, dazu das gestrichelte Diagramm für P2. Flugzeug A in der Hauptkeule empfängt P1 stärker als P2 und antwortet; Flugzeug B in einer Nebenkeule empfängt P2 mindestens gleich stark und schweigt.

### Voice-over

Eine reale Richtantenne strahlt nicht nur in ihre Hauptkeule, sondern schwächer auch in Nebenkeulen. Ein nahes Flugzeug könnte eine Abfrage über eine Nebenkeule empfangen und antworten. Am Boden sähe es dann so aus, als stünde es in Richtung der Hauptkeule, also an der falschen Stelle. Dagegen hilft der Puls P zwei, die Side-Lobe Suppression, kurz S L S. Er soll dem Transponder anzeigen, dass die Abfrage über eine Nebenkeule empfangen wurde, sodass die Antwort unterdrückt wird. Dazu wird P zwei so abgestrahlt, dass er in der Hauptkeule deutlich schwächer ankommt als P eins, in den Nebenkeulen aber mindestens gleich stark. Der Transponder vergleicht die beiden Pulse. Ist P eins klar stärker, antwortet er. Ist P zwei gleich stark oder stärker, schweigt er.

## 38_05 — Aufbau der Transponderantwort

Duration: 73
Visual: e38_reply

### Animation

Zeitachse über die ganze Breite: P3, 3 µs später F1, die Datenpositionen C1 A1 C2 A2 C4 A4 X B1 D1 B2 D2 B4 D4 im Raster 1,45 µs, F2 nach 20,3 µs und der SPI-Puls 4,35 µs danach. Gesetzte Pulse durchgezogen, fehlende gestrichelt.

### Voice-over

Die Antwort beginnt drei Mikrosekunden nach dem Empfang von P drei. Sie wird von zwei Rahmenpulsen eingefasst, den Framing-Pulsen F eins und F zwei, im Abstand von zwanzig Komma drei Mikrosekunden. Dazwischen liegen im Raster von eins Komma vier fünf Mikrosekunden die Informationspositionen. Jeder Puls dauert null Komma vier fünf Mikrosekunden, gefolgt von einer Mikrosekunde Pause. Die Positionen tragen die Namen der Codebits: C eins, A eins, C zwei, A zwei und so weiter bis D vier, mit der Position X in der Mitte. Ein Bit ist eins, wenn an seiner Position ein Puls erscheint, und null, wenn er ausbleibt. Nach F zwei kann ein zusätzlicher Puls folgen, vier Komma drei fünf Mikrosekunden später: der SPI-Puls, Special Pulse Identity. Er hebt das ausgewählte Flugzeug auf dem Radarbild hervor.

## 38_06 — Mode A: der Squawk

Duration: 79
Visual: e38_squawk

### Animation

Vier Ziffernfelder A B C D mit dem frei gewählten Beispielcode 5207; darunter je drei Bitzellen mit den Wertigkeiten 4, 2, 1. Gesetzte Bits leuchten, dann erscheinen die zugehörigen Pulse. Unten der Wertebereich 0000 bis 7777.

### Voice-over

Bei Mode A überträgt der Transponder einen vierstelligen Oktalcode, den Squawk. Die vier Ziffern heißen A, B, C und D und werden in dieser Reihenfolge übertragen. Oktal heißt: Jede Ziffer reicht von null bis sieben und lässt sich mit drei Bits darstellen. Die Bits haben die Wertigkeiten zwei hoch null, zwei hoch eins und zwei hoch zwei, also eins, zwei und vier. Daher tragen die Pulse die Indizes eins, zwei und vier. Nehmen wir als Beispiel den frei gewählten Code fünf zwei null sieben. Die Fünf ist vier plus eins, also sind die Pulse A vier und A eins gesetzt. Die Zwei ist nur B zwei. Die Null bedeutet: kein C-Puls. Die Sieben setzt alle drei D-Pulse. Insgesamt reichen die Squawks von null null null null bis sieben sieben sieben sieben. Das sind acht hoch vier, also viertausendsechsundneunzig Codes.

## 38_07 — Mode C: die Höhe

Duration: 66
Visual: e38_modec

### Animation

Bereich −1000 ft bis 126 700 ft in 100-ft-Schritten; dann baut sich die fünfzeilige Codiertabelle aus der Mitschrift auf. Beim Übergang zur nächsten Zeile leuchtet das jeweils geänderte Bit gelb auf.

### Voice-over

Bei Mode C überträgt der Transponder die barometrische Höhe. Der Bereich reicht von minus tausend bis hundertsechsundzwanzigtausendsiebenhundert Fuß, in Schritten von hundert Fuß. Anders als der Squawk wird die Höhe nicht einfach als Zahl in Oktalziffern geschrieben, sondern nach einer festgelegten Codiertabelle auf die Pulspositionen verteilt. Die Vorlesung zeigt einen Auszug mit fünf Zeilen in der Bitreihenfolge D zwei, D vier, A eins bis A vier, B eins bis B vier und C eins bis C vier. Achtet auf die letzten drei Spalten. Beim Übergang von einer Höhenstufe zur nächsten ändert sich in diesem Auszug jeweils nur ein einziges Bit. Die übertragene Höhe ist eine barometrische Höhe, wie ihr sie aus dem Kapitel Barometrie kennt.

## 38_08 — Elektronik und Schwächen des ATCRBS

Duration: 64
Visual: e38_drawbacks

### Animation

Zuerst eine kompakte Blockkette der Sende- und Empfangselektronik. Danach zwei Flugzeuge im selben Strahl mit überlappenden Antworten (Garbling) und eine fremde Station, deren Antwort unerwartet eintrifft (Fruit). Rechts die vier Nachteile.

### Voice-over

Die Sende- und Auswerteelektronik besteht aus bekannten Bausteinen: Pulsgenerator und Pulsmodulation, ein Oszillator auf eintausendneunzig Megahertz, Vor- und Endverstärker, ein Sende-Empfangs-Schalter und die Antenne. Auf der Empfangsseite folgen Mischer, eine Zwischenfrequenz von sechzig Megahertz, ein logarithmischer Verstärker, der Pulsdecoder und die Anzeige. So bewährt das System ist, die Vorlesung nennt vier grundlegende Nachteile. Erstens werden nur Ziele mit geeignetem, funktionierendem Transponder identifiziert. Zweitens können sich die Antworten mehrerer gleichzeitig abgefragter Flugzeuge überlagern. Das heißt Garbling. Drittens empfängt eine Station auch unerwartete Antworten, die durch Abfragen anderer Radarstationen ausgelöst wurden. Diese heißen Fruits. Viertens gibt es nur begrenzt viele Codes. Sie müssen von der Flugsicherung dynamisch vergeben und im Cockpit manuell eingestellt werden.

## 38_09 — Kontrollfragen

Duration: 48
Visual: e38_quiz

### Animation

Drei Fragen zu Frequenzen, P1-P3-Abstand 21 µs und den B-Pulsen von 5207; Denkpause, dann die Lösungen.

### Voice-over

Kontrollfragen zum Sekundärradar. Erstens: Auf welchen Frequenzen arbeiten Abfrage und Antwort? Zweitens: Eine Abfrage hat einen Abstand von einundzwanzig Mikrosekunden zwischen P eins und P drei. Was will die Bodenstation wissen? Drittens: Welche Pulse der Gruppe B sind beim Code fünf zwei null sieben gesetzt? Haltet an und überlegt. Die Lösungen: Die Abfrage läuft auf eintausenddreißig, die Antwort auf eintausendneunzig Megahertz. Einundzwanzig Mikrosekunden bedeuten Mode C, also die barometrische Höhe. Und die Ziffer B ist zwei, also ist nur der Puls B zwei gesetzt.

## 38_10 — Nächste Folge: Mode S

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Als Nächstes lernt der Transponder, gezielt angesprochen zu werden: Mode S gibt jedem Flugzeug eine weltweit eindeutige Adresse und räumt den Funkverkehr auf.
