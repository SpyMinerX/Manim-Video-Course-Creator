# 25 · Winddreieck

Quelle: [TSF Kapitel 5](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/05_flugnavigation.tex) · Eigenständiges Lehrskript.

## 25_01 — Die Nase zeigt nicht die Spur

Duration: 81
Visual: e25_drift

### Animation

Draufsicht, Norden oben: geplante Kurslinie nach Osten gestrichelt; Windpfeile aus 060°; das Flugzeug hält die Nase auf 090°, wird aber nach rechts versetzt; seine Spur (grün) und der Driftwinkel DA ≈ 9° erscheinen.

### Voice-over

Stellt euch vor, ihr wollt genau nach Osten fliegen, rechtweisender Kurs null neunzig Grad, und haltet die Nase stur auf null neunzig. Ohne Wind wäre das richtig: Längsachse und Kurs über Grund stimmen dann überein. Nun weht aber Wind aus sechzig Grad, also schräg von vorne links. Das Flugzeug bewegt sich relativ zur Luft, und die Luft selbst bewegt sich relativ zum Boden. Die Luftmasse nimmt das Flugzeug also mit. Die Spur über Grund dreht nach rechts weg, obwohl die Nase weiter nach Osten zeigt. Heading und Track unterscheiden sich. Die tatsächlich auftretende Abweichung zwischen Heading und Track heißt Driftwinkel, abgekürzt D A. In unserem Beispiel, das wir in dieser Folge noch durchrechnen, sind es etwa neun Grad. Nach einer Stunde Flug läge das Flugzeug fünfzehn Seemeilen südlich der geplanten Kurslinie. Deshalb rechnet man den Wind schon vor dem Flug ein.

## 25_02 — Das Winddreieck

Duration: 81
Visual: e25_triangle

### Animation

Vom Abflugpunkt aus der TAS-Vektor (blau) in Richtung 090°, an seiner Spitze der Windvektor (gelb) in Richtung 240°, dann der Vektor über Grund (grün) vom Start zur Spitze; kleine Windrose „aus 060°, weht nach 240°“.

### Voice-over

Die Erklärung ist eine Vektoraddition. Das Flugzeug hat gegenüber der Luft seine wahre Eigengeschwindigkeit, T A S, in Richtung seines Headings. Die Luft bewegt sich mit dem Windvektor gegenüber dem Boden. Die Geschwindigkeit über Grund ist die Summe beider Vektoren: v G S gleich v T A S plus v Wind. Wir zeichnen zuerst den T A S-Vektor vom Abflugpunkt aus, hängen den Windvektor an seine Spitze und verbinden den Abflugpunkt mit der Spitze des Windvektors. Das ist der Vektor über Grund: Seine Richtung ist der Track, seine Länge die Groundspeed. Achtung bei der Windrichtung: W D gibt an, aus welcher Richtung der Wind kommt. Wind aus sechzig Grad weht also in Richtung zweihundertvierzig Grad. Der Windpfeil im Dreieck zeigt deshalb von der angegebenen Windrichtung weg. Die Windgeschwindigkeit nennen wir W S. Die Zeichnung ist maßstäblich: hundertzwanzig Knoten Eigengeschwindigkeit, dreißig Knoten Wind.

## 25_03 — Vorhaltewinkel und Driftwinkel

Duration: 80
Visual: e25_wca

### Animation

Das Dreieck aus 25_02: der TAS-Vektor dreht um den Startpunkt nach links, der Windvektor wandert mit, bis der Grundvektor genau auf der gestrichelten Kurslinie liegt; Bogen WCA; TAS-Länge bleibt gleich.

### Voice-over

Wenn wir wissen, wie der Wind versetzt, können wir vorhalten. Wir drehen die Nase so weit in den Wind, dass die Summe aus T A S und Wind genau auf dem gewünschten Kurs liegt. Die Abweichung der Steuerkursrichtung vom gewünschten Kurs über Grund heißt Wind Correction Angle, kurz W C A, auf Deutsch Vorhaltewinkel. Im Dreieck ändert sich dadurch nur die Richtung des T A S-Vektors. Seine Länge bleibt gleich, denn die Eigengeschwindigkeit gegenüber der Luft ändert sich nicht. Auch der Windvektor bleibt unverändert, er wandert nur mit. Der Driftwinkel bezeichnet dagegen die tatsächlich auftretende Abweichung zwischen Heading und Track. Fliegt ihr richtig vorgehalten, liegt der Track auf dem gewünschten Kurs, und Driftwinkel und Vorhaltewinkel sind gleich groß. Ohne Vorhalt liegt der Track daneben, und der Driftwinkel zeigt, wie weit. Beachtet auch: Der grüne Grundvektor ist kürzer geworden als vorher.

## 25_04 — Die Querkomponente h

Duration: 94
Visual: e25_crosswind

### Animation

Kurslinie rwK als Bezugsachse nach rechts; Windvektor nach 240° wird in einen Längsanteil (gegen die Flugrichtung) und einen Queranteil h (nach rechts der Kurslinie, hier nach Süden) zerlegt; Winkel WD − rwK − 180° markiert; Formel und Beispielwert.

### Voice-over

Jetzt rechnen wir. Wir legen die gewünschte Kurslinie, den rechtweisenden Kurs r w K, als Bezugsachse fest. Den Wind zerlegen wir in einen Anteil quer zur Kurslinie und einen Anteil längs der Kurslinie. Der Wind kommt aus W D, er weht also in Richtung W D plus hundertachtzig Grad. Der Winkel zwischen der Windbewegung und der Kurslinie ist damit W D minus r w K minus hundertachtzig Grad. Ob wir hundertachtzig Grad addieren oder abziehen, ist für Sinus und Kosinus gleichgültig. Die Querkomponente ist der Anteil senkrecht zur Kurslinie: h gleich W S mal Sinus von W D minus r w K minus hundertachtzig Grad. Ist h positiv, drückt der Wind das Flugzeug nach rechts von der Kurslinie, ist h negativ, nach links. Für unser Beispiel mit Wind aus sechzig Grad, dreißig Knoten, und Kurs neunzig Grad ergibt sich der Winkel minus zweihundertzehn Grad. Dessen Sinus ist plus ein halb. Also ist h gleich fünfzehn Knoten, und der Wind drückt nach rechts, hier nach Süden.

## 25_05 — Der Vorhaltewinkel aus dem Dreieck

Duration: 97
Visual: e25_wca_formula

### Animation

Rechtwinkliges Dreieck aus TAS-Vektor (Hypotenuse), Längsanteil a auf der Kurslinie und Queranteil h; Bogen WCA am Startpunkt; Formeln sin WCA = h/TAS, WCA = arcsin(h/TAS), Steuerkurs = rwK − WCA, Bedingung |h| ≤ TAS.

### Voice-over

Damit das Flugzeug auf der Kurslinie bleibt, muss die Querkomponente der Eigengeschwindigkeit die Querkomponente des Windes genau ausgleichen. Im rechtwinkligen Dreieck aus T A S-Vektor und Kurslinie ist T A S die Hypotenuse und h die Gegenkathete zum Vorhaltewinkel. Deshalb gilt: Sinus W C A gleich h durch T A S, also W C A gleich Arkussinus von h durch T A S. Der Richtungssinn ergibt sich aus dem Vorzeichen von h. Drückt der Wind nach rechts, h ist also positiv, dann halten wir nach links vor: Der Steuerkurs ist r w K minus W C A. Bei negativem h wird W C A negativ, und der Steuerkurs liegt rechts vom Kurs. Voraussetzung ist, dass der Betrag von h höchstens so groß ist wie T A S. Sonst kann das Flugzeug den Querwind nicht mehr ausgleichen, und der Arkussinus ist nicht definiert. Im Beispiel: Arkussinus von fünfzehn durch hundertzwanzig, das sind etwa sieben Komma zwei Grad. Der Steuerkurs beträgt neunzig minus sieben Komma zwei, also etwa zweiundachtzig Komma acht Grad.

## 25_06 — Die Groundspeed aus a und b

Duration: 91
Visual: e25_groundspeed

### Animation

Vollständiges Dreieck mit Kurslinie: Längsanteil a der TAS (blau) und Längsanteil b des Windes (gelb, rückwärts) als Klammern auf der Kurslinie; GS = a − b als grüne Klammer; Formeln mit Pythagoras; Quellenhinweis zur vertauschten Radikandenfolge auf der Folie.

### Voice-over

Bleibt die Frage: Wie schnell kommen wir voran? Dazu brauchen wir die Anteile längs der Kurslinie. Für den Wind ist das b gleich Wurzel aus W S Quadrat minus h Quadrat, der Anteil des Windes längs des Flugwegs. Für das Flugzeug ist es a gleich Wurzel aus T A S Quadrat minus h Quadrat, die Komponente der Eigengeschwindigkeit in Richtung des gewünschten Tracks. Beide Formeln sind der Satz des Pythagoras in den zwei rechtwinkligen Dreiecken, die sich die Querkomponente h teilen. Die Groundspeed ist die vorzeichenrichtige Summe aus a und b: Bei Rückenwindanteil addiert ihr b, bei Gegenwindanteil zieht ihr b ab. Ein Hinweis zur Quelle: Die Folienskizze schreibt für a die vertauschte Reihenfolge, Wurzel aus h Quadrat minus T A S Quadrat. Für den üblichen Fall, dass h kleiner als T A S ist, ergäbe das keine reelle Komponente. Geometrisch konsistent ist T A S Quadrat minus h Quadrat. Die Zeichnung dient so auch als Kontrolle der Rechnung.

## 25_07 — Rechenbeispiel komplett

Duration: 87
Visual: e25_example

### Animation

Maßstäbliches Winddreieck mit Zahlen; rechts die fünf Rechenschritte h, WCA, Steuerkurs, a und b, GS; zum Schluss der Vergleich ohne Vorhalt: DA ≈ 9°, 15 NM Versatz nach einer Stunde.

### Voice-over

Jetzt rechnen wir das Beispiel in einem Zug durch. Gegeben sind: wahre Eigengeschwindigkeit hundertzwanzig Knoten, gewünschter rechtweisender Kurs null neunzig Grad, Wind aus null sechzig Grad mit dreißig Knoten. Das sind frei gewählte Übungswerte. Erstens die Querkomponente: h gleich dreißig mal Sinus von minus zweihundertzehn Grad gleich plus fünfzehn Knoten; der Wind drückt nach rechts. Zweitens der Vorhaltewinkel: Arkussinus von fünfzehn durch hundertzwanzig, etwa sieben Komma zwei Grad. Drittens der Steuerkurs: neunzig minus sieben Komma zwei, rund zweiundachtzig Komma acht Grad. Viertens die Längsanteile: b gleich Wurzel aus neunhundert minus zweihundertfünfundzwanzig, etwa sechsundzwanzig Knoten, und a gleich Wurzel aus vierzehntausendvierhundert minus zweihundertfünfundzwanzig, etwa hundertneunzehn Komma eins Knoten. Der Wind kommt schräg von vorne, b ist also ein Gegenwindanteil. Fünftens die Groundspeed: hundertneunzehn Komma eins minus sechsundzwanzig, etwa dreiundneunzig Knoten. Zum Vergleich: Ohne Vorhalt hätte der Driftwinkel etwa neun Grad betragen, und wir wären nach einer Stunde fünfzehn Seemeilen südlich der Kurslinie gewesen.

## 25_08 — Kontrollfrage: reiner Seitenwind

Duration: 77
Visual: e25_quiz

### Animation

Winddreieck für Kurs Nord mit Westwind: TAS-Vektor nach links vorgehalten, Wind nach Osten, Grundvektor genau nach Norden und kürzer als TAS; rechts Aufgabe, Pause, Lösung.

### Voice-over

Eure Aufgabe: T A S hundert Knoten, gewünschter Kurs dreihundertsechzig Grad, also genau Nord, Wind aus zweihundertsiebzig Grad, also aus Westen, mit zwanzig Knoten. Berechnet Vorhaltewinkel, Steuerkurs und Groundspeed. Haltet das Video an. Der Winkel im Sinus ist zweihundertsiebzig minus dreihundertsechzig minus hundertachtzig, also minus zweihundertsiebzig Grad. Dessen Sinus ist plus eins. Damit ist h gleich plus zwanzig Knoten; der Wind drückt nach rechts, also nach Osten. Der Vorhaltewinkel ist Arkussinus von null Komma zwei, etwa elf Komma fünf Grad. Der Steuerkurs ist dreihundertsechzig minus elf Komma fünf, also etwa dreihundertachtundvierzig Komma fünf Grad. Der Wind hat keinen Längsanteil, b ist null. Die Groundspeed ist deshalb a gleich Wurzel aus zehntausend minus vierhundert, etwa achtundneunzig Knoten. Bemerkenswert: Auch reiner Seitenwind kostet Geschwindigkeit über Grund, weil ein Teil der Eigengeschwindigkeit für den Vorhalt gebraucht wird.

## 25_09 — Nächste Folge: Flugplanung

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Karte, Kurskette und Winddreieck sind bereit: In der nächsten Folge planen wir damit einen kompletten Flug von Nürnberg nach Hof, samt Flugzeit.
