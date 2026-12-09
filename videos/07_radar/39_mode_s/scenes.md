# 39 · Mode S

Quelle: [TSF Kapitel 7](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/07_radar.tex) · Eigenständiges Lehrskript.

## 39_01 — Warum Mode S?

Duration: 49
Visual: e39_motivation

### Animation

Links: Eine ATCRBS-Abfrage erreicht drei Flugzeuge, alle antworten. Dann wird dasselbe Bild selektiv: Nur das adressierte Flugzeug mit seiner 24-Bit-Adresse antwortet. Rechts die Eigenschaften von Mode S.

### Voice-over

Mode S, das S steht für selektiv, reduziert die Beschränkungen des ATCRBS. Dort gibt es nur viertausendsechsundneunzig Squawkcodes, und jede Abfrage richtet sich an alle Transponder im Strahl. Mode S bringt mehrere Eigenschaften mit. Es bleibt kompatibel zum ATCRBS. Es verwendet unverändert die Frequenzen eintausenddreißig Megahertz für die Abfrage und eintausendneunzig Megahertz für die Antwort. Es erlaubt selektive Abfragen, also das gezielte Ansprechen eines einzelnen Flugzeugs. Dazu erhält jedes Flugzeug eine weltweit eindeutig zugewiesene Vierundzwanzig-Bit-Kennung. Und auch die Abfragestation am Boden hat eine eigene Kennung.

## 39_02 — Die 24-Bit-Adresse

Duration: 62
Visual: e39_address

### Animation

Ein Band aus 24 Bitzellen, gruppiert in acht Oktalstellen A bis H. Darunter drei Bänder für USA, Deutschland und Österreich, bei denen der feste Länderanteil (24−20, 24−18, 24−15 Bit) farbig markiert ist.

### Voice-over

Die Vierundzwanzig-Bit-Adresse lässt sich als acht Oktalstellen schreiben, A bis H, denn acht mal drei Bits ergeben vierundzwanzig. Insgesamt gibt es zwei hoch vierundzwanzig, also rund sechzehn Komma acht Millionen Adressen. Vergleicht das mit den viertausendsechsundneunzig Squawks. Die Adresse gliedert sich in einen nationalen beziehungsweise regionalen Adressbereich und die individuell zugewiesene Luftfahrzeugkennung. Die Adressbereichsgrafik der historischen Vorlesung nennt drei Beispiele. Die USA haben eine Million achtundvierzigtausendfünfhundertsechsundsiebzig Adressen, das sind zwei hoch zwanzig. Deutschland hat zweihundertzweiundsechzigtausendeinhundertvierundvierzig, also zwei hoch achtzehn, und Österreich zweiunddreißigtausendsiebenhundertachtundsechzig, also zwei hoch fünfzehn. Je größer der Block, desto weniger Bits bleiben für den festen Länderanteil: bei den USA vier, bei Deutschland sechs und bei Österreich neun.

## 39_03 — Abfragevarianten mit P4, P5 und P6

Duration: 66
Visual: e39_interrogations

### Animation

Drei Zeitachsen: A/C/S All-Call mit langem P4 (1,6 µs), A/C-only All-Call mit kurzem P4 (0,8 µs) und selektive Abfrage mit gleich starkem P2 und langem Datenblock P6 (Adresse, 56 oder 112 Bit).

### Voice-over

Mode S kennt mehrere Abfragevarianten: ATCRBS-kompatible Abfragen, das A C S All-Call, das A C only All-Call und die selektive Mode-S-Abfrage. Beim All-Call wird nach P drei zusätzlich ein Puls P vier gesendet. Seine Länge entscheidet. Ein langer P vier von eins Komma sechs Mikrosekunden wird von herkömmlichen Transpondern ignoriert, Mode-S-Transponder erkennen daran das A C S All-Call. Ein kurzer P vier von null Komma acht Mikrosekunden unterdrückt bei der A C only Variante die Mode-S-Antwort. Die selektive Abfrage sieht ganz anders aus. Sie enthält die Vierundzwanzig-Bit-Adresse des Empfängers und einen langen Datenblock P sechs mit sechsundfünfzig oder hundertzwölf Datenbits. Ein gleich starker P zwei unterdrückt dabei Antworten herkömmlicher Transponder. Zur Nebenkeulenkontrolle dient hier P fünf.

## 39_04 — Wer antwortet worauf?

Duration: 53
Visual: e39_matrix

### Animation

Zwei Transponderkästen (A/C-Gerät, Mode-S-Gerät) mit den Abfragearten, auf die sie antworten (grün) bzw. nicht antworten (pink), genau wie in der Mitschrift aufgezählt.

### Voice-over

Welche Transponder antworten, hängt vom Abfragemodus ab. Ein herkömmliches A C Gerät antwortet auf Mode A und C und auf das A C only All-Call. Auf selektive Mode-S-Abfragen antwortet es nicht. Es kann die Adresse nicht auswerten, und der gleich starke P zwei bringt es zum Schweigen. Ein Mode-S-Gerät antwortet auf Mode A und C, auf das A C S All-Call und auf die selektiven Abfragen, die man auch Roll-Call nennt, natürlich nur, wenn die Adresse seine eigene ist. Beim A C only All-Call unterdrückt der kurze P vier dagegen seine Mode-S-Antwort.

## 39_05 — Die selektive Abfrage im Zeitdiagramm

Duration: 57
Visual: e39_selective

### Animation

Zeitachse 0 bis 35 µs: P1, P2 bei 2 µs, Beginn von P6 bei 3,5 µs mit Phasenumkehr, P5 bei 4,55 µs, Marke 5,25 µs und die Endzeiten 19,75 bzw. 33,25 µs.

### Voice-over

Schauen wir uns den beispielhaften selektiven Abfragezyklus genauer an. Er beginnt mit P eins. Zwei Mikrosekunden später folgt P zwei, gleich stark wie P eins. Bei drei Komma fünf Mikrosekunden beginnt der lange Block P sechs. Kurz nach seinem Beginn enthält er eine Phasenumkehr. Sie gibt dem Empfänger einen genauen Zeitbezug. Bei vier Komma fünf fünf Mikrosekunden liegt P fünf, der hier die Nebenkeulenkontrolle übernimmt. Die Marke fünf Komma zwei fünf Mikrosekunden kennzeichnet den Beginn des Datenteils. P sechs endet je nach Länge bei neunzehn Komma sieben fünf oder bei dreiunddreißig Komma zwei fünf Mikrosekunden, für sechsundfünfzig oder hundertzwölf Bits.

## 39_06 — Die Antwort und Manchester-Codierung

Duration: 67
Visual: e39_reply

### Animation

Oben die Antwort als Balken: Präambel 8 µs und Datenfeld mit 56 oder 112 Bits, Gesamtdauer 64 oder 120 µs. Unten eine Bitfolge in Manchester-Codierung: In jeder Bitzeit steht der Puls in genau einer Hälfte, Bitmitten gestrichelt.

### Voice-over

Die Antwort des Mode-S-Transponders beginnt mit einer Präambel von acht Mikrosekunden. Danach folgt das Datenfeld mit sechsundfünfzig oder hundertzwölf Bits. Die gesamte Antwort dauert damit vierundsechzig oder hundertzwanzig Mikrosekunden. Ihr könnt daraus ablesen: Jedes Bit belegt eine Mikrosekunde. Die Nutzdaten werden mit Manchester-Codierung übertragen. Dabei wird jede Bitzeit in zwei Hälften geteilt, und in genau einer Hälfte steht ein Puls. Ein Puls in der ersten Hälfte bedeutet zum Beispiel eins, ein Puls in der zweiten Hälfte null. Dadurch gibt es in jedem Bit einen Wechsel in der Mitte, und der Empfänger kann seinen Takt ständig nachführen. Eine absichtliche Verletzung dieses üblichen Codierverlaufs dient der Synchronisation. Sie kommt in normalen Daten nicht vor und ist deshalb eindeutig erkennbar.

## 39_07 — All-Call und Roll-Call

Duration: 45
Visual: e39_rollcall

### Animation

Station links, vier Flugzeuge rechts. Phase 1: Eine breite All-Call-Wellenfront erreicht alle, alle melden sich mit Adresse. Phase 2: Nacheinander gezielte Roll-Call-Abfragen an einzelne Flugzeuge mit je einer Antwort.

### Voice-over

Wie arbeitet eine Mode-S-Station im Alltag? Der Ablauf ist zweistufig. Zuerst werden alle Ziele über All-Call-Abfragen in das Lagebild aufgenommen. Dabei melden sich die Mode-S-Transponder mit ihrer Adresse. Danach werden die Mode-S-Transponder per Roll-Call gezielt angesprochen und aktualisiert, eines nach dem anderen. Weil jeweils nur das adressierte Flugzeug antwortet, überlagern sich weniger Antworten. Garbling und Fruits nehmen ab. Gerade bei dichtem Verkehr, wenn mehrere Flugzeuge gleichzeitig im Strahl sind, ist das ein großer Vorteil gegenüber dem klassischen ATCRBS.

## 39_08 — Squitter, ELS und EHS

Duration: 59
Visual: e39_squitter

### Animation

Flugzeug sendet ohne Abfrage regelmäßig Kreiswellen aus (Squitter) mit Datenetiketten. Rechts zwei Spalten: ELS mit 56-Bit-Feld und EHS mit 112-Bit-Feld und ihren Inhalten.

### Voice-over

Mode-S-Transponder können auch ganz ohne Abfrage senden. Ein Squitter ist ein automatischer Broadcast zusätzlicher Daten, zum Beispiel GPS-Position, Geschwindigkeit, Kurs oder Identität. Für die Überwachung unterscheidet man zwei Ausbaustufen. Die Elementary Surveillance, kurz E L S, nutzt das Sechsundfünfzig-Bit-Datenfeld. Sie überträgt die ICAO-Adresse, die Luftfahrzeugidentifizierung, den ATCRBS-Code, die Druckhöhe in Fünfundzwanzig-Fuß-Schritten und die Ausweichempfehlung des TCAS. Die Enhanced Surveillance, kurz E H S, nutzt das Hundertzwölf-Bit-Datenfeld und liefert zusätzlich zum Beispiel die angezeigte Fluggeschwindigkeit, den magnetischen Steuerkurs und den Rollwinkel. Hinzu kommt der Extended Squitter als Surveillance-Broadcast. Beachtet: Die Höhe wird hier in Fünfundzwanzig-Fuß-Schritten gemeldet, also feiner als die Hundert-Fuß-Schritte von Mode C.

## 39_09 — Telegrammformate

Duration: 74
Visual: e39_formats

### Animation

Bodenstation und Flugzeug; Uplink-Pfeil mit UF 0, 4, 5, 11, Downlink-Pfeil mit DF 0, 4, 5, 11, 17. Unten ein Telegramm mit den Feldern aus der Mitschrift.

### Voice-over

Die Datenprotokolle von Mode S sind in Telegrammformate gegliedert. Im Uplink, also vom Boden zum Flugzeug, heißen sie Uplink Formats, kurz U F. Beispiele sind U F null für ACAS kurz, U F vier für die Höhenabfrage, U F fünf für die Identitätsabfrage und U F elf für das Mode-S-Only-All-Call. Im Downlink, vom Flugzeug zum Boden, heißen sie Downlink Formats, kurz D F. Dazu gehören D F null für ACAS kurz, D F vier für die Höhenmeldung, D F fünf für die Identitätsmeldung, D F elf als Mode-S-Antwort und D F siebzehn, der Extended Squitter. Die Skizzen der Vorlesung zeigen typische Felder: Link-Control, A P, I I, das Adressfeld, Nachricht beziehungsweise Datenteil und P I. Das Prinzip: Die Formatnummer sagt dem Empfänger, wie der übrige Inhalt zu lesen ist.

## 39_10 — Kontrollfragen

Duration: 47
Visual: e39_quiz

### Animation

Drei Fragen zu Adressanzahl, Antwortdauer bei 112 Bit und A/C-Transponder bei Roll-Call; Denkpause, dann die Lösungen.

### Voice-over

Kontrollfragen zu Mode S. Erstens: Wie viele verschiedene Adressen ermöglicht die Vierundzwanzig-Bit-Kennung, und wie viele Codes hat Mode A? Zweitens: Wie lange dauert eine Mode-S-Antwort mit hundertzwölf Datenbits? Drittens: Ein herkömmlicher A C Transponder empfängt eine selektive Mode-S-Abfrage. Antwortet er? Haltet an und überlegt. Die Lösungen: Zwei hoch vierundzwanzig sind sechzehn Millionen siebenhundertsiebenundsiebzigtausendzweihundertsechzehn Adressen, gegenüber viertausendsechsundneunzig Squawks. Die Antwort dauert hundertzwanzig Mikrosekunden: acht Mikrosekunden Präambel plus hundertzwölf Bits zu je einer Mikrosekunde. Und nein, der A C Transponder antwortet nicht auf selektive Abfragen.

## 39_11 — Nächste Folge: SLAR und SAR

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

In der letzten Folge des Kurses blickt das Radar zur Seite: Wir erzeugen aus der Luft Bilder vom Boden und lernen ihre Tücken kennen.
