# 10 · IAS, CAS, EAS, TAS und Mach

Quelle: [TSF Kapitel 2](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/02_barometrische_instrumente.tex) · Eigenständiges Lehrskript.

## 10_01 — Vier Geschwindigkeiten

Duration: 57
Visual: baro_speed_chain

### Animation

Kette IAS → CAS → EAS → TAS als Kästen mit Pfeilen von Kante zu Kante; unter jedem Pfeil die entfernte Fehlerquelle; ein Markierungspunkt läuft die Kette entlang.

### Voice-over

Eine aus Gesamt- und statischem Druck abgeleitete Geschwindigkeit braucht mehrere Korrekturen. Daraus entstehen vier Begriffe, die nacheinander bestimmt werden. I A S, Indicated Airspeed, ist die direkt angezeigte Geschwindigkeit. C A S, Calibrated Airspeed, ist die I A S nach Berücksichtigung von Instrumenten- und Lagefehlern gemäß Kalibrierdaten. E A S, Equivalent Airspeed, ist eine auf eine Vergleichsdichte bezogene Geschwindigkeit nach Berücksichtigung der Kompressibilität. T A S, True Airspeed, ist schließlich die tatsächliche Fluggeschwindigkeit relativ zur umgebenden Luft; sie berücksichtigt den Einfluss der Luftdichte. Jeder Pfeil in dieser Kette entfernt also eine Fehlerquelle: Instrumenten- und Einbaufehler, Kompressibilität und Dichteänderung.

## 10_02 — Welche Korrektur steckt wo?

Duration: 69
Visual: baro_speed_table

### Animation

Tabelle nach der Mitschrift: Zeilen Skalen-Kalibrierung, System-/Positionsfehler, Kompressibilität, Dichteänderung; Spalten IAS bis TAS und Korrekturweg. Die Kreuze erscheinen treppenförmig, darunter die Messgrößen.

### Voice-over

Die Mitschrift ordnet die Korrekturen in einer Tabelle. Die Skalen-Kalibrierung des Instruments steckt nach diesem Lehrmodell in allen vier Geschwindigkeiten, auch schon in der I A S. System- und Positionsfehler werden ab der C A S berücksichtigt, und zwar mit Tabellen oder Diagrammen. Die Kompressibilität in Flughöhe kommt ab der E A S hinzu, die Dichteänderung erst bei der T A S. Beide werden gemessen oder gerechnet. So entsteht eine Treppe. Die letzte Zeile ist besonders aufschlussreich: Für I A S und C A S genügt die Druckdifferenz Delta p. Für die E A S brauchen wir zusätzlich den statischen Druck. Für die T A S kommt die Temperatur dazu, denn erst mit Druck und Temperatur kennen wir die Dichte.

## 10_03 — Von IAS zu CAS

Duration: 61
Visual: baro_ias_cas

### Animation

Schematisches Korrekturdiagramm CAS über IAS ohne Zahlenwerte: Winkelhalbierende, zwei Korrekturkurven für unterschiedliche Klappenstellungen und ein Fehlerband.

### Voice-over

Wie groß sind die Fehler auf dem Weg von I A S zu C A S? Der verbleibende Eich- und Temperaturgangrestfehler eines Fahrtmessers wird in den technischen Lehrwerten mit bis zu plus minus fünf Knoten angegeben. Er wird nicht einzeln nachkorrigiert. Der Fehler der statischen Druckentnahme kann je nach Flugzeuglage, Klappenstellung und Geschwindigkeit etwa plus minus fünf Knoten oder drei Prozent betragen. Weil dieser Fehler vom einzelnen Flugzeugmuster abhängt, erfolgt die Umrechnung von I A S in C A S mit flugzeugspezifischen Tabellen oder Diagrammen. Das Diagramm hier ist rein schematisch: Es zeigt nur, dass die Korrektur von der Geschwindigkeit und von der Konfiguration abhängen kann.

## 10_04 — Kompressibilität

Duration: 85
Visual: baro_compressibility

### Animation

Kurve C = 1 + M²/4 über der Machzahl; Marke bei 100 m/s, also M ≈ 0,29 und C ≈ 1,02. Rechts die korrigierte Geschwindigkeit und der EAS-Bezug zur Normdichte.

### Voice-over

Mit zunehmender Geschwindigkeit wird die inkompressible Bernoulli-Näherung ungenau. Die Luft wird beim Aufstauen merklich zusammengedrückt, und das Verhältnis aus Staudruck und Geschwindigkeit stimmt nicht mehr. Das vereinfachte Kursmodell verwendet deshalb einen Kompressibilitätsfaktor: C gleich eins plus M Quadrat durch vier, mit der Machzahl M. Die korrigierte Geschwindigkeit ist dann die Wurzel aus zwei p dyn durch Rho mal C. Bei hundert Metern pro Sekunde am Meeresspiegel ist M etwa null Komma zwei neun und C etwa eins Komma null zwei. Die Korrektur wächst mit dem Quadrat der Machzahl; deshalb hebt die Mitschrift sie ab etwa hundert Metern pro Sekunde hervor. Die originale Darstellung nennt diesen Wert E A S. Für eine konsistente Equivalent Airspeed muss aber zusätzlich die Referenzdichte Rho null eingehen. Im Grundmodell gilt: E A S gleich T A S mal Wurzel aus Rho durch Rho null. Lest das erste Modell also als vereinfachte Notation.

## 10_05 — Die Dichtekorrektur

Duration: 87
Visual: baro_tas_density

### Animation

Rechts die Gleichung TAS ≈ EAS·√(ρ0/ρ) und die Begründung über gleichen Staudruck. Links wird der Faktor √(ρ0/ρ) über der Höhe aus ISA-Werten gezeichnet; Marken bei 2 km (1,10) und 10 km (1,72).

### Voice-over

Der letzte Schritt ist die Dichtekorrektur. Im inkompressiblen Näherungsmodell gilt: T A S ungefähr E A S mal Wurzel aus Rho null durch Rho. Rho null ist die Normdichte, Rho die örtliche Luftdichte. Warum? Die E A S ist die Geschwindigkeit, die bei Normdichte denselben Staudruck erzeugen würde. Ein halb Rho null mal E A S Quadrat ist also gleich ein halb Rho mal T A S Quadrat. In dünner Luft braucht das Flugzeug deshalb eine höhere wahre Geschwindigkeit, um denselben Staudruck zu erzeugen. Rechnen wir mit der ISA-Tabelle: In zweitausend Metern ist der Faktor etwa eins Komma eins null, die T A S liegt also rund zehn Prozent über der E A S. In zehntausend Metern beträgt die Dichte nur noch null Komma vier eins zwei sieben, und der Faktor wächst auf etwa eins Komma sieben zwei. Bei gleicher Dichte, also am Meeresspiegel der Normalatmosphäre, wird der Faktor genau eins.

## 10_06 — Der kompensierte Fahrtmesser

Duration: 48
Visual: baro_compensated_asi

### Animation

Blockschaltbild: Pitot, Static Port und Temperatursensor führen in die Aneroiddose mit Druck- und Temperaturkompensation, von dort zur kompensierten Geschwindigkeitsanzeige. Signale laufen als Punkte durch die Pfeile.

### Voice-over

Ein kompensierter Fahrtmesser nimmt einen Teil dieser Rechnung ab. Er ergänzt die Pitot- und Statikdruckmessung um eine Temperaturerfassung. Drei Größen gehen in die Mechanik ein: der Gesamtdruck vom Pitotrohr, der statische Druck vom Static Port und die Temperatur. Eine Druckkompensation berücksichtigt die Änderung des statischen Luftdrucks. Eine Temperaturkompensation bezieht die Temperaturabhängigkeit der Luftdichte ein. Aus Druck und Temperatur ist über die Gasgleichung die Dichte bestimmt. Die Mechanik kann so die Berichtigung auf eine Anzeige der True Airspeed übertragen. Die konkrete Ausführung ist geräteabhängig.

## 10_07 — Die Machzahl

Duration: 86
Visual: baro_mach

### Animation

Links die Schallgeschwindigkeit über der Höhe in der ISA, von 340 m/s auf 295 m/s in 11 km. Rechts M = v/a, die Schallgeschwindigkeit und die Herleitung der Machmeter-Näherung, bei der sich die Dichte herauskürzt.

### Voice-over

Bei schnellen Flugzeugen wird die Machzahl wichtig. Sie beschreibt das Verhältnis der Fluggeschwindigkeit zur lokalen Schallgeschwindigkeit: M gleich v durch a. Die Schallgeschwindigkeit ist a gleich Wurzel aus Kappa mal p s durch Rho, mit Kappa ungefähr eins Komma vier. Wegen der Gasgleichung ist p s durch Rho gleich R T; die Schallgeschwindigkeit hängt also nur von der Temperatur ab. In der Normalatmosphäre sind das am Meeresspiegel etwa dreihundertvierzig Meter pro Sekunde, in elf Kilometern nur noch rund zweihundertfünfundneunzig. Setzen wir jetzt die inkompressible Staudruckformel ein: v Quadrat ist zwei Delta p durch Rho. Teilen wir durch a Quadrat, kürzt sich die Dichte heraus. Es bleibt: M ungefähr Wurzel aus zwei Delta p durch Kappa p s. Ein Machmeter braucht also nur die beiden Drücke, keine Dichte. Die Mitschrift betont aber: Diese Formel ist nur eine Näherung für kleine Machzahlen. Entscheidend ist die Definition M gleich v durch a.

## 10_08 — Kontrollfrage: Warum weicht TAS von IAS ab?

Duration: 68
Visual: baro_speed_quiz

### Animation

Zwei Fragen aus der Mitschrift einblenden, Denkpause, dann die Begründung über die Dichte, der Faktor in 10 km und die nötigen Messgrößen.

### Voice-over

Kontrollfrage aus der Mitschrift: Warum weicht die T A S mit zunehmender Höhe typischerweise von der I A S ab? Und welche Messgrößen braucht man für die T A S? Haltet an und überlegt. Die Lösung: Der Fahrtmesser misst den Staudruck, und der hängt von Dichte und Geschwindigkeit ab. Mit zunehmender Höhe sinkt die Luftdichte. Für denselben Staudruck, also dieselbe Anzeige, muss das Flugzeug in dünner Luft schneller fliegen. Die T A S liegt deshalb in der Höhe über der angezeigten Geschwindigkeit; in zehntausend Metern ist sie nach unserem Modell etwa eins Komma sieben zwei mal so groß wie die E A S. Für die T A S braucht man die Druckdifferenz, den statischen Druck und die Temperatur.

## 10_09 — Nächste Folge: Der Höhenmesser

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal drehen wir am Stellknopf des Höhenmessers und sehen, warum derselbe Ort je nach Einstellung drei verschiedene Höhen anzeigen kann.
