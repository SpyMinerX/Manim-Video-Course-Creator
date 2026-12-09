# 22 · ECEF, NED und geodätische Koordinaten

Quelle: [TSF Kapitel 4](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/04_ins_ecef.tex) · Eigenständiges Lehrskript.

## 22_01 — Ein erdfestes Koordinatensystem

Duration: 57
Visual: ins_ecef_globe

### Animation

Feststehende Kugel mit Äquator, Greenwich-Meridian und Nordpol; ECEF-Achsen X, Y, Z aus dem Mittelpunkt. Ein Flugzeugpunkt mit Breiten- und Längenbogen, daran die lokalen Pfeile Nord und Ost.

### Voice-over

Für den erdfesten Ortsbezug führen wir das Earth-Centered, Earth-Fixed-System ein, kurz ECEF. Sein Ursprung liegt im Erdmittelpunkt, und es dreht sich mit der Erde mit. Die Z-Achse zeigt zum Nordpol, die X-Achse durch den Schnittpunkt von Äquator und Greenwich-Meridian, die Y-Achse ergänzt das System rechtshändig. Zur Veranschaulichung zeichnen wir zunächst eine feststehende, nicht drehende Kugel mit Nordpol, Greenwich-Meridian, Äquator, Längengrad und Breitengrad. Am Ort des Flugzeugs heften wir die regionalen Richtungen Nord und Ost an. Das ist der Unterschied: ECEF ist ein globales System mit Ursprung im Erdmittelpunkt. NED ist ein lokales System, das an jedem Ort anders liegt.

## 22_02 — Schwere und Höhenkanal

Duration: 62
Visual: ins_ecef_gravity

### Animation

Erdkreis mit Schwerepfeilen in drei Höhen, die nach außen kürzer werden; rechts g = g(altitude). Danach Kreislauf: Höhe zu groß → g zu klein → scheinbare Beschleunigung nach oben → Höhe noch größer; barometrische Höhe als externe Stabilisierung.

### Voice-over

Die Erdbeschleunigung ist nicht überall gleich. Insbesondere nimmt ihre Stärke mit dem Abstand vom Erdmittelpunkt ab, die Vorlesung schreibt g als Funktion der Höhe. Für ein INS ist das wichtig, denn es muss die Schwere selbst herausrechnen. Integrierte Schwerefehler führen deshalb besonders in der Höhe zu einem wachsenden Positionsfehler. Anschaulich: Ist die berechnete Höhe zu groß, setzt die Rechnung ein etwas zu kleines g an. Die übrig bleibende scheinbare Beschleunigung zeigt nach oben und vergrößert den Höhenfehler weiter. Für erdnahe Navigation nennt die Vorlesung deshalb ausdrücklich eine externe Stabilisierung, zum Beispiel durch die barometrische Höhenmessung aus Kapitel zwei. Eine Kompensation des Erdmagnetfelds enthält die gezeigte Rechenfolge übrigens nicht.

## 22_03 — Von Breite, Länge und Höhe nach ECEF

Duration: 83
Visual: ins_ecef_forward

### Animation

Meridianschnitt durch ein (übertrieben abgeplattetes) Ellipsoid; Punkt mit Flächennormale, Breite φ, Querkrümmungsradius N bis zur Erdachse und Höhe h. Rechts die drei Gleichungen, N(φ) und e² = 2f − f²; Vermerk „nicht prüfungsrelevant“.

### Voice-over

Wie hängen geodätische Koordinaten und ECEF zusammen? Ein Ort wird geodätisch durch die Breite Phi, die Länge Lambda und die Ellipsoidhöhe h beschrieben. Die Vorwärtsrechnung nach ECEF liefert drei Gleichungen. X gleich Klammer N von Phi plus h, mal Kosinus Phi mal Kosinus Lambda. Y genauso, nur mit Sinus Lambda. Z gleich Klammer N von Phi mal eins minus e Quadrat plus h, mal Sinus Phi. Dabei ist N von Phi der Querkrümmungsradius: a geteilt durch die Wurzel aus eins minus e Quadrat mal Sinus Quadrat Phi. In der Skizze ist N die Strecke entlang der Flächennormale bis zur Erdachse. Das e Quadrat ist die erste numerische Exzentrizität im Quadrat, e Quadrat gleich zwei f minus f Quadrat, mit der Abplattung f aus Kapitel eins. Wichtig: Diese Formeln sind in der Vorlesung als nicht prüfungsrelevant gekennzeichnet. Sie zeigen aber, wie das Ellipsoid in die Rechnung eingeht.

## 22_04 — Probe am Äquator und am Pol

Duration: 83
Visual: ins_ecef_check

### Animation

Ellipse mit Punkten am Äquator und am Nordpol; für beide werden die Gleichungen Schritt für Schritt ausgewertet. Ergebnis X = a am Äquator und Z = a(1 − f) = b am Pol.

### Voice-over

Machen wir zwei Proben, ganz ohne Taschenrechner. Am Äquator auf dem Nullmeridian sind Phi, Lambda und h null. Der Sinus von null ist null, also ist N gleich a. Damit wird X gleich a, Y und Z sind null. Der Punkt liegt genau am Ende der großen Halbachse, wie erwartet. Jetzt der Nordpol: Phi ist neunzig Grad. Kosinus Phi ist null, also verschwinden X und Y. Für Z brauchen wir N mal eins minus e Quadrat. N ist am Pol a durch die Wurzel aus eins minus e Quadrat. Zusammen bleibt a mal Wurzel aus eins minus e Quadrat. Mit e Quadrat gleich zwei f minus f Quadrat ist eins minus e Quadrat gleich Klammer eins minus f zum Quadrat. Also ist Z gleich a mal eins minus f, und das ist genau die kleine Halbachse b. Die Formel landet am Pol also auf dem Ellipsoid.

## 22_05 — Zurück von ECEF zur Breite

Duration: 77
Visual: ins_ecef_inverse

### Animation

Die Rückrechnungsformeln erscheinen zeilenweise: P, Hilfswinkel ϑ, φ, λ = atan2(Y, X), N(φ), h. Rahmen „nicht prüfungsrelevant“; Hinweis h über dem Ellipsoid, nicht über MSL, gültig unter 1000 km.

### Voice-over

Die Rückrechnung von X, Y und Z nach Breite, Länge und Höhe ist schwieriger, weil die Breite auf beiden Seiten der Gleichung steckt. Die Vorlesung zeigt eine geschlossene Näherung, die ausdrücklich nicht prüfungsrelevant ist. Zuerst der Abstand von der Erdachse: P gleich Wurzel aus X Quadrat plus Y Quadrat. Dann ein Hilfswinkel, das geschwungene Theta, aus dem Arkustangens von Z mal a durch P mal b. Damit folgt die Breite Phi über einen weiteren Arkustangens, in dem e Quadrat und die zweite Exzentrizität e Strich Quadrat stehen. Die Länge ist einfach atan zwei von Y und X. Schließlich die Höhe: h gleich P durch Kosinus Phi minus N von Phi. Die Näherung berücksichtigt die Krümmung des Ellipsoids und wird für Höhen unter tausend Kilometern angegeben. Achtung: h liegt über der Ellipsoidoberfläche, nicht notwendigerweise über dem mittleren Meeresspiegel.

## 22_06 — Rechenketten in ECEF und im Inertialraum

Duration: 69
Visual: ins_ecef_chains

### Animation

Oben das ECEF-Blockschaltbild: f^B → C^E_B → Summe mit g^E (Gravity Routine) → ∫ → v^E → ∫ → R^E → Conversion Routine → φ, λ, h; Abzweig C^N_E → v^N. Unten die Inertialvariante mit Ω^I × R^I. Beide als nicht prüfungsrelevant markiert.

### Voice-over

Mit diesen Umrechnungen lässt sich die Navigation auch direkt im ECEF-System rechnen. Das Blockschaltbild ist in der Vorlesung als nicht prüfungsrelevant gekennzeichnet. Die Messwerte gehen über C E B aus den Flugzeugachsen ins ECEF-System. Eine Gravity Routine liefert die Schwere g E. Nach Addition und zwei Integrationen entstehen v E und R E. Die Conversion Routine wandelt den ECEF-Ort in Breite, Länge und Höhe um. Mit der Matrix C N E gewinnt man daraus die Geschwindigkeit v N im lokalen NED-System und daraus wiederum die Lage C N B. Eine erweiterte Rechenkette arbeitet sogar in einem Inertialraum I, der sich nicht mit der Erde dreht. Dort kommt die Erdrotationskorrektur Omega I kreuz R I hinzu. Auch dieses Bild ist nicht prüfungsrelevant.

## 22_07 — Das Gesamtsystem: die INU

Duration: 58
Visual: ins_ecef_inu

### Animation

Blockbild der Inertial Navigation Unit: Inertial references, Navigation processor, Memory, Battery, Air data computer, CDU, MSU; Ausgänge Attitude display und Autopilot references. Die Verbindungen bauen sich nacheinander auf.

### Voice-over

Zum Schluss das Gesamtsystem. Eine vollständige INS-Installation enthält eine Inertial Navigation Unit, kurz INU. Der Block Inertial references besteht aus Beschleunigungsmessern und Kreiseln. Er ist mit dem Navigation processor verbunden. Der Prozessor arbeitet mit einem Memory, an dem eine Battery hängt, und erhält Daten vom Air data computer, unter anderem die wahre Fluggeschwindigkeit. Die Control Display Unit, kurz CDU, dient zur Anzeige und Dateneingabe. Die Mode Select Unit, kurz MSU, wählt die Betriebsart. Ausgänge sind das Attitude display für die Lageanzeige und die Autopilot references. Die Fehlercharakteristik des Ganzen hängt von Sensor-Bias, Ausrichtungsfehlern, der Erddrehung und dem verwendeten geografischen Referenzmodell ab.

## 22_08 — Kontrollfrage und Rückblick

Duration: 61
Visual: ins_ecef_quiz

### Animation

Frage ECEF gegen NED, Denkpause, Gegenüberstellung in zwei Spalten; danach die Kette des Kapitels als Pfeilfolge.

### Voice-over

Die letzte Kontrollfrage des Kapitels: Wie unterscheiden sich das ECEF- und das NED-Bezugssystem? Haltet kurz an. ECEF ist erdzentriert und erdfest: Der Ursprung liegt im Erdmittelpunkt, die Achsen drehen sich mit der Erde, und die Position ist ein globaler Vektor aus X, Y und Z. NED ist ein lokales System am Ort des Flugzeugs mit Nord, Ost und Unten. Es ändert seine Richtung, wenn sich das Flugzeug über die Erde bewegt. Damit haben wir die ganze Kette des Kapitels beisammen: sechs Messgrößen, Drehmatrix, Schwerekompensation, zwei Integrationen und am Ende die Umrechnung in Breite, Länge und Höhe. Und wir wissen, warum jeder kleine Fehler mit der Zeit wächst.

## 22_09 — Nächste Folge: Luftfahrtkarten

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Breite und Länge kennen wir jetzt genau. Aber wie bringt man die gekrümmte Erde möglichst verzerrungsarm auf ein flaches Blatt Papier? Das klären die Luftfahrtkarten.
