# 19 · Body nach NED

Quelle: [TSF Kapitel 4](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/04_inertialnavigation.tex) · Eigenständiges Lehrskript.

## 19_01 — Drei Winkel und das NED-System

Duration: 53
Visual: ins_ned_angles

### Animation

Feststehendes NED-Achsenkreuz (N, E, D) und ein Flugzeugmodell mit Körperachsen. Das Modell giert, nickt und rollt nacheinander; die Körperachsen drehen mit, NED bleibt stehen. Rechts ψ, θ, φ.

### Voice-over

Im Raum beschreiben drei Winkel die Lage eines Flugzeugs. Psi ist das Heading oder der Azimut, die Gierbewegung. Theta ist der Pitch, die Nickbewegung. Phi ist der Roll, die Rollbewegung. Als globalen Navigationsbezug verwenden wir NED: North, East, Down. Die erste Achse zeigt nach Norden, die zweite nach Osten und die dritte nach unten, genauso rechtshändig wie die Körperachsen aus Kapitel eins. Die körperfesten Achsen rotieren mit dem Luftfahrzeug, das NED-System bleibt am Ort ausgerichtet. Die Sensoren eines fest eingebauten INS messen in Körperachsen. Wir brauchen also eine Umrechnung von Body nach NED.

## 19_02 — Drei Drehungen nacheinander

Duration: 65
Visual: ins_ned_order

### Animation

Oben die Formel R^N_B = R_z(ψ)R_y(θ)R_x(φ) mit Hinweis auf Ausgangs- und Zielsystem. Darunter zwei Modelle: links erst 90° Gieren, dann 45° Nicken; rechts umgekehrt. Die Nasenpfeile enden in verschiedenen Richtungen.

### Voice-over

Die vollständige Transformation setzt sich aus drei Elementardrehungen zusammen: R N B gleich R z von Psi mal R y von Theta mal R x von Phi. Zur Schreibweise: Der untere Index B gibt das Ausgangssystem an, der obere Index N das Zielsystem. Die Matrix bringt also Vektoren aus Flugzeugkoordinaten in Navigationskoordinaten. Die drei Matrizen werden in der Reihenfolge Gieren, Nicken, Rollen miteinander multipliziert. Ist die Reihenfolge egal? Nein, denn Matrizenmultiplikation ist im Allgemeinen nicht kommutativ. Links drehen wir unser Modell erst um neunzig Grad Gieren und dann um fünfundvierzig Grad Nicken, rechts in umgekehrter Reihenfolge. Am Ende zeigt die Nase in zwei verschiedene Richtungen. Wer die Reihenfolge vertauscht, berechnet eine andere Lage.

## 19_03 — Die ausmultiplizierte Matrix

Duration: 74
Visual: ins_ned_dcm

### Animation

Die vollständige Drehmatrix mit Kurzschreibweise c und s; die erste Spalte wird als Richtung der Längsachse markiert. Danach werden θ = φ = 0 eingesetzt, die Matrix vereinfacht sich und der 2×2-Block links oben leuchtet auf.

### Voice-over

Multipliziert man die drei Matrizen aus, entsteht die Drehmatrix aus der Formelsammlung. Kosinus und Sinus kürzen wir mit c und s ab, c Psi heißt also Kosinus Psi. Das sieht kompliziert aus, aber wir können die Matrix lesen. Die erste Spalte ist die Richtung der Flugzeuglängsachse im NED-System: c Psi mal c Theta nach Norden, s Psi mal c Theta nach Osten und minus s Theta nach unten. Bei positivem Nickwinkel zeigt die Nase nach oben, deshalb das Minuszeichen in der Down-Komponente. Zweite Probe: Setzen wir Theta und Phi gleich null. Dann steht links oben genau unsere zweidimensionale Drehmatrix aus der letzten Folge, und die Down-Achse bleibt unverändert. Die dreidimensionale Matrix enthält den ebenen Fall also als Sonderfall. Die Vorlesung empfiehlt, diese Matrix und ihre Transponierte gut zu kennen.

## 19_04 — Zurück: NED nach Body

Duration: 65
Visual: ins_ned_transpose

### Animation

Eine 3×3-Matrix mit farbigen Spalten wird an der Hauptdiagonale gespiegelt: Spalten werden zu Zeilen. Darunter R^B_N = (R^N_B)^T und die umgekehrte Reihenfolge der Elementardrehungen.

### Voice-over

Oft brauchen wir die umgekehrte Richtung: Ein Vektor ist in NED bekannt, und wir wollen wissen, wie er in Flugzeugachsen aussieht. Dafür bräuchten wir die inverse Matrix. Bei einer Drehmatrix ist das besonders einfach. Sie ist orthogonal: Ihre Spalten sind Einheitsvektoren, die senkrecht aufeinander stehen. Deshalb ist die Inverse gleich der Transponierten. Wir spiegeln die Matrix an ihrer Hauptdiagonale, Zeilen werden zu Spalten. Es gilt R B N gleich R N B transponiert. Ausgeschrieben dreht sich dabei auch die Reihenfolge der Elementardrehungen um: R x von Phi transponiert mal R y von Theta transponiert mal R z von Psi transponiert. Anschaulich machen wir die Drehungen rückwärts rückgängig, zuerst das Rollen, zuletzt das Gieren.

## 19_05 — Die Schwerkraft in Flugzeugachsen

Duration: 77
Visual: ins_ned_gravity

### Animation

Seitenansicht: Flugzeug nickt mit der Nase nach oben, der Gewichtskraftpfeil bleibt senkrecht und wird in eine x- und eine z-Komponente zerlegt. Rechts G_N = (0, 0, mg)^T und das Ergebnis G_B; ψ wird durchgestrichen.

### Voice-over

Ein wichtiges Beispiel ist die Gewichtskraft. Im NED-System zeigt sie einfach nach unten: G N gleich null, null, m g. Mit der Rücktransformation erhalten wir die Gewichtskraft in Flugzeugachsen. Da G N nur eine Down-Komponente hat, brauchen wir nur die dritte Spalte von R B N, also die dritte Zeile von R N B: minus s Theta, c Theta mal s Phi und c Theta mal c Phi. Mal m g ergibt das G B. Der Azimut Psi fällt heraus. Das ist anschaulich klar: Dreht sich das Flugzeug nur um die Hochachse, ändert sich nichts an seiner Lage zur Schwerkraft. Bei positivem Nickwinkel zeigt die Nase nach oben, und die Schwerkraft bekommt eine negative x-Komponente, sie zieht nach hinten. Beim Rollen wandert ein Anteil auf die y-Achse. Genau diese Anteile messen die Beschleunigungsmesser mit.

## 19_06 — Kontrollfrage: Waagerechter Flug mit Querneigung

Duration: 67
Visual: ins_ned_quiz

### Animation

Frontansicht eines um 30° gerollten Flugzeugs mit Schwerkraftzerlegung auf y und z; rechts Fragen, Denkpause und Lösung ½ mg und ≈ 0,87 mg.

### Voice-over

Zwei Kontrollfragen. Erstens: Welche Drehwinkel treten in der NED-Transformationsmatrix auf, und in welcher Reihenfolge werden die Matrizen multipliziert? Zweitens: Das Flugzeug fliegt ohne Nickwinkel mit dreißig Grad Rollwinkel. Wie verteilt sich die Gewichtskraft auf die Flugzeugachsen? Haltet das Video an. Die Lösung: Es sind Gieren Psi, Nicken Theta und Rollen Phi, multipliziert in der Reihenfolge R z, R y, R x. Für die zweite Frage setzen wir Theta gleich null in G B ein. Die x-Komponente verschwindet. Die y-Komponente ist m g mal Sinus dreißig Grad, also ein halb m g. Die z-Komponente ist m g mal Kosinus dreißig Grad, ungefähr null Komma acht sieben m g. Der Betrag bleibt m g, nur die Aufteilung ändert sich.

## 19_07 — Nächste Folge: INS-Fehlerwachstum

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Ein winziger Sensorfehler, zweimal integriert: Warum läuft die berechnete Position davon, und warum schwingt sie mit vierundachtzig Minuten Periode?
