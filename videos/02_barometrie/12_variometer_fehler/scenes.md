# 12 · Variometer und Messfehler

Quelle: [TSF Kapitel 2](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/02_barometrische_instrumente.tex) · Eigenständiges Lehrskript.

## 12_01 — Das Variometer

Duration: 73
Visual: baro_vsi_principle

### Animation

Schnitt durch ein Variometer: Membrandose direkt an der statischen Leitung, Gehäuse als Ausgleichskammer mit Drossel. Im Steigflug wird die Dose zusammengedrückt und der Zeiger schlägt nach Plus aus; im Horizontalflug geht er auf null zurück.

### Voice-over

Das Variometer zeigt die vertikale Steig- oder Sinkgeschwindigkeit an. In der barometrischen Bauform wird die zeitliche Änderung des statischen Luftdrucks in eine Druckdifferenz zwischen zwei Luftvolumina umgesetzt. Die Membrandose ist direkt an die statische Leitung angeschlossen. Das Gehäuse um sie herum bildet eine Ausgleichskammer, die nur über eine enge Drossel mit derselben Leitung verbunden ist. Steigt das Flugzeug, sinkt der statische Druck. In der Dose sinkt er sofort, in der Kammer nur verzögert, weil die Luft erst durch die Drossel entweichen muss. Der höhere Kammerdruck drückt die Dose zusammen, und der Zeiger schlägt in Richtung Steigen aus. Im gleichmäßigen Steigflug stellt sich eine konstante Druckdifferenz ein, die zur Steiggeschwindigkeit passt. Fliegt das Flugzeug wieder waagerecht, gleichen sich die Drücke aus, und die Anzeige geht auf null.

## 12_02 — Ansprechverhalten und Zeitkonstante

Duration: 72
Visual: baro_vsi_lag

### Animation

Sollkurve als Sprung und Istkurve als exponentielle Annäherung nach der Abbildung der Mitschrift; 63-Prozent-Marke und Zeit t_s; rechts die Gleichung des Verzögerungsglieds erster Ordnung.

### Voice-over

Das Variometer folgt einer Änderung der Steiggeschwindigkeit nicht verzögerungsfrei. Ursache sind die Drosselbohrungen: Der Druckausgleich braucht Zeit. Springt die tatsächliche Steigrate auf einen neuen Wert, nähert sich die Anzeige diesem Wert nur asymptotisch an. Als Maß für das Zeitverhalten verwendet die Vorlesung die Zeit t s, nach der etwa dreiundsechzig Prozent der endgültigen Änderung erreicht sind. Das entspricht einem linearen Verzögerungsglied erster Ordnung: y von t gleich y unendlich mal Klammer eins minus e hoch minus t durch Tau. Setzen wir t gleich Tau ein, steht dort eins minus e hoch minus eins, also etwa null Komma sechs drei zwei. Daher kommen die dreiundsechzig Prozent. Mit dem Wert t s lassen sich verschiedene Instrumente vergleichen. Anzeigeverzögerungen von bis zu etwa sechs Sekunden sind möglich.

## 12_03 — Die Beschleunigungspumpe

Duration: 50
Visual: baro_accel_pump

### Animation

Wechsel vom Steigen ins Sinken: Sollkurve, Anzeige ohne und mit Beschleunigungspumpe; die Kurve mit Pumpe erreicht den neuen Wert früher. Rechts die Bauelemente.

### Voice-over

Sechs Sekunden Verzögerung sind beim Wechsel zwischen Steigen und Sinken unangenehm. Eine Beschleunigungspumpe kann die Reaktion der Anzeige beschleunigen. Das System besitzt Kapillaren mit unterschiedlichen Querschnitten sowie ungleiche Luftvolumina in Membrandose und Gehäuse. Dadurch ändert sich der Druck in der Membrandose schneller als der Druck im Gehäuse. Beim Wechsel zwischen Steigen und Sinken entsteht kurzzeitig eine vergrößerte Druckdifferenz, und die beschleunigt den Zeigerausschlag. In der Grafik seht ihr den Unterschied: Mit Beschleunigungspumpe erreicht die Anzeige den neuen Wert früher. Die Kurven sind qualitativ gezeichnet, nicht gemessen.

## 12_04 — Verstopfte Leitungen

Duration: 80
Visual: baro_blockage

### Animation

Pitot-Statik-Schema aus Folge 09. Zuerst wird der Static Port blockiert: Höhenmesser bleibt stehen, Variometer zeigt null, Fahrtmesser falsch. Dann wird stattdessen das Pitotrohr blockiert: nur der Fahrtmesser ist betroffen. Zum Schluss wird die alternative statische Quelle hervorgehoben.

### Voice-over

Die Mitschrift stellt zwei Verständnisfragen: Was passiert bei einem verstopften Static Port, und was bei einem verstopften Pitotrohr? Die Lösung folgt aus den Druckanschlüssen. Haltet kurz an und überlegt selbst. Ist der Static Port verstopft, bleibt in den Leitungen der Druck eingeschlossen, der beim Verstopfen herrschte. Der Höhenmesser bleibt auf dieser Höhe stehen. Das Variometer sieht keine Druckänderung mehr und zeigt null. Auch der Fahrtmesser wird falsch, denn er vergleicht den Gesamtdruck mit einem veralteten statischen Druck: Im Steigflug zeigt er zu wenig, im Sinkflug zu viel. Ist dagegen das Pitotrohr verstopft, betrifft das nur den Fahrtmesser. Höhenmesser und Variometer arbeiten weiter. Bleibt im Pitotsystem ein konstanter Druck eingeschlossen, verhält sich die Fahrtanzeige wie ein Höhenmesser: Beim Steigen nimmt sie zu, auch wenn die Fahrt gleich bleibt. Für den statischen Anschluss gibt es deshalb eine alternative statische Druckquelle.

## 12_05 — Vier Fehlergruppen

Duration: 40
Visual: baro_error_groups

### Animation

Vier Kästen für die Fehlergruppen erscheinen nacheinander; anschließend werden sie den Ursachen Gerät, Druckabnahme und Atmosphäre farbig zugeordnet.

### Voice-over

Die Fehler barometrischer Instrumente teilt die Vorlesung in vier Gruppen ein. Erstens Eich- und Kompensationsfehler. Zweitens Hysterese- und Elastizitätsfehler. Drittens Statikdruckquellenfehler. Viertens atmosphärische Fehler, also Temperatur, Luftdruck und Wasserdampf beziehungsweise dynamische Druckänderungen. Die Einteilung hilft beim Denken: Die ersten beiden Gruppen sind geräteinterne Fehler. Die dritte betrifft die Druckabnahme am Flugzeug. Die vierte beschreibt Abweichungen der realen Luft von der Standardatmosphäre. Wir gehen die Gruppen nun der Reihe nach durch.

## 12_06 — Eichfehler und Hysterese

Duration: 70
Visual: baro_hysteresis

### Animation

Diagramm Hub über Druck nach der Abbildung der Mitschrift: steigender Ast, elastische Nachwirkung e am Ende, fallender Ast darüber; Hysterese h als Doppelpfeil zwischen den Ästen.

### Voice-over

Mangelhafte Eichung oder unvollständige Temperaturkompensation der Druckdosen können eine systematische Abweichung verursachen. Als Grenzwert für die Bodenanzeige nennt die Vorlesung ungefähr plus minus fünfzig Fuß. Die konkreten Instrumentenfehler stehen im Flughandbuch des jeweiligen Luftfahrzeugs. Die zweite Gruppe sieht man am besten in einem Diagramm: Wir tragen den Hub der Dose über dem Druck auf. Bei steigendem Druck läuft die Kurve auf dem einen Ast, bei fallendem Druck auf dem anderen. Diese Verlaufsabhängigkeit heißt Hysterese. Bei gleichem Druck hängt die Anzeige davon ab, ob der Druck vorher gestiegen oder gefallen ist. Fallender Luftdruck kann zu einer höheren Anzeige führen als steigender. Elastische Nachwirkung bedeutet: Auch nachdem die Druckänderung aufgehört hat, ändert sich die Anzeige noch eine gewisse Zeit im Sinne der Druckänderung weiter.

## 12_07 — Fehler der statischen Druckabnahme

Duration: 50
Visual: baro_static_error

### Animation

Rumpf in Seitenansicht mit Stromlinien; Überdruck an der Nase, Unterdruck an der Rumpfschulter, Static Port in einer günstigen Zone. Rechts die Größenordnung ±30 ft je 100 kn.

### Voice-over

Die dritte Gruppe betrifft die statische Druckentnahme. Der statische Luftdruck an der Flugzeugoberfläche ist wegen der Umströmung nicht überall gleich. Wo die Strömung aufgestaut wird, steigt der Druck; wo sie beschleunigt wird, sinkt er. Die statischen Druckentnahmestellen werden deshalb möglichst in Bereichen einer günstigen Strömung angeordnet, wo der örtliche Druck dem Umgebungsdruck nahekommt. Ganz verschwindet der Fehler nicht. Als mögliche Größenordnung für den Anzeigefehler nennt die Vorlesung bis zu plus minus dreißig Fuß je hundert Knoten Geschwindigkeit. Die konkreten Werte hängen von Flugzeug und Zulassungsbedingungen ab.

## 12_08 — Temperaturfehler

Duration: 65
Visual: baro_temp_error

### Animation

Drei Luftsäulen kalt, ISA und warm mit gleich vielen Druckflächen; die kalte Säule wird gestaucht, die warme gedehnt. Ein Flugzeug auf derselben Druckfläche liegt jeweils unterschiedlich hoch; eine gestrichelte Linie markiert die angezeigte Höhe.

### Voice-over

Jetzt die atmosphärischen Fehler, zuerst die Temperatur. Der Höhenmesser rechnet mit der Normalatmosphäre. Ist die Luft wärmer, ist sie bei gleichem Druck weniger dicht, und die Luftsäule dehnt sich aus. Die Druckflächen liegen weiter auseinander. Ein Flugzeug auf einer bestimmten Druckfläche ist dann tatsächlich höher als angezeigt. Bei kälterer Luft rücken die Druckflächen zusammen, und die tatsächliche Flughöhe ist kleiner als die angezeigte. Das ist die gefährliche Richtung, denn man ist näher am Gelände, als das Instrument glauben lässt. Als Faustregel nennt die Vorlesung etwa null Komma vier Prozent Höhenabweichung pro Grad Celsius Temperaturdifferenz. Bei fünftausend Fuß sind das rund zwanzig Fuß pro Grad. Die Regel ist eine Näherung für den betrachteten Anwendungsfall.

## 12_09 — Druckfehler

Duration: 63
Visual: baro_pressure_error

### Animation

Höhenmesser mit eingestellten 1030 hPa bei tatsächlich 1013,25 hPa: Zeiger läuft zu hoch. Darunter Balkenvergleich der Faustregel 469 ft mit dem genauen Wert 454 ft.

### Voice-over

Der zweite atmosphärische Fehler ist der Druckfehler. Ein falscher Bezugsdruck auf der Nebenskala verschiebt die gesamte Höhenanzeige. In Meereshöhennähe ergibt sich als Näherung eine Änderung von etwa achtundzwanzig Fuß pro Hektopascal Differenz. Die Richtung: Liegt der tatsächliche Luftdruck unter dem eingestellten Bezugswert, wird die Höhe zu groß angezeigt. Prüfen wir die Faustregel am Beispiel mit dem Druckabfall über Nacht. Eintausenddreißig minus eintausenddreizehn Komma zwei fünf sind sechzehn Komma sieben fünf Hektopascal. Mal achtundzwanzig Fuß ergibt das rund vierhundertneunundsechzig Fuß. Die Rechnung mit der Druckhöhenformel lieferte vierhundertvierundfünfzig Fuß, die Faustregel liegt also nah dran. Und die Richtung stimmt: Der tatsächliche Druck lag unter der Einstellung, die Anzeige war zu hoch.

## 12_10 — Wasserdampffehler

Duration: 55
Visual: baro_vapour

### Animation

Zwei Gasbehälter bei gleichem Druck und gleicher Temperatur mit gleicher Teilchenzahl: trocken und feucht, im feuchten Behälter sind einige Teilchen leichtere Wassermoleküle. Rechts die Werte aus der Mitschrift.

### Voice-over

Der dritte atmosphärische Fehler ist der Wasserdampffehler. Die Standardatmosphäre ist trocken definiert. Reale Luft enthält aber Wasserdampf, in feuchter Luft bis zu ungefähr vier Volumenprozent. Fast der gesamte atmosphärische Wasserdampf befindet sich in der Troposphäre. Bei gleichem Druck und gleicher Temperatur ist Wasserdampf nur etwa fünf Achtel so dicht wie trockene Luft. Feuchte Luft ist deshalb etwas leichter als trockene. Die verringerte Luftdichte kann eine um maximal rund null Komma fünf Prozent größere wahre als angezeigte Höhe verursachen. Weil dieser Fehler klein ist und immer in dieselbe Richtung zeigt, wird er in der Höhenmessung üblicherweise vernachlässigt.

## 12_11 — Kontrollfrage: Fehler zuordnen

Duration: 68
Visual: baro_error_quiz

### Animation

Drei Situationen als Fragen, Denkpause, dann die Antworten mit Fehlergruppe und Richtung.

### Voice-over

Zum Abschluss eine Kontrollfrage mit drei Situationen. Erstens: Ihr fliegt in deutlich kälterer Luft als in der Standardatmosphäre. Seid ihr höher oder tiefer als angezeigt? Zweitens: Der tatsächliche Luftdruck liegt unter dem eingestellten Bezugsdruck. Wie ist die Anzeige? Drittens: Die Anzeige hängt davon ab, ob der Druck vorher gestiegen oder gefallen ist. Welcher Fehler ist das? Haltet an. Die Lösungen: Bei kalter Luft seid ihr tiefer als angezeigt; das ist der Temperaturfehler. Ist der tatsächliche Druck niedriger als eingestellt, zeigt der Höhenmesser zu viel an; das ist der Druckfehler. Und die Verlaufsabhängigkeit ist die Hysterese, ein geräteinterner Fehler der Druckdose. Damit habt ihr die barometrischen Instrumente komplett: Normalatmosphäre, Druck- und Dichtehöhe, Pitot-Statik-System, Fahrt, Höhe, Steigrate und ihre Fehler.

## 12_12 — Nächste Folge: Drehimpuls und Kardanlager

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Im nächsten Kapitel verlassen wir den Luftdruck: Ein schnell drehender Kreisel hält seine Achse im Raum fest, und genau das nutzen die Fluglageinstrumente.
