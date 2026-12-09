# 17 · Sechs Messgrößen eines INS

Quelle: [TSF Kapitel 4](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/04_inertialnavigation.tex) · Eigenständiges Lehrskript.

## 17_01 — Navigation mit sechs Sensoren

Duration: 58
Visual: ins_mess_six

### Animation

Projiziertes rechtwinkliges Achsenkreuz; drei Beschleunigungspfeile a_x, a_y, a_z wachsen nacheinander, danach drei Drehpfeile ω_x, ω_y, ω_z; rechts die Vektoren a_B und ω_B.

### Voice-over

Ein inertiales Navigationssystem, kurz INS, bestimmt Lage, Geschwindigkeit und Position allein aus Messungen an Bord. Es braucht dafür weder eine Funkstation noch einen Satelliten. Stattdessen misst es sechs Größen: die Beschleunigungen a x, a y und a z entlang dreier rechtwinkliger Achsen und die Winkelgeschwindigkeiten Omega x, Omega y und Omega z um dieselben Achsen. Wir fassen sie zu zwei Vektoren zusammen, dem Beschleunigungsvektor a B und dem Drehratenvektor Omega B. Der Index B steht für Body, also für die flugzeugfesten Achsen. Drei Messgrößen für die Verschiebung, drei für die Drehung: Das passt genau zu den sechs Freiheitsgraden aus Kapitel eins.

## 17_02 — Wer misst was?

Duration: 54
Visual: ins_mess_roles

### Animation

Zwei Signalwege als Blockkette: Drehraten über einen Integrator zur Lage; Beschleunigungen über die Lagekorrektur und zwei Integratoren zu Geschwindigkeit und Position. Der Lage-Ausgang speist sichtbar die Umrechnung.

### Voice-over

Die beiden Sensorgruppen haben unterschiedliche Aufgaben. Die Drehratensensoren, also die Kreisel oder Gyros, liefern die Lageänderung. Integriert man die Drehrate über die Zeit, erhält man den Lagewinkel, genau wie beim Rollbeispiel aus Kapitel eins. Die Beschleunigungsmesser liefern dagegen die Änderung der Geschwindigkeit. Hier steckt der entscheidende Punkt: Die Beschleunigungen werden in Flugzeugachsen gemessen. Bevor wir sie integrieren, müssen wir sie orientierungsrichtig verarbeiten, also mit der aktuellen Lage in ein Navigationssystem umrechnen. Erst danach liefert die erste Integration die Geschwindigkeit und die zweite die Position. Ohne Lage keine Navigation: Deshalb braucht das INS beide Sensorgruppen.

## 17_03 — Kraft auf eine Prüfmasse

Duration: 63
Visual: ins_mess_force

### Animation

Gehäuse mit Prüfmasse an einer Feder, Messachse nach unten. Fall 1 Stand: Feder gedehnt, Kraftpfeil. Fall 2 freier Fall: Gehäuse fällt, Feder entspannt. Rechts die Formel f = m(a − g) und beide Grenzfälle.

### Voice-over

Wie misst man eine Beschleunigung? Die Grundlage ist eine träge Prüfmasse. Die Vorlesung beschreibt die gemessene Kraft mit f gleich m mal Klammer a minus g. Dabei ist a die Beschleunigung in Richtung der Messachse und g die zugehörige Komponente der Erdbeschleunigung. Probieren wir zwei Grenzfälle mit einer senkrecht nach unten zeigenden Messachse. Steht das Flugzeug am Boden, ist a gleich null. Dann bleibt f gleich minus m g: Der Sensor zeigt eine Kraft an, obwohl sich nichts bewegt. Im freien Fall ist a gleich g, und die Kraft verschwindet. Der Sensor allein kann Schwere und Beschleunigung also nicht unterscheiden. Darum muss die Navigation die Schwere orientierungsrichtig aus den Sensorsignalen herausrechnen.

## 17_04 — Der Feder-Masse-Sensor

Duration: 59
Visual: ins_mess_spring

### Animation

Drei Gehäuse nebeneinander: Ruhelage, Gehäuse beschleunigt nach rechts, Gehäuse beschleunigt nach links. Die Gehäuse ruckeln in Pfeilrichtung, die Prüfmasse verschiebt sich relativ zur gestrichelten Ruhelage in die Gegenrichtung.

### Voice-over

Ein einfaches Funktionsmodell ist der Feder-Masse-Sensor. Eine Prüfmasse sitzt zwischen zwei Federn in einem Gehäuse, englisch housing. Ohne Beschleunigung steht sie in ihrer Ruhelage, dem datum, hier gestrichelt markiert. Beschleunigt das Gehäuse nach rechts, bleibt die träge Masse zunächst zurück. Relativ zum Gehäuse verschiebt sie sich nach links, bis die Federkräfte sie mitziehen. Beschleunigt das Gehäuse nach links, wandert die Masse relativ nach rechts. Ausgewertet wird also nicht die absolute Position der Masse, sondern ihre relative Auslenkung gegenüber der Ruhelage. Je größer die Beschleunigung, desto größer die Auslenkung. Und das Signal hat eine Richtung: Ein solcher Sensor misst nur entlang seiner eigenen Achse.

## 17_05 — Zwei Sensoren auf einer Nord-Ost-Plattform

Duration: 59
Visual: ins_mess_platform

### Animation

Draufsicht: Flugzeug mit stabilisierter Plattform, darauf N-S- und W-E-Beschleunigungsmesser, Plattformachsen nach True North. Das Flugzeug dreht sich, die Plattform bleibt ausgerichtet. Danach wird die Plattform schräg gestellt: Der Nordsensor sieht einen Teil der Ostbeschleunigung.

### Voice-over

Für die Navigation in der Ebene braucht man zwei solche Sensoren, rechtwinklig zueinander montiert. Die Vorlesung nennt sie N-S accelerometer und W-E accelerometer. Der eine misst nur Beschleunigungen in Nord-Süd-Richtung, der andere nur in West-Ost-Richtung. Damit das stimmt, sitzen beide auf einer stabilisierten Messplattform, die ihre Achsen an True North, also an geografisch Nord, ausrichtet. Dreht das Flugzeug, bleibt die Plattform ausgerichtet. Was passiert, wenn die Ausrichtung nicht stimmt? Dann misst der Nordsensor einen Teil der Ostbeschleunigung mit, und umgekehrt. Dieser Fehler landet direkt in Geschwindigkeit und Position. Das Bild zeigt also zweierlei: die Richtungsempfindlichkeit der Sensoren und warum die Plattformausrichtung so wichtig ist.

## 17_06 — Kontrollfrage: Was misst der Sensor im Stand?

Duration: 67
Visual: ins_mess_quiz

### Animation

Zwei Fragen, Denkpause, dann schrittweise Lösung mit f = m(0 − g) = −mg und dem Hinweis auf die Schwerekompensation.

### Voice-over

Zeit für eine Kontrollfrage. Erstens: Welche sechs Sensorgrößen benötigt ein INS? Zweitens: Ein Beschleunigungsmesser mit senkrecht nach unten zeigender Messachse steht ruhig auf dem Vorfeld. Zeigt er null an? Haltet das Video kurz an. Die Lösung: Das INS braucht die drei Beschleunigungen a x, a y und a z und die drei Drehraten Omega x, Omega y und Omega z. Und nein, der ruhende Sensor zeigt nicht null. Mit a gleich null liefert f gleich m mal Klammer a minus g den Wert minus m g. Er misst also die Schwere mit. Diese Schwere muss die Navigationsrechnung kennen und herausrechnen. Sonst würde das System eine Beschleunigung nach oben integrieren und das stehende Flugzeug langsam in den Himmel rechnen.

## 17_07 — Nächste Folge: Zweidimensionale Inertialnavigation

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Wie wird aus Beschleunigungen in Flugzeugachsen eine Position auf der Karte? Mit einer Drehmatrix und zwei Integrationen rechnen wir das nächste Mal selbst nach.
