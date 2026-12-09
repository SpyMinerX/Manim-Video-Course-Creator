# 07 · Die Normalatmosphäre

Quelle: [TSF Kapitel 2](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/02_barometrische_instrumente.tex) · Eigenständiges Lehrskript.

## 07_01 — Warum ein Referenzmodell?

Duration: 56
Visual: baro_air_column

### Animation

Luftsäule über dem Boden, deren Teilchendichte nach oben abnimmt; ein Flugzeug steigt, die Druckanzeige neben ihm sinkt mit. Rechts: Instrument misst Druck, Modell nötig, ICAO-Normalatmosphäre.

### Voice-over

Ein barometrisches Instrument misst weder den Abstand zum Boden noch die Geschwindigkeit direkt. Es misst Luftdruck. Über jedem Flugzeug lastet eine Luftsäule, und je höher wir steigen, desto weniger Luft liegt noch über uns. Deshalb sinkt der Druck mit der Höhe. Um aus einem Druckwert eine Höhe zu machen, brauchen wir aber ein Modell, das jedem Druck eine Höhe zuordnet. Dieses Modell muss für alle Instrumente gleich sein, sonst würden zwei Flugzeuge im selben Luftraum ihre Höhe nach verschiedenen Regeln bestimmen. In dieser Folge leiten wir das Modell her: die ICAO-Normalatmosphäre. Wir starten mit zwei physikalischen Grundgleichungen.

## 07_02 — Die Gasgleichung

Duration: 57
Visual: baro_gas_law

### Animation

Behälter mit bewegten Gasteilchen; Gleichung p = ρRT mit Bedeutung der Größen. Danach dehnt sich der Behälter bei gleichem Druck und höherer Temperatur aus: gleiche Teilchenzahl, geringere Dichte.

### Voice-over

Die erste Grundgleichung ist die Gasgleichung. Für ein ideales Gas, und als Modell für trockene Luft, gilt: p gleich Rho mal R mal T. Dabei ist p der absolute Luftdruck, Rho die Dichte und T die absolute Temperatur in Kelvin. R ist die spezifische Gaskonstante der Luft, zweihundertsiebenundachtzig Komma null fünf acht Joule pro Kilogramm und Kelvin. Die Gleichung verknüpft drei Zustandsgrößen. Kennen wir zwei davon, folgt die dritte. Eine Folgerung ist für uns besonders wichtig: Bei gleichem Druck hat wärmere Luft eine geringere Dichte. Diese Aussage brauchen wir später bei der Dichtehöhe und bei den Temperaturfehlern des Höhenmessers.

## 07_03 — Kräftegleichgewicht am Luftpaket

Duration: 78
Visual: baro_air_parcel

### Animation

Dünne Luftscheibe mit Querschnitt S und Höhe dH; Druckkraft von unten, Druckkraft von oben und Gewicht als Pfeile. Rechts entsteht schrittweise die hydrostatische Grundgleichung.

### Voice-over

Die zweite Grundgleichung gewinnen wir aus einem Kräftegleichgewicht. Wir schneiden aus der Atmosphäre ein dünnes Luftpaket mit der Querschnittsfläche S und der Höhe d H heraus. Von unten drückt die Luft mit der Kraft p mal S nach oben. Von oben drückt sie mit p plus d p, mal S, nach unten. Dazu kommt das Gewicht des Pakets, g mal d m. Im Gleichgewicht ist die Kraft nach oben genauso groß wie die beiden Kräfte nach unten. Die Masse des Pakets ist Dichte mal Volumen, also Rho mal S mal d H. Setzen wir das ein, kürzt sich die Fläche S heraus. Übrig bleibt die hydrostatische Grundgleichung: d p gleich minus Rho mal g mal d H. Das Minuszeichen sagt: Steigt die Höhe, sinkt der Druck. Und zwar umso stärker, je dichter die Luft ist.

## 07_04 — Exponentielle Druckabnahme

Duration: 77
Visual: baro_exp_decay

### Animation

Gasgleichung in die Hydrostatik einsetzen, dp/p hervorheben. Links wird die Exponentialkurve für konstante Temperatur gezeichnet; gleich große Höhenstufen zeigen den gleichen Faktor.

### Voice-over

Jetzt verbinden wir beide Gleichungen. Aus der Gasgleichung folgt: Rho ist gleich p durch R T. Setzen wir das in die hydrostatische Grundgleichung ein, steht auf beiden Seiten der Druck. Wir teilen durch p und erhalten: d p durch p gleich minus g durch R T mal d H. Links steht die relative Druckänderung. Bei konstanter Temperatur ist sie pro Höhenstufe immer gleich groß. Eine Größe mit dieser Eigenschaft nimmt exponentiell ab. Integrieren wir von einer Referenzhöhe H A mit dem Druck p A bis zur Höhe H, erhalten wir bei konstanter Temperatur T A: p von H gleich p A mal e hoch minus g mal Klammer H minus H A, geteilt durch R mal T A. Jede gleich große Höhenstufe verringert den Druck also um denselben Faktor, nicht um denselben Betrag.

## 07_05 — Linear veränderliche Temperatur

Duration: 78
Visual: baro_lapse_rate

### Animation

Temperaturgerade T(H) mit negativer Steigung ν und Steigungsdreieck; rechts das allgemeine Integral, der lineare Ansatz und die eingerahmte Potenzformel.

### Voice-over

In der unteren Atmosphäre ist die Temperatur nicht konstant, sie nimmt mit der Höhe ab. Allgemein steht im Exponenten deshalb ein Integral über eins durch T von h. Die Mitschrift nimmt nun einen linearen Temperaturverlauf an: T von H gleich T A plus Nü mal Klammer H minus H A. Nü ist der Temperaturgradient in Kelvin pro Meter. Für Nü ungleich null lässt sich das Integral lösen, und aus der Exponentialfunktion wird eine Potenz: p von H gleich p A mal Klammer eins plus Nü mal H minus H A durch T A, hoch minus g durch R Nü. Da Nü in der Troposphäre negativ ist, wird die Klammer mit der Höhe kleiner und der Exponent positiv. Beide Formeln setzen voraus, dass die Erdbeschleunigung im betrachteten Höhenbereich annähernd konstant ist und der angenommene Temperaturverlauf passt.

## 07_06 — Die ICAO-Normalatmosphäre

Duration: 62
Visual: baro_isa_values

### Animation

Tabelle der ICAO-Referenzgrößen baut sich zeilenweise auf, ein Markierungsbalken läuft mit. Unten der Hinweis: vereinbartes Modell, die reale Atmosphäre kann abweichen.

### Voice-over

Für die Kalibrierung barometrischer Instrumente wird ein gemeinsames Referenzmodell vereinbart: die ICAO-Normalatmosphäre. Am Meeresspiegel beträgt die Temperatur fünfzehn Grad Celsius, also zweihundertachtundachtzig Komma eins fünf Kelvin. Der Luftdruck beträgt eintausenddreizehn Komma zwei fünf Hektopascal und die Dichte eins Komma zwei zwei fünf fünf Kilogramm pro Kubikmeter. In der Troposphäre nimmt die Temperatur um sechs Komma fünf Kelvin pro Kilometer ab. Die Fallbeschleunigung ist neun Komma acht null sechs sechs fünf Meter pro Quadratsekunde. Die Modellluft ist vollkommen trocken, hat also null Prozent relative Feuchte, und enthält zwanzig Komma neun Prozent Sauerstoff. Wichtig: Das ist eine vereinbarte Standardatmosphäre. Die reale Atmosphäre an einem bestimmten Tag kann davon abweichen.

## 07_07 — Die Druck-Höhen-Kurve

Duration: 85
Visual: baro_isa_curve

### Animation

Achsen Luftdruck in hPa und Höhe in km; die ISA-Kurve wird von 1013,25 hPa bis 226 hPa bei 11 km gezeichnet, eine gestrichelte Gerade zeigt den Unterschied zu einem linearen Verlauf; Tropopause markiert. Rechts die drei Beziehungen.

### Voice-over

Setzen wir die ISA-Werte in die Potenzformel ein, erhalten wir für die Höhe h in Kilometern drei handliche Beziehungen. Die Temperatur in Grad Celsius ist fünfzehn minus sechs Komma fünf mal h. Der Druck in Hektopascal ist eintausenddreizehn Komma zwei fünf mal Klammer zweihundertachtundachtzig minus sechs Komma fünf h, durch zweihundertachtundachtzig, hoch fünf Komma zwei fünf fünf. Die Dichte folgt mit demselben Bruch, aber mit dem Exponenten vier Komma zwei fünf fünf. Die zweihundertachtundachtzig Kelvin und die gerundeten Exponenten sind Teil dieser Näherung. Zeichnen wir die Kurve, sehen wir: Der Druck hängt nicht linear von der Höhe ab. In elf Kilometern liegt die Temperatur bei etwa minus sechsundfünfzig Komma fünf Grad, der Druck bei rund zweihundertsechsundzwanzig Hektopascal. Bei etwa elf Kilometern liegt die Tropopause; dort ändert sich in der vollständigen Normalatmosphäre das Temperaturmodell. Die Tabelle der Mitschrift setzt den linearen Verlauf bis zwölf Kilometer nur tabellarisch fort.

## 07_08 — Woher kommen die Exponenten?

Duration: 91
Visual: baro_exponents

### Animation

Links Druck- und Dichteverhältnis über der Höhe; die Dichtekurve liegt rechts der Druckkurve. Rechts der Exponent aus g, R und ν mit Zahlen, dann die Dichte über die Gasgleichung mit um eins kleinerem Exponenten.

### Voice-over

Woher kommt der Exponent fünf Komma zwei fünf fünf? Er ist kein Zufallswert, sondern folgt direkt aus unserer Herleitung. Der Exponent war minus g durch R Nü. Mit g gleich neun Komma acht null sechs sechs fünf, R gleich zweihundertsiebenundachtzig Komma null fünf acht und Nü gleich minus null Komma null null sechs fünf Kelvin pro Meter ergibt sich etwa fünf Komma zwei fünf sechs. Die Mitschrift rundet auf fünf Komma zwei fünf fünf. Und warum ist der Dichteexponent genau um eins kleiner? Die Klammer in der Formel ist nichts anderes als das Temperaturverhältnis T durch T null. Aus der Gasgleichung folgt Rho gleich p durch R T. Der Druck ist proportional zu dieser Klammer hoch fünf Komma zwei fünf fünf. Teilen wir durch die Temperatur, also durch dieselbe Klammer hoch eins, bleibt der Exponent vier Komma zwei fünf fünf. Die Dichte nimmt deshalb etwas langsamer ab als der Druck, weil die Luft nach oben gleichzeitig kälter wird.

## 07_09 — Kontrollfrage: ISA in zwei Kilometern

Duration: 65
Visual: baro_isa_quiz

### Animation

Frage einblenden, Denkpause, dann Temperatur und Druck Schritt für Schritt; Vergleich mit dem Tabellenwert 794,88 hPa.

### Voice-over

Zeit für eine Kontrollfrage. Welche Temperatur und welchen Druck liefert die Normalatmosphäre in zweitausend Metern Höhe? Haltet das Video an und rechnet selbst. Die Kontrolle: Für die Temperatur rechnen wir fünfzehn minus sechs Komma fünf mal zwei, das sind zwei Grad Celsius. Für den Druck bilden wir den Bruch zweihundertachtundachtzig minus dreizehn durch zweihundertachtundachtzig, also zweihundertfünfundsiebzig durch zweihundertachtundachtzig. Das sind etwa null Komma neun fünf vier neun. Hoch fünf Komma zwei fünf fünf ergibt etwa null Komma sieben acht vier fünf. Mal eintausenddreizehn Komma zwei fünf erhalten wir rund siebenhundertfünfundneunzig Hektopascal. Die ISA-Tabelle der Mitschrift nennt siebenhundertvierundneunzig Komma acht acht Hektopascal. Nach nur zwei Kilometern fehlt also schon rund ein Fünftel des Bodendrucks.

## 07_10 — Nächste Folge: Druckhöhe und Dichtehöhe

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal fragen wir: Wie hoch fliegt ein Flugzeug eigentlich, wenn die Luft an diesem Tag gar nicht der Normalatmosphäre entspricht?
