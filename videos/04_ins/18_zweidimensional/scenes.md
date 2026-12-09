# 18 · Zweidimensionale Inertialnavigation

Quelle: [TSF Kapitel 4](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/04_inertialnavigation.tex) · Eigenständiges Lehrskript.

## 18_01 — Zwei Koordinatensysteme in der Ebene

Duration: 54
Visual: ins_flat_axes

### Animation

Nord- und Ostachse, darüber das Flugzeug in Draufsicht mit seinen Achsen x und y; der Azimut Ψ als Bogen von Nord zur Längsachse. Rechts: Navigation N, E · Sensorik x, y.

### Voice-over

Wir beginnen in der Ebene. Für die Navigation zählen die Richtungen Nord N und Ost E. Das Flugzeug misst aber in seinen eigenen Achsen: x zeigt zur Nase, y zum rechten Flügel. Der Winkel zwischen beiden Systemen ist der Azimut Psi. Er wird von geografisch Nord zur Flugzeuglängsachse gemessen, im Uhrzeigersinn. Wir haben also zwei Systeme: N und E für die Navigation, x und y für die Sensorik. Fliegt das Flugzeug genau nach Norden, fallen beide Systeme zusammen. In jeder anderen Richtung verteilt sich eine Beschleunigung entlang x auf eine Nord- und eine Ostkomponente.

## 18_02 — Die Drehmatrix aus zwei Projektionen

Duration: 74
Visual: ins_flat_matrix

### Animation

Pfeil a_x entlang der Längsachse wird gestrichelt auf N und E projiziert, danach a_y. Rechts entstehen die Komponentengleichungen und daraus die Matrixform; die Spalten werden den Achsen farblich zugeordnet.

### Voice-over

Wie verteilt sich eine Beschleunigung entlang x? Ihr Anteil nach Norden ist a x mal Kosinus Psi, ihr Anteil nach Osten a x mal Sinus Psi. Jetzt die y-Achse: Sie steht neunzig Grad weiter rechts. Ihr Nordanteil ist deshalb minus a y mal Sinus Psi, ihr Ostanteil plus a y mal Kosinus Psi. Addieren wir beide Beiträge, erhalten wir a N gleich Kosinus Psi mal a x minus Sinus Psi mal a y, und a E gleich Sinus Psi mal a x plus Kosinus Psi mal a y. In Matrixform steht da die Drehmatrix mit Kosinus Psi, minus Sinus Psi, Sinus Psi und Kosinus Psi. Die erste Spalte ist einfach die Richtung der x-Achse in Nord-Ost-Koordinaten, die zweite Spalte die Richtung der y-Achse. Diese Formel gehört in die Formelsammlung.

## 18_03 — Probe und laufende Aktualisierung

Duration: 63
Visual: ins_flat_check

### Animation

Das Flugzeug dreht von Nord nach Ost; der Zahlenwert von Ψ läuft mit. Bei 90° erscheint die Matrix mit 0 und ±1 und die Zuordnung a_N = −a_y, a_E = a_x.

### Voice-over

Machen wir die Probe mit einem einfachen Fall. Das Flugzeug fliegt nach Osten, Psi ist also neunzig Grad. Kosinus neunzig Grad ist null, Sinus neunzig Grad ist eins. Damit wird a N gleich minus a y und a E gleich a x. Das passt: Die Nase zeigt nach Osten, also landet jede Längsbeschleunigung im Ostkanal. Der rechte Flügel zeigt nach Süden, deshalb erscheint eine Beschleunigung nach rechts als negative Nordbeschleunigung. Im Flug ändert sich Psi aber ständig, zum Beispiel in einer Kurve. Die Matrix muss deshalb laufend mit dem aktuellen Azimut aktualisiert werden. Dieser Azimut stammt aus den Drehratensensoren. Ein Fehler im Winkel verteilt die Beschleunigungen falsch auf Nord und Ost.

## 18_04 — Von der Beschleunigung zur Position

Duration: 63
Visual: ins_flat_integrals

### Animation

Links eine Beschleunigungskurve, deren Fläche sich füllt; rechts nacheinander Δv_NE als Integral über die gedrehte Beschleunigung, v(t) und r(t) mit hervorgehobenen Anfangswerten v₀ und r₀.

### Voice-over

Jetzt kommt die Integration. Die Geschwindigkeitsänderung zwischen t eins und t zwei ist das Integral der transformierten Beschleunigung. Wichtig ist die Reihenfolge: Erst drehen, dann integrieren. Denn die Matrix steht innerhalb des Integrals und ändert sich mit der Zeit. Für die Geschwindigkeit gilt: v von t gleich v null plus das Integral der Beschleunigung. Für den Ort gilt: r von t gleich r null plus das Integral der Geschwindigkeit. Grafisch ist jedes Integral die Fläche unter der Kurve. Die Integrale liefern aber nur Änderungen. Ohne Anfangsgeschwindigkeit v null und Anfangsposition r null wissen wir nicht, wo und wie schnell wir sind. Deshalb muss ein INS vor dem Start seine Position kennen.

## 18_05 — Beschleunigung, Geschwindigkeit, Weg

Duration: 65
Visual: ins_flat_plots

### Animation

Drei übereinanderliegende Diagramme Acceleration, Velocity, Distance; ein Cursor läuft synchron durch alle drei. Positiver Puls, Pause, negativer Puls; die Geschwindigkeit ändert stufenweise ihre Steigung, der Weg wird glatt gezeichnet.

### Voice-over

Schauen wir uns drei Zeitverläufe an: Acceleration, Velocity und Distance. Oben seht ihr einen positiven Beschleunigungspuls, dann eine Pause und dann einen negativen Puls. Während des positiven Pulses steigt die Geschwindigkeit linear an. In der Pause bleibt sie konstant, das Flugzeug fliegt gleichförmig weiter. Der negative Puls bremst wieder ab. Jeder Puls ändert also die Steigung des Geschwindigkeitsverlaufs. Die Wegkurve entsteht durch eine zweite Integration und ist glatter: Erst krümmt sie sich nach oben, dann steigt sie geradlinig, am Ende flacht sie ab. Alle Kurven beginnen hier bei null, weil wir Anfangsgeschwindigkeit und Anfangsweg null gesetzt haben. Mit anderen Anfangswerten sähen die Kurven anders aus. Daran seht ihr, wie wichtig die Anfangsgrößen sind.

## 18_06 — Die Messkette im Gerät

Duration: 54
Visual: ins_flat_chain

### Animation

Blockkette Beschleunigungsmesser → Servoverstärker → Integrator 1 → Integrator 2 → Weg, Abgriff Geschwindigkeit und Rückführung; darunter der Digitalrechner: Startposition + geflogene Strecke = aktuelle Position. Ein Signalpunkt läuft durch die Kette.

### Voice-over

Wie sieht das als Gerät aus? Die praktische Messkette beginnt mit dem Accelerometer, dem Beschleunigungsmesser. Sein Signal geht auf einen Servo amplifier, einen Servoverstärker. Über die Rückführung, englisch recentering oder feedback, wird die Prüfmasse in ihre Mittellage zurückgeholt. Die dafür nötige Stellgröße ist ein Maß für die Beschleunigung. Danach folgen zwei Integratoren in Reihe. Der erste liefert die Geschwindigkeit, englisch Velocity, der zweite den Weg, Distance. Ein Digital computer verknüpft schließlich die Starting position mit der Distance flown zur Present position: Startposition plus geflogene Strecke ergibt die aktuelle Position. Das Bild ist ein vereinfachtes Funktionsschema.

## 18_07 — Kontrollfrage: Flug nach Süden

Duration: 59
Visual: ins_flat_quiz

### Animation

Aufgabe mit Ψ = 180° und a_y = 0, Denkpause, dann Einsetzen in die Drehmatrix und Hinweis auf die Anfangswerte.

### Voice-over

Eine Kontrollfrage. Das Flugzeug fliegt mit Psi gleich hundertachtzig Grad, also nach Süden. Die Sensoren messen nur eine positive Beschleunigung entlang x, a y ist null. Welche Nord- und Ostbeschleunigung liefert die Drehmatrix? Und was fehlt noch, um daraus die Position zu berechnen? Haltet das Video an. Die Lösung: Kosinus hundertachtzig Grad ist minus eins, Sinus hundertachtzig Grad ist null. Damit ist a N gleich minus a x und a E gleich null. Das Flugzeug beschleunigt also nach Süden, wie erwartet. Für die Position fehlen die Anfangswerte: die Anfangsgeschwindigkeit v null und die Anfangsposition r null. Ohne sie liefern die beiden Integrationen nur Änderungen.

## 18_08 — Nächste Folge: Body nach NED

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Ein Flugzeug fliegt nicht flach: Es rollt, nickt und giert. Nächstes Mal wird aus unserer Zwei-mal-zwei-Matrix die vollständige dreidimensionale Drehmatrix.
