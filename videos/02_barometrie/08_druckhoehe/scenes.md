# 08 · Druckhöhe und Dichtehöhe

Quelle: [TSF Kapitel 2](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/02_barometrische_instrumente.tex) · Eigenständiges Lehrskript.

## 08_01 — Gemessen wird Druck, nicht Höhe

Duration: 48
Visual: baro_real_vs_isa

### Animation

ISA-Kurve und eine schematische Tageskurve im Druck-Höhen-Diagramm; ein gemessener Druck führt auf beiden Kurven zu verschiedenen Höhen.

### Voice-over

In der letzten Folge haben wir die Normalatmosphäre aufgebaut. Barometrische Instrumente werden gegen diese vereinbarte Standardatmosphäre kalibriert. Die reale Atmosphäre eines bestimmten Tages kann aber davon abweichen: Sie kann wärmer oder kälter sein, und der Bodendruck kann höher oder niedriger liegen. Zeichnen wir neben die ISA-Kurve eine solche Tageskurve. Derselbe gemessene Druck gehört dann in der realen Atmosphäre zu einer anderen Höhe als in der Normalatmosphäre. Daraus entstehen zwei nützliche Hilfsgrößen, die beide die Normalatmosphäre als Maßstab verwenden: die Druckhöhe und die Dichtehöhe.

## 08_02 — Die Druckhöhe

Duration: 58
Visual: baro_pa_lookup

### Animation

Gemessener Druck 700,99 hPa auf der Druckachse; ein Punkt läuft senkrecht bis zur ISA-Kurve und waagerecht zur Höhenachse: Druckhöhe 3 km.

### Voice-over

Die Druckhöhe, englisch Pressure Altitude, kurz P A, ist diejenige Höhe der ICAO-Normalatmosphäre, deren Druckwert dem aktuell gemessenen statischen Luftdruck entspricht. Wir gehen also mit dem gemessenen Druck in die ISA-Kurve hinein und lesen die zugehörige Höhe ab. Messen wir zum Beispiel siebenhundert Komma neun neun Hektopascal, liefert die ISA-Tabelle der Mitschrift dreitausend Meter. Die Druckhöhe ist damit keine geometrische Höhe über Grund und auch nicht zwingend die Höhe über dem Meeresspiegel. Sie ist eine Übersetzung des Drucks in die Sprache der Normalatmosphäre. Genau diese Größe zeigt ein Höhenmesser an, wenn als Bezugsdruck eintausenddreizehn Komma zwei fünf Hektopascal eingestellt ist.

## 08_03 — Die Formel für die Druckhöhe

Duration: 84
Visual: baro_pa_formula

### Animation

ISA-Druckformel schrittweise nach h auflösen: Exponent 1/5,255 ≈ 0,1903, Faktor 288/0,0065 ≈ 44308 m; Ergebnis eingerahmt, Einheitenhinweis darunter.

### Voice-over

Für die Druckhöhe lösen wir die ISA-Druckformel nach der Höhe auf. Mit h in Metern lautet die Klammer: eins minus null Komma null null sechs fünf mal h durch zweihundertachtundachtzig. Wir teilen durch eintausenddreizehn Komma zwei fünf und potenzieren beide Seiten mit eins durch fünf Komma zwei fünf fünf. Das sind ungefähr null Komma eins neun null drei. Lösen wir dann nach h auf, erscheint der Faktor zweihundertachtundachtzig durch null Komma null null sechs fünf, rund vierundvierzigtausenddreihundertacht Meter. So entsteht die Formel der Mitschrift: H P A ungefähr vierundvierzigtausenddreihundertacht Meter mal Klammer eins minus p durch eintausenddreizehn Komma zwei fünf, hoch null Komma eins neun null drei. In manchen Unterlagen steht der Faktor vierundvierzig Komma drei null acht, dann ist das Ergebnis in Kilometern. Achtet also auf die Einheit. Mit einem Meter gleich drei Komma zwei acht null acht drei Fuß rechnet ihr in Fuß um.

## 08_04 — Beispiel: Platzdruck 933 hPa

Duration: 62
Visual: baro_pa_example

### Animation

Vergrößerter Ausschnitt der ISA-Kurve; Punkt bei 933 hPa und 690 m. Rechts die Rechnung Schritt für Schritt bis 2265 ft.

### Voice-over

Ein Rechenbeispiel aus der Mitschrift. An einem Flugplatz wird ein Druck von neunhundertdreiunddreißig Hektopascal gemessen. Die Aufgabe nimmt Standardbedingungen an. Wir setzen in die Formel ein: neunhundertdreiunddreißig durch eintausenddreizehn Komma zwei fünf ist etwa null Komma neun zwei. Hoch null Komma eins neun null drei ergibt ungefähr null Komma neun acht vier vier. Eins minus diesen Wert, mal vierundvierzig Komma drei null acht Kilometer, ergibt null Komma sechs neun null drei Kilometer, also sechshundertneunzig Komma drei Meter. In Fuß sind das ungefähr zweitausendzweihundertfünfundsechzig Fuß. Unter diesen Modellannahmen entspricht der Platzdruck also einer Flugplatzhöhe von rund zweitausendzweihundertfünfundsechzig Fuß über der Standardbezugsfläche. Diese Zahl begegnet uns beim Höhenmesser wieder.

## 08_05 — Die Dichtehöhe

Duration: 61
Visual: baro_da_lookup

### Animation

ISA-Dichtekurve über der Höhe; die tatsächliche Dichte wird auf der Dichteachse eingetragen und über die Kurve auf die Höhenachse übertragen. Rechts Definition und Anwendungen.

### Voice-over

Die zweite Hilfsgröße ist die Dichtehöhe, englisch Density Altitude, kurz D A. Sie ist diejenige Höhe der Standardatmosphäre, bei der deren Luftdichte gleich der tatsächlich herrschenden Luftdichte wäre. Mathematisch müssen wir also die Gleichung Rho ISA von H D A gleich Rho real nach H D A auflösen. Die Idee ist dieselbe wie bei der Druckhöhe, nur gehen wir jetzt mit der Dichte statt mit dem Druck in die Normalatmosphäre. Warum interessiert uns die Dichte? Auftrieb, Widerstand, Triebwerksleistung und Steigfähigkeit hängen von der Luftdichte ab. Eine hohe Dichtehöhe bedeutet: Bei diesen Größen verhält sich das Flugzeug so, als wäre es in größerer Höhe der Normalatmosphäre unterwegs.

## 08_06 — Temperatur verschiebt die Dichtehöhe

Duration: 64
Visual: baro_da_temperature

### Animation

Zwei Gasbehälter bei gleichem Druck: kalt und warm, gleiche Teilchenzahl in unterschiedlichem Volumen. Darunter ein Ausschnitt der ISA-Tabelle, die Zeile 2000 m / 1,0068 kg/m³ wird hervorgehoben.

### Voice-over

Warum hängt die Dichtehöhe so stark vom Wetter ab? Die Gasgleichung gibt die Antwort: Rho gleich p durch R T. Bei gleichem Druck hat wärmere Luft eine geringere Dichte. An einem warmen Tag ist die Luft deshalb dünner, als es die Normalatmosphäre für denselben Druck erwarten lässt, und die Dichtehöhe liegt über der Druckhöhe. Kalte Luft ist dagegen dichter; die Dichtehöhe liegt dann darunter. Zum Ablesen genügt die ISA-Tabelle der Mitschrift. Beträgt die tatsächliche Dichte zum Beispiel eins Komma null null sechs acht Kilogramm pro Kubikmeter, finden wir diesen Wert in der Zeile für zweitausend Meter. Die Dichtehöhe beträgt dann zweitausend Meter, ganz unabhängig davon, wie hoch der Flugplatz geometrisch liegt.

## 08_07 — Vorsicht bei der Kurzformel

Duration: 61
Visual: baro_da_shortcut

### Animation

Die Kurzformel DA = PA·ρh/ρ0 erscheint, darunter das Gegenbeispiel PA = 0; die Formel wird durchgestrichen, die Definition über die ISA-Dichte eingerahmt.

### Voice-over

In manchen Unterlagen findet ihr eine stark vereinfachte Lehrnotation: D A gleich P A mal Rho h durch Rho null. Die Formel ist dimensionsrichtig, sie liefert also eine Höhe. Sie bildet aber nicht allgemein die Dichtehöhe ab, die wir über die inverse ISA-Dichtefunktion definiert haben. Ein einfaches Gedankenexperiment zeigt das Problem: Ist die Druckhöhe null, liefert die Kurzformel immer eine Dichtehöhe von null, egal wie warm oder kalt die Luft ist. Nach der Definition hängt die Dichtehöhe dagegen gerade von dieser Temperatur ab. Die Mitschrift betont deshalb: Die Kurzformel darf nicht an die Stelle der physikalischen Definition treten. Merkt euch die Definition, nicht die Abkürzung.

## 08_08 — Die Aneroiddose

Duration: 55
Visual: baro_aneroid

### Animation

Gewellte Membrandose mit Druckpfeilen von außen; der äußere Druck sinkt, die Dose dehnt sich aus, eine Stange schiebt den Zeiger über die Skala. Danach steigt der Druck wieder und die Dose wird zusammengedrückt.

### Voice-over

Wie wird der Druck überhaupt gemessen? Das Herzstück barometrischer Instrumente ist die Aneroiddose. Sie ist eine weitgehend evakuierte, verformbare Membrandose. In der Vorlesung wird eine Membran aus Kupfer-Beryllium erwähnt. Weil innen fast kein Gas ist, drückt vor allem der äußere Luftdruck auf die Membran; die Elastizität der Membran und eine Feder halten dagegen. Sinkt der äußere Druck, etwa im Steigflug, dehnt sich die Dose aus. Steigt der Druck, wird sie zusammengedrückt. Diese kleine Bewegung wird mechanisch übersetzt und auf einen Zeiger übertragen. Je nach Anschluss und Skala wird daraus ein Höhenmesser, ein Fahrtmesser oder ein Variometer.

## 08_09 — Kontrollfrage: Druckhöhe aus der Tabelle

Duration: 57
Visual: baro_pa_quiz

### Animation

Frage einblenden, Denkpause; Tabellenzeile 500 m ↔ 954,59 hPa, Kontrolle mit der Formel, Umrechnung in Fuß.

### Voice-over

Zur Kontrolle: Ein Instrument misst einen statischen Druck von neunhundertvierundfünfzig Komma fünf neun Hektopascal. Welche Druckhöhe ist das? Und welche Höhe zeigt ein Höhenmesser mit Standardeinstellung an? Haltet kurz an. Die Lösung: In der ISA-Tabelle steht dieser Druck genau in der Zeile für fünfhundert Meter. Auch die Formel liefert, eingesetzt, fünfhundert Meter. Mit Standardeinstellung zeigt der Höhenmesser diese Druckhöhe an, also rund eintausendsechshundertvierzig Fuß. Ob das Flugzeug tatsächlich fünfhundert Meter über dem Meer fliegt, hängt aber von der realen Atmosphäre ab. Damit wissen wir, wie aus Druck eine Höhe wird. Für die Fahrt brauchen wir zusätzlich einen zweiten Druck.

## 08_10 — Nächste Folge: Pitot-Statik-System

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal halten wir zwei Röhrchen in den Fahrtwind und lesen aus ihrem Druckunterschied ab, wie schnell das Flugzeug fliegt.
