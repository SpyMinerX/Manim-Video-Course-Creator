# 03 · Vom analogen Cockpit zum Glascockpit

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 03_01 — Das Six Pack

Duration: 46
Visual: sixpack

### Animation

Sechs vereinfachte Rundinstrumente in 2×3-Layout aufbauen; Bezeichnungen einblenden.

### Voice-over

Im klassischen Cockpit sind die primären Fluginstrumente häufig als Six Pack angeordnet. Oben links steht der Fahrtmesser, in der Mitte der Kreiselhorizont und rechts der Höhenmesser. Unten folgen Wendezeiger, Kurskreisel und Variometer. Diese Instrumente beantworten sechs unterschiedliche Fragen: Fahrt, Fluglage, Höhe, Drehbewegung, Richtung und vertikale Geschwindigkeit. Der Magnetkompass ist ein eigenes Instrument. Ein Radio Magnetic Indicator verbindet Richtungs- mit Funknavigationsinformationen. Die Darstellung hier ist schematisch und keine kalibrierte Cockpitanzeige.

## 03_02 — Das Glascockpit

Duration: 38
Visual: glass

### Animation

Rundinstrumente abstrahieren zu drei Displayflächen PFD, ND, ECAM; Sensor → Rechner → Anzeige.

### Voice-over

In modernen Cockpits werden viele dieser Informationen auf integrierten Displays dargestellt. Das Primary Flight Display, kurz PFD, bündelt zentrale Flugführungsinformationen. Das Navigation Display, ND, zeigt die räumliche Navigationssituation. Beim Airbus heißt das System zur zentralen Überwachung von Flugzeugsystemen ECAM. Andere Hersteller nutzen andere Systeme und Bezeichnungen. Die physikalische Messaufgabe verschwindet durch die Digitalisierung nicht: Sensoren erfassen Größen, Rechner werten sie aus, und Displays stellen die Ergebnisse dar.


## 03_03 — Welche Frage beantwortet welches Instrument?

Duration: 66
Visual: instrument_questions

### Animation

Drei Paare von Fragen und Instrumenten mit schematischen Symbolen, Höhe vs. Vertikalrate, Lage vs. Drehung, Fahrt vs. Kurs.

### Voice-over

Die sechs klassischen Instrumente sind keine sechs beliebigen Anzeigen. Sie bilden verschiedene Aspekte des Flugzustands ab. Ein Höhenmesser beantwortet die Frage, auf welcher barometrisch bestimmten Höhe wir uns befinden. Das Variometer dagegen zeigt, wie schnell sich die Höhe verändert. Ein Flugzeug kann sich beispielsweise in konstanter Höhe befinden, während es gleichzeitig stark geneigt ist. Der Kreiselhorizont beschreibt die Fluglage gegenüber dem Horizont. Der Wendezeiger informiert über eine Drehbewegung, nicht unmittelbar über die Querneigung. Der Fahrtmesser gibt eine Luftgeschwindigkeitsinformation, der Kurskreisel eine Richtungsinformation. Die Anzeigen sind deshalb nicht untereinander austauschbar. Versucht für jedes Instrument einen Satz zu formulieren, der mit der Frage beginnt: Welche physikalische Größe wird hier eigentlich bestimmt? Diese Denkweise ist die Grundlage für die nächsten Kapitel über Druckmessung und Kreisel.

## 03_04 — Vom Sensor bis zum Display

Duration: 72
Visual: sensor_chain

### Animation

Messkette mit Druckanschlüssen, Sensor, Rechner und Anzeige; Messfehler an Sensoreingang markieren.

### Voice-over

Schauen wir auf die Architektur moderner Avionik. Außen am Flugzeug kann ein Druckanschluss eine physikalische Größe zugänglich machen. Ein Sensor wandelt diese beispielsweise in ein elektrisches Signal um. Der Rechner verarbeitet das Signal, berücksichtigt eine Kalibrierung und berechnet daraus eine Anzeigegröße. Erst dann erscheint die Information auf dem Bildschirm. Man muss also zwischen der ursprünglich gemessenen Größe und dem angezeigten Ergebnis unterscheiden. Ein Fahrtmesser misst beispielsweise nicht einfach direkt eine Strecke pro Zeit. Bei einem klassischen Pitot-Statik-System wird eine Druckdifferenz ausgewertet. Für die Umrechnung ist ein physikalisches Modell erforderlich. Wenn das Eingangssignal falsch ist oder eine Modellannahme nicht zutrifft, kann die Anzeige trotz eines funktionierenden Bildschirms fehlerhaft sein. Das ist der Grund, weshalb wir in dieser Vorlesung nicht nur die Anzeigen betrachten, sondern auch die Messprinzipien und ihre Fehlerquellen.

## 03_05 — Ein schematisches Primary Flight Display

Duration: 74
Visual: pfd_demo

### Animation

Künstlicher Horizont, Fahrtband, Höhenband und Kursband; Horizont neigt sich; getrennte Angaben markieren.

### Voice-over

Ein Primary Flight Display führt mehrere Informationen an einem Ort zusammen. In unserem schematischen Beispiel steht in der Mitte die Fluglage: ein künstlicher Horizont mit Himmel und Boden. Auf der linken Seite befindet sich ein Geschwindigkeitsband, rechts ein Höhenband und unten eine Richtungsanzeige. Die genaue Darstellung hängt vom Flugzeug und seiner Avionik ab. Neigt sich das Flugzeug gegenüber dem Horizont, verändert sich die Lage der Horizontdarstellung relativ zum Flugzeugsymbol. Die Zahlen an den Bändern beziehen sich hingegen auf andere Messgrößen. Eine Drehung führt also nicht automatisch zu einer Änderung aller Werte. Daneben zeigt ein Navigation Display typischerweise die räumliche Navigationssituation, während ein System wie ECAM Informationen über Flugzeugsysteme und Meldungen bereitstellt. Unser Display ist absichtlich nicht maßstabsgerecht und stellt keine echte Bedienoberfläche dar. Es soll nur die Informationsstruktur erklären.

## 03_06 — Fehler erkennen: Instrumente vergleichen

Duration: 78
Visual: instrument_quiz

### Animation

Beispiel Höhe 3000 ft konstant, Variometer 0, Fluglage geneigt, Fahrt 100 kt; Frage und Auflösung.

### Voice-over

Zum Abschluss betrachten wir vier gleichzeitig angezeigte Werte. Die Höhe beträgt konstant dreitausend Fuß, das Variometer zeigt null, die Fahrt beträgt hundert Knoten und der Kreiselhorizont zeigt eine Querneigung. Widersprechen sich diese Anzeigen? Überlegt kurz, bevor ihr weiterhört. Nein, das ist im Grundsatz möglich: Ein Flugzeug kann in einer Kurve seine Höhe und seine Geschwindigkeit beibehalten. Die Querneigung ist eine Lagegröße; die Höhe und ihre zeitliche Änderung gehören zu einer anderen Messaufgabe. Aus den hier angegebenen Werten lässt sich allerdings nicht die vollständige Bewegung bestimmen. Dafür fehlen beispielsweise Informationen über Kursänderung, Wind und weitere Geschwindigkeitskomponenten. In der Praxis muss man bei widersprüchlichen Anzeigen auch berücksichtigen, ob mehrere Instrumente auf derselben Sensorquelle beruhen. Ein digitaler Bildschirm allein ist kein unabhängiger Sensor. Im nächsten Kapitel betrachten wir die physikalische Druckmessung genauer.

## 03_07 — Nächste Folge: Kompass und Missweisung

Duration: 12
Visual: teaser

### Animation

Großer Pfeil nach rechts mit dem Hinweis „Nächste Folge“; Titel der folgenden Folge als Überschrift.

### Voice-over

Danach geht es um Richtung: Warum gibt es drei verschiedene Nordrichtungen, und wie wird aus einem rechtweisenden Kurs der Kompasskurs, den wir tatsächlich fliegen?
