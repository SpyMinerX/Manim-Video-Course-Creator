# 03 · Vom analogen Cockpit zum Glascockpit

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 03_01 — Das Six Pack

Duration: 39
Visual: sixpack

### Animation

Sechs vereinfachte Rundinstrumente in 2×3-Layout aufbauen; Bezeichnungen einblenden.

### Voice-over

Im klassischen Cockpit sind die grundlegenden Flugführungsinstrumente häufig als Six Pack angeordnet. Oben links steht der Fahrtmesser, in der Mitte der Kreiselhorizont und rechts der Höhenmesser. Unten folgen Wendezeiger, Kurskreisel und Variometer. Diese Instrumente beantworten sechs unterschiedliche Fragen: Fahrt, Fluglage, Höhe, Drehrate, Kurs und Steig- oder Sinkgeschwindigkeit. Der Magnetkompass ist ein eigenes Instrument. Ein Radio Magnetic Indicator verbindet Richtungs- mit Funknavigationsinformationen. Die Darstellung hier ist schematisch und keine kalibrierte Cockpitanzeige.

## 03_02 — Das Glascockpit

Duration: 44
Visual: glass

### Animation

Drei Displayflächen PFD, ND, ECAM mit Aufgabe; ausgeschriebener ECAM-Name; Sensor → Rechner → Anzeige.

### Voice-over

In modernen Cockpits werden viele dieser Informationen auf integrierten Displays dargestellt. Das Primary Flight Display, kurz PFD, bündelt zentrale Flugführungsinformationen. Das Navigation Display, ND, ist das Display für Navigationsinformationen. ECAM steht für Electronic Centralized Aircraft Monitoring: ein System für die zusammengeführte Anzeige und Überwachung von Flugzeugsysteminformationen. Die Bezeichnung ECAM stammt von Airbus; andere Hersteller nutzen andere Bezeichnungen. Die physikalische Messaufgabe verschwindet durch die Digitalisierung nicht: Sensoren erfassen Größen, Rechner werten sie aus, und Displays stellen die Ergebnisse dar.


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

Messkette Physik, Sensor, Rechner, Anzeige mit Pfeilen von Kante zu Kante; Messfehler am Sensoreingang markieren.

### Voice-over

Schauen wir auf die Architektur moderner Avionik. Außen am Flugzeug kann ein Druckanschluss eine physikalische Größe zugänglich machen. Ein Sensor wandelt diese beispielsweise in ein elektrisches Signal um. Der Rechner verarbeitet das Signal, berücksichtigt eine Kalibrierung und berechnet daraus eine Anzeigegröße. Erst dann erscheint die Information auf dem Bildschirm. Man muss also zwischen der ursprünglich gemessenen Größe und dem angezeigten Ergebnis unterscheiden. Ein Fahrtmesser misst beispielsweise nicht einfach direkt eine Strecke pro Zeit. Bei einem klassischen Pitot-Statik-System wird eine Druckdifferenz ausgewertet. Für die Umrechnung ist ein physikalisches Modell erforderlich. Wenn das Eingangssignal falsch ist oder eine Modellannahme nicht zutrifft, kann die Anzeige trotz eines funktionierenden Bildschirms fehlerhaft sein. Das ist der Grund, weshalb wir in dieser Vorlesung nicht nur die Anzeigen betrachten, sondern auch die Messprinzipien und ihre Fehlerquellen.

## 03_05 — Ein schematisches Primary Flight Display

Duration: 74
Visual: pfd_demo

### Animation

Künstlicher Horizont im festen Fenster, Fahrtband links, Höhenband rechts, Kursanzeige unten; Horizont neigt sich innerhalb des Fensters, die Bänder bleiben unverändert.

### Voice-over

Ein Primary Flight Display führt mehrere Informationen an einem Ort zusammen. In unserem schematischen Beispiel steht in der Mitte die Fluglage: ein künstlicher Horizont mit Himmel und Boden. Auf der linken Seite befindet sich ein Geschwindigkeitsband, rechts ein Höhenband und unten eine Richtungsanzeige. Die genaue Darstellung hängt vom Flugzeug und seiner Avionik ab. Neigt sich das Flugzeug gegenüber dem Horizont, verändert sich die Lage der Horizontdarstellung relativ zum Flugzeugsymbol. Die Zahlen an den Bändern beziehen sich hingegen auf andere Messgrößen. Eine Drehung führt also nicht automatisch zu einer Änderung aller Werte. Daneben zeigt ein Navigation Display typischerweise die räumliche Navigationssituation, während ein System wie ECAM Informationen über Flugzeugsysteme und Meldungen bereitstellt. Unser Display ist absichtlich nicht maßstabsgerecht und stellt keine echte Bedienoberfläche dar. Es soll nur die Informationsstruktur erklären.

## 03_06 — Fehler erkennen: Instrumente vergleichen

Duration: 78
Visual: instrument_quiz

### Animation

Beispiel Höhe 3000 ft konstant, Variometer 0, Fluglage geneigt, Fahrt 100 kt; Frage und Auflösung.

### Voice-over

Zum Abschluss betrachten wir vier gleichzeitig angezeigte Werte. Die Höhe beträgt konstant dreitausend Fuß, das Variometer zeigt null, die Fahrt beträgt hundert Knoten und der Kreiselhorizont zeigt eine Querneigung. Widersprechen sich diese Anzeigen? Überlegt kurz, bevor ihr weiterhört. Nein, das ist im Grundsatz möglich: Ein Flugzeug kann in einer Kurve seine Höhe und seine Geschwindigkeit beibehalten. Die Querneigung ist eine Lagegröße; die Höhe und ihre zeitliche Änderung gehören zu einer anderen Messaufgabe. Aus den hier angegebenen Werten lässt sich allerdings nicht die vollständige Bewegung bestimmen. Dafür fehlen beispielsweise Informationen über Kursänderung, Wind und weitere Geschwindigkeitskomponenten. In der Praxis muss man bei widersprüchlichen Anzeigen auch berücksichtigen, ob mehrere Instrumente auf derselben Sensorquelle beruhen. Ein digitaler Bildschirm allein ist kein unabhängiger Sensor. Die physikalische Druckmessung betrachten wir in Kapitel zwei genauer.

## 03_07 — Ein Segelflugzeug-Instrumentenbrett

Duration: 52
Visual: e03_glider

### Animation

Schematisches Instrumentenbrett nach der Skizze der Vorlesung: Fahrtmesser und Höhenmesser, mechanisches und elektrisches Variometer, G-Meter, Kompass, Funkgerät; zuletzt der gelbe Schleppseilauslöser als Bedienelement, kein Instrument.

### Voice-over

Die Vorlesung zeigt analoge Instrumentierung an drei Beispielen: einem Segelflugzeug, einer Cessna einhundertzweiundsiebzig und einer älteren Boeing siebenhundertsiebenunddreißig. Beginnen wir mit dem Segelflugzeug. Schon dieses kleine Cockpit vereinigt mehrere Messprinzipien. Oben in der Mitte sitzt der Fahrtmesser, englisch Airspeed Indicator, darunter der Höhenmesser, Altimeter. Rechts befindet sich ein mechanisches Variometer, links ein elektrisches Variometer. Ein G-Meter zeigt die Beschleunigung beziehungsweise das Belastungsvielfache an. Der Magnetkompass dient der Richtungsorientierung, das Funkgerät der Sprechfunkverbindung. Und der gelbe Knopf? Das ist der Cable Release, ein mechanischer Auslöser der Schleppseilkupplung, also kein Messinstrument. Die Anordnung ist schematisch.

## 03_08 — Cessna 172 und Boeing 737-200

Duration: 53
Visual: e03_b737

### Animation

Zwei schematische Instrumentenbretter nebeneinander: Cessna mit runden Einzelinstrumenten, mittigem Funk- und Navigationsstapel und Steuerhörnern; Boeing 737-200 mit oberer Reihe Fahrt, Horizont, Höhe, unterer Reihe Kurs, Vario, RMI und zusätzlichen Triebwerksanzeigen; gemeinsame Messgrößen unten.

### Voice-over

Eine Cessna einhundertzweiundsiebzig verwendet in der klassischen Ausführung überwiegend separate runde Fluginstrumente, dazu Steuerhörner und mittig angeordnete Funk- und Navigationsgeräte. In der älteren Boeing siebenhundertsiebenunddreißig sind zusätzliche Anzeigen für die zwei Triebwerke, für Navigation und für Systemüberwachung notwendig. Bei der Boeing siebenhundertsiebenunddreißig zweihundert liegen Fahrtmesser, Kreiselhorizont und Höhenmesser in der oberen Reihe, Kurskreisel, Variometer und der Radio Magnetic Indicator darunter. Der RMI ergänzt eine Richtungsanzeige durch Funkpeilinformationen. Aufbau und Umfang unterscheiden sich, aber die zentralen Messgrößen wiederholen sich: Geschwindigkeit, Fluglage, Höhe, Steig- oder Sinkgeschwindigkeit und Richtung. Die Anordnungen sind Beispiele, nicht für alle Typen verbindlich.

## 03_09 — Das Hauptpanel des Airbus A340

Duration: 54
Visual: e03_a340

### Animation

Schematisches A340-Hauptpanel nach der Vorlesungsskizze: links und rechts je PFD und ND, in der Mitte ECAM Engine/Warning und darunter ECAM Systems, oben Standby-Instrumente, unten optionaler Klapptisch.

### Voice-over

Beim Übergang zum Glascockpit, etwa in der Boeing siebenhundertsiebenunddreißig Next Generation, werden Rundinstrumente durch mehrere elektronische Displays ersetzt. Das Airbus A dreihundertvierzig zeigt eine ähnliche Zusammenfassung mit eigener Anordnung. Links und rechts liegen je ein Primary Flight Display und ein Navigation Display. In der Mitte befinden sich zwei ECAM-Anzeigen: oben das Engine- und Warning-Display mit Triebwerkszuständen und Warnmeldungen, darunter das Systems-Display mit flugzeugtechnischen Systeminformationen. Oben in der Mitte bleiben Standby-Instrumente als unabhängige Reserve. Die Skizze markiert außerdem einen optionalen Klapptisch. Die Flugführungsgrößen entfallen also nicht; sie werden integriert und bei Ausfällen über Reserveinstrumente oder weitere Displays bereitgestellt.

## 03_10 — Nächste Folge: Kompass und Missweisung

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Danach geht es um Richtung: Warum gibt es drei verschiedene Nordrichtungen, und wie wird aus einem rechtweisenden Kurs der Kompasskurs, den wir tatsächlich fliegen?
