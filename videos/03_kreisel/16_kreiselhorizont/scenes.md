# 16 · Kreiselhorizont und Wendezeiger

Quelle: [TSF Kapitel 3](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/03_kreisel.tex) · Eigenständiges Lehrskript.

## 16_01 — Fluglage gegenüber dem Erdhorizont

Duration: 43
Visual: e16_attitude

### Animation

Schematischer Kreiselhorizont mit festem Flugzeugsymbol; der künstliche Horizont wandert beim Nicken nach unten und neigt sich beim Rollen.

### Voice-over

Der Kreiselhorizont, englisch attitude indicator, zeigt die Fluglage gegenüber dem Erdhorizont an, insbesondere Nickwinkel und Rollwinkel. Das Flugzeugsymbol ist fest mit dem Gehäuse verbunden, der künstliche Horizont dahinter bleibt am echten Horizont ausgerichtet. Nickt das Flugzeug nach oben, wandert der Horizont im Bild nach unten. Rollt es, neigt sich der Horizont gegenüber dem Symbol. Die Referenz liefert ein Lotkreisel: Seine Laufachse orientiert sich an der Lotrichtung. Unsere Skizze ist didaktisch vereinfacht und kein originalgetreues Instrument.

## 16_02 — Der Lotkreisel und seine Stützung

Duration: 46
Visual: e16_vertical_gyro

### Animation

Räumliche Lagerung mit senkrechter Laufachse, Rahmenachsen längs und quer; Pendel als Schwerkraftfühler; die gekippte Achse präzediert zurück ins Lot.

### Voice-over

Beim einfachen Lotkreisel liegen die Achsen in drei Richtungen: Die Rahmenachsen zeigen längs und quer, englisch fore and aft und lateral, die Laufachse steht senkrecht, vertical. Auch dieser Kreisel driftet, scheinbar und real. Um die Lotrichtung zu halten, misst er sie mit Schwerkraftfühlern: Pendel, Kugeln oder Elektrolytlibellen. Weicht die Laufachse vom Lot ab, erzeugen Eigengewicht, pneumatische oder mechanische Momente ein Stützmoment, und der Läufer präzediert zurück in die Lotrichtung. Wichtig für die Praxis: Die gezeigte einfache mechanische Bauart ist nicht kunstflugtauglich.

## 16_03 — Beschleunigungsfehler

Duration: 45
Visual: e16_accel_error

### Animation

Seitenansicht: Flugzeug beschleunigt; Gewichtskraft und träge Kraft addieren sich zu einer schrägen Resultierenden; das Pendel schwenkt nach hinten aus, gestrichelt das wahre Lot.

### Voice-over

Schwerkraftfühler haben eine Schwäche: Sie können Schwerkraft und Trägheitskräfte nicht unterscheiden. Beschleunigt das Flugzeug in Längsrichtung, wirkt auf das Pendel neben der Gewichtskraft eine träge Kraft entgegen der Beschleunigung. Die Summe beider Kräfte zeigt nicht mehr genau nach unten. Das Pendel meldet eine scheinbar gekippte Lotrichtung, und die Stützung präzediert den Kreisel langsam in diese falsche Richtung. Die Vorlesung beschreibt das als träge Wirkung auf einen Schwerpunkt außerhalb der Drehachse, die die Lotreferenz verfälscht. Das ist der Beschleunigungsfehler.

## 16_04 — Drehfehler im Kurvenflug

Duration: 49
Visual: e16_turn_error

### Animation

Frontansicht eines Flugzeugs in Schräglage: Gewichtskraft und Fliehkraft ergeben eine Resultierende entlang der Hochachse; das Pendel folgt ihr; daneben ein kleiner Horizont, dessen angezeigte Schräglage kleiner wird als die wahre.

### Voice-over

Im Kurvenflug tritt ein zweiter Fehler auf, der Dreh- oder Fliehkraftfehler. In der Kurve wirken Fliehkraftanteile auf den Rotor und auf den Pendelschwerpunkt. Diese Kräfte sind unterschiedlich, und die Resultierende aus Gewichtskraft und Fliehkraft zeigt nicht mehr zum wahren Lot. Die Lotfühlung wird dadurch verfälscht, und die angezeigte Schräglage weicht von der wirklichen Schräglage ab. In der Fehlergeometrie aus der Vorlesung liefert die Anzeige einen zu kleinen Rollwinkel. Merkt euch das Prinzip: Jede Lotfühlung misst die Resultierende aus Schwerkraft und Trägheitskräften, nicht die Schwerkraft allein.

## 16_05 — Elektrische Stützung

Duration: 57
Visual: e16_electric

### Animation

Lotkreisel mit Buchstabenkennungen a bis g wie in der Vorlesung: Läufer, Elektrolytlibellen, Drehmomenterzeuger, Winkelabgriffe, Gestell, Innen- und Außenrahmen; rechts die Tabelle.

### Voice-over

Neben der mechanischen gibt es eine elektrische Stützung. In der Skizze aus der Vorlesung sind die Bauteile mit Buchstaben gekennzeichnet. a ist der Läufer. Er sitzt im Innenrahmen f, der im Außenrahmen g gelagert ist, und g sitzt im Gestell e. Zwei Elektrolytlibellen b eins und b zwei erkennen die Neigung. Zwei Drehmomenterzeuger c eins und c zwei stützen den Kreisel, indem sie die Laufachse zurück ins Lot präzedieren lassen. Die Winkelabgriffe d eins und d zwei stellen die Anzeigegrößen bereit: d eins den Rollwinkel, d zwei den Nickwinkel. Fühlen, stützen, abgreifen: Das sind die drei Aufgaben dieser Bauteile.

## 16_06 — Der Wendezeiger

Duration: 58
Visual: e16_turn_gyro

### Animation

Draufsicht: Flugzeug dreht um die Hochachse; Rückansicht des Kreiselrahmens mit Federn: der Rahmen kippt gegen die Federn, der Zeiger schlägt aus; bei doppelter Drehrate doppelte Auslenkung.

### Voice-over

Nun zum Wendezeiger, englisch turn indicator. Er zeigt nicht die Lage, sondern die Drehgeschwindigkeit des Flugzeugs und reagiert damit auch auf unbeabsichtigte Kursänderungen. Sein Kreiselrahmen hat nur einen Drehfreiheitsgrad und ist durch eine Feder gefesselt. Dreht sich das Flugzeug um die Hochachse, zwingt es die Laufachse, sich mitzudrehen. Für diese erzwungene Drehung braucht es nach Omega P ungefähr M durch L ein Moment M ungefähr L mal Psi Punkt. Dieses Präzessionsmoment lenkt den Rahmen gegen die Federkraft aus, so weit, bis die Feder das Moment aufbringt. Je schneller die Drehung, desto größer die Auslenkung. Ein Gestänge überträgt sie auf den Zeiger.

## 16_07 — Die Standardkurve

Duration: 46
Visual: e16_standard_rate

### Animation

Flugzeug fliegt einen Vollkreis, Zeitzähler bis 120 s, Kurswinkel bis 360°; Wendezeiger steht auf der Standardmarke; Rechnung 360°/2 min = 3°/s.

### Voice-over

Auf der Skala des Wendezeigers ist eine Marke für die Standardkurve, englisch standard rate turn. Sie entspricht einem Vollkreis in zwei Minuten. Rechnen wir: dreihundertsechzig Grad geteilt durch zwei Minuten sind dreihundertsechzig Grad durch hundertzwanzig Sekunden, also drei Grad pro Sekunde. Ein Halbkreis dauert bei dieser Drehrate eine Minute. Beachtet die Grenzen: Wie die Anzeige zu interpretieren ist, hängt davon ab, ob die Kurve koordiniert geflogen wird. Der Wendezeiger allein beschreibt nicht sämtliche Lagewinkel. Er zeigt eine Drehrate, keinen Rollwinkel.

## 16_08 — Zeiger und Kugel

Duration: 42
Visual: e16_turn_slip

### Animation

Neun Anzeigebeispiele in drei Reihen und drei Spalten: Zeiger links, mittig, rechts; Kugel links, mittig, rechts; die mittlere Kugelreihe wird als koordiniert markiert.

### Voice-over

Der kombinierte Turn-and-Slip Indicator enthält zusätzlich ein Inclinometer mit einer Kugel. Es dient der Beurteilung der seitlichen Flugkoordination. Zeiger und Kugel interpretiert ihr unabhängig voneinander: Der Zeiger beschreibt die Drehrate, die Kugel die seitliche Beschleunigungswirkung. Liegt die Kugel in der Mitte, ist der Flug seitlich koordiniert. Drei Zeigerstellungen, links, mittig und rechts, kombiniert mit drei Kugelpositionen ergeben neun unterschiedliche Anzeigebeispiele. Lest stets zuerst den Zeiger für die Drehung, dann die Kugel für die Koordination.

## 16_09 — Schwingungen des Wendekreisels

Duration: 48
Visual: e16_oscillation

### Animation

Oben Sprungantwort ungedämpft schwingend und gedämpft; unten Resonanzkurven für zwei Federsteifigkeiten mit verschobener Eigenfrequenz; Lageregelungskreis als drittes Stichwort.

### Voice-over

Feder und Kreiselrahmen bilden ein schwingungsfähiges System. Drei Schwingungsarten sind zu unterscheiden. Erstens das Einschwingen nach einer Änderung des Eingangssignals: Schwach gedämpft schwingt der Zeiger über und pendelt, mit einer viskosen Flüssigkeit gedämpft kommt er ruhig zur Ruhe. Zweitens erzwungene Schwingungen bei periodischer Anregung: Nahe der Eigenfrequenz kommt es zur Resonanz. Eine andere Federelastizität verschiebt die Eigenfrequenz und damit den Resonanzbereich. Drittens Schwingungen in einem Lageregelungskreis, der die Anzeige nach einer Störung wieder zum vorgegebenen Sollkurs führt. Dessen Regelungsdynamik vertieft die Vorlesung nicht weiter.

## 16_10 — Die Unterdruckanlage

Duration: 50
Visual: e16_vacuum

### Animation

Luftweg-Schema nach der Mitschrift: Filter, Heading und Attitude Indicator, Suction Gauge, Relief Valve, Pumpe, Overboard Vent Line; Luftpunkte strömen durch die Leitungen, die Saugdruckanzeige schlägt aus.

### Voice-over

Mechanische Kreisel brauchen einen Antrieb. Eine wichtige Lösung ist die Unterdruckanlage. Die Vakuumpumpe erzeugt den nötigen Druckunterschied. Luft strömt durch den Vakuumfilter in den Kurskreisel und den Kreiselhorizont, treibt dort die Kreiselläufer an und gelangt zur Pumpe. Über die Overboard Vent Line wird sie abgeführt. Das Regelventil, das Vacuum Relief Valve, begrenzt die Druckdifferenz. Die Saugdruckanzeige, englisch Suction Gauge, überwacht ihren Betriebswert. Die Zeichnung ist ein vereinfachtes Luftweg- und Überwachungsschema. Als weiteres Instrumentprinzip nennt die Vorlesung noch den Laserkreisel. Dazu liefern die Unterlagen aber keine technische Vertiefung.

## 16_11 — Kontrollfrage: Drei Kreiselinstrumente

Duration: 38
Visual: e16_quiz

### Animation

Drei Instrumente mit Frage, Denkpause, dann Anzeigegrößen: Kurs, Fluglage, Drehrate; Zusatzaufgabe 90° bei Standardrate.

### Voice-over

Zum Abschluss des Kapitels die Kontrollfrage: Welche Größen zeigen Kurskreisel, Kreiselhorizont und Wendezeiger an? Haltet kurz an. Der Kurskreisel zeigt den Kurs, also den Azimut. Der Kreiselhorizont zeigt die Fluglage, Nick- und Rollwinkel gegenüber dem Erdhorizont. Der Wendezeiger zeigt die Drehrate; die Standardkurve hat drei Grad pro Sekunde. Und eine Zusatzfrage: Wie lange dauert bei Standardrate eine Kursänderung um neunzig Grad? Neunzig durch drei ergibt dreißig Sekunden.

## 16_12 — Nächste Folge: Sechs Messgrößen eines INS

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Mechanische Kreisel zeigen eine Richtung oder eine Drehrate. Ein Inertialnavigationssystem braucht sechs Messgrößen. Wie wird daraus eine Position, ganz ohne Blick nach draußen?
