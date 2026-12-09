# 20 · INS-Fehlerwachstum

Quelle: [TSF Kapitel 4](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/04_ins_plattform.tex) · Eigenständiges Lehrskript.

## 20_01 — Kleine Fehler, doppelt integriert

Duration: 51
Visual: ins_err_bias

### Animation

Drei kleine Diagramme untereinander: konstanter Beschleunigungsoffset, linear wachsender Geschwindigkeitsfehler mit schraffierter Dreiecksfläche, quadratisch wachsender Positionsfehler. Rechts die Formeln und „doppelte Zeit → vierfacher Fehler“.

### Voice-over

Die berechnete Position reagiert besonders empfindlich auf kleine Messabweichungen. Warum? Nehmen wir an, ein Beschleunigungsmesser hat einen konstanten Offset, englisch bias. Er misst also immer ein kleines bisschen zu viel, auch wenn das Flugzeug unbeschleunigt fliegt. Die erste Integration macht aus dem konstanten Offset einen Geschwindigkeitsfehler, der linear mit der Zeit wächst. Die zweite Integration macht daraus einen Positionsfehler, der quadratisch wächst: ein halb mal Offset mal t Quadrat. Doppelte Zeit bedeutet also einen vierfachen Positionsfehler. Ein Integrator vergisst nichts: Jeder Fehler, der einmal hineingerechnet wurde, bleibt in der Lösung.

## 20_02 — Kreiseldrift: kubisches Wachstum

Duration: 59
Visual: ins_err_drift

### Animation

Kette Drehratenoffset → Lagefehler → falsch kompensierte Schwere → Geschwindigkeitsfehler → Positionsfehler mit den Potenzen t⁰ bis t³; darunter die Kurven t² und t³ im Vergleich.

### Voice-over

Noch unangenehmer ist ein konstanter Drehratenoffset der Kreisel. Die Drehrate wird zum Winkel integriert, also wächst der Lagefehler linear mit der Zeit. Mit der falschen Lage wird die Schwerkraft falsch herausgerechnet. Ein Teil von g bleibt als scheinbare horizontale Beschleunigung übrig, und auch dieser Teil wächst linear. Jetzt folgen noch die zwei Integrationen zu Geschwindigkeit und Position. Zusammen sind das drei Integrationen, und der Positionsfehler wächst im vereinfachten Fehlermodell mit t hoch drei. Die Vorlesung fasst das so zusammen: Ein Beschleunigungsfehler wächst proportional zu t Quadrat, ein Drehratenfehler proportional zu t hoch drei. Beides gilt unter vereinfachten Annahmen, ohne die Rückführungen im System.

## 20_03 — Ein Kippfehler von hundert Mikroradiant

Duration: 59
Visual: ins_err_tilt

### Animation

Horizontale Plattform kippt um einen (stark übertriebenen) Winkel δΘ; der Schwerepfeil wird auf die gekippte Sensorachse projiziert. Rechts g sin δΘ ≈ g δΘ und das Zahlenbeispiel 100 µrad → 100 µg.

### Voice-over

In der Realität wachsen nicht alle Fehler ungebremst. Ein grundlegender Navigationsfehler ist die Schuler-Schwingung. Sie entsteht bei einem Anfangsfehler der Plattformausrichtung, einem Kippfehler. Ist die Plattform um den kleinen Winkel Delta Theta gekippt, misst der horizontale Beschleunigungsmesser einen Teil der Schwere: g mal Sinus Delta Theta, für kleine Winkel g mal Delta Theta. Das Beispiel der Vorlesung ist ein Kippfehler von hundert mal zehn hoch minus sechs Radiant, also hundert Mikroradiant. Das ergibt eine scheinbare Beschleunigung von ungefähr hundert Mikro g. Das klingt winzig. Aber das System integriert diese scheinbare Beschleunigung zu Geschwindigkeit und Position. Der Winkel in unserer Skizze ist stark übertrieben.

## 20_04 — Vierundachtzig Minuten

Duration: 56
Visual: ins_err_schuler

### Animation

Drei übereinanderliegende Zeitachsen bis 168 min mit Marken bei 42, 84, 126, 168; Lage-, Geschwindigkeits- und Positionsfehler werden gleichzeitig von links nach rechts gezeichnet. Die Periode 84 min und der Spitzenwert ≈ 0,7 NM werden markiert.

### Voice-over

Das Ergebnis zeigen drei Fehlerverläufe: Tilt and attitude error, also der Lagefehler, dann der Velocity error und der Position error. Die Zeitachse läuft über null, zweiundvierzig, vierundachtzig, hundertsechsundzwanzig und hundertachtundsechzig Minuten. Alle drei Fehler schwingen periodisch mit der Schulerperiode von etwa vierundachtzig Minuten. Sie liegen aber phasenverschoben zueinander. Der Lagefehler ist am Anfang maximal, der Geschwindigkeitsfehler hat dort seinen Nulldurchgang. Der Positionsfehler beginnt klein und erreicht nach einer halben Periode sein Maximum. Im Beispiel der Vorlesung beträgt dieser Spitzenwert ungefähr null Komma sieben Seemeilen. Danach läuft der Fehler wieder zurück. Die Amplituden in unserer Skizze sind nicht maßstabsgetreu.

## 20_05 — Warum der Fehler schwingt

Duration: 71
Visual: ins_err_loop

### Animation

Erdkreis mit Flugzeug, dessen Plattform beim Weiterfliegen nachgekippt wird (Rate v/R_E). Daneben ein Pendel mit Länge R_E. Rechts der Kreislauf Kippfehler → Beschleunigungsfehler → Geschwindigkeitsfehler → Rückdrehung, dann T = 2π√(R_E/g) ≈ 84 min und 2 R_E δΘ ≈ 0,7 NM als Ergänzung.

### Voice-over

Warum schwingt der Fehler, statt einfach zu wachsen? Beim Flug über die gekrümmte Erde muss die Plattform ständig nachgekippt werden, damit sie waagerecht bleibt. Die Nachführrate ist die Geschwindigkeit geteilt durch den Erdradius. Diese Rückführung heißt Schuler-Schleife. Ein Kippfehler erzeugt eine falsche Beschleunigung und daraus einen Geschwindigkeitsfehler. Über die Schuler-Schleife wird die Plattform dann genau gegen den Kippfehler zurückgedreht, bis sie über das Ziel hinausschießt. Das System verhält sich wie ein Pendel mit der Länge eines Erdradius. Als Ergänzung zur Mitschrift: Die Periode eines solchen Pendels ist zwei Pi mal Wurzel aus Erdradius durch g, und das ergibt rund vierundachtzig Minuten. Auch die null Komma sieben Seemeilen lassen sich überschlagen: Der größte Positionsfehler ist etwa zwei mal Erdradius mal Kippfehler, also knapp eintausenddreihundert Meter.

## 20_06 — Kreiseldrift: ein wachsender Anteil

Duration: 61
Visual: ins_err_gyro

### Animation

Positionsfehler über der Zeit: Schuler-Schwingung, die auf einer ansteigenden Rampe sitzt (schematisch). Rechts das Beispiel der Vorlesung 0,2 °/s ↔ 1 NM/h mit Hinweis „Beispielwert“.

### Voice-over

Und was passiert bei einem konstanten Drehratenoffset, also einer Kreiseldrift? Wieder betrachtet man Lage-, Geschwindigkeits- und Positionsfehler. Diesmal enthält der Ortsfehler neben dem periodischen Schuler-Anteil eine wachsende Komponente. In unserer schematischen Skizze sitzt die Schwingung deshalb auf einer Rampe, die mit der Zeit immer weiter ansteigt. Die Vorlesung nennt dazu ein konkretes Beispiel: Eine Azimut-Kreisel-Drift von null Komma zwei Grad pro Sekunde wird mit einem Positionsfehler von einer Seemeile pro Stunde in Beziehung gesetzt. Achtet auf die Einheit: Grad pro Sekunde, so steht es in der Quelle. Das ist ein Beispielwert, keine allgemeingültige Kalibrierbeziehung. Die Kernaussage bleibt: Kreiselfehler führen zu einem Positionsfehler, der mit der Flugzeit wächst.

## 20_07 — Kontrollfrage: Quadratisch und periodisch

Duration: 51
Visual: ins_err_quiz

### Animation

Zwei Fragen aus der Mitschrift, Denkpause, dann Lösung mit Dreiecksfläche ½·b t·t und Schuler-Periode 84 min.

### Voice-over

Zwei Kontrollfragen aus der Mitschrift. Erstens: Warum wächst ein konstanter Beschleunigungsfehler nach zweifacher Integration quadratisch an? Zweitens: Welche Fehlergröße führt zur Schuler-Schwingung, und welche Periodendauer nennt die Vorlesung? Haltet das Video an. Zur ersten Frage: Die erste Integration macht aus dem konstanten Fehler einen linear wachsenden Geschwindigkeitsfehler. Die Fläche unter dieser Geraden ist ein Dreieck, und dessen Fläche wächst mit t Quadrat. Nach doppelter Zeit ist der Positionsfehler also viermal so groß. Zur zweiten Frage: Ursache ist ein Anfangsfehler der Plattformausrichtung, ein Kippfehler. Die Schulerperiode beträgt etwa vierundachtzig Minuten.

## 20_08 — Nächste Folge: Plattform- und Strapdown-INS

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Mechanisch stabilisieren oder einfach festschrauben und rechnen? Nächstes Mal vergleichen wir die kardanische Plattform mit dem Strap-down-System und richten beide aus.
