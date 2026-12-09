# 32 · GNSS: Vier Satelliten

Quelle: [TSF Kapitel 6](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/06_funknavigation.tex) · Eigenständiges Lehrskript.

## 32_01 — Laufzeit wird Entfernung

Duration: 69
Visual: e32_ranges
### Animation

Ein Satellit sendet; Wellenfronten laufen als Kreisbögen zum Empfänger. Am Ende bleibt der Bogen durch den Empfänger als Schnitt der Kugelfläche stehen; d = c₀ (t_empf − t_send).

### Voice-over

Willkommen bei der satellitengestützten Navigation, Global Navigation Satellite System, kurz GNSS. Das Grundprinzip kennt ihr schon vom DME: Laufzeit mal Ausbreitungsgeschwindigkeit ergibt eine Entfernung. Der Unterschied: Hier misst der Empfänger nur, er sendet nichts. Der Satellit sendet ein Signal mit einer genauen Zeitinformation. Der Empfänger vergleicht den Sendezeitpunkt mit seinem Empfangszeitpunkt. Die Differenz mal c null ist die Entfernung zum Satelliten. Was wissen wir damit? Nur, dass wir irgendwo auf einer Kugelfläche um den Satelliten liegen, mit genau diesem Radius. In unserer Zeichnung ist das ein Kreisbogen, denn wir zeigen den dreidimensionalen Raum vereinfacht in zwei Dimensionen. Damit wir die Kugel überhaupt angeben können, müssen wir außerdem wissen, wo der Satellit zu diesem Zeitpunkt steht. Das kommt später mit den Ephemeriden.

## 32_02 — Schnitt der Kugelflächen

Duration: 50
Visual: e32_intersection
### Animation

Drei Satelliten mit je einem Entfernungskreis (2D-Veranschaulichung); nach zwei Kreisen gibt es zwei Schnittpunkte, mit dem dritten bleibt einer übrig.

### Voice-over

Ein zweiter Satellit liefert eine zweite Kugelfläche. Zwei Kugelflächen schneiden sich im Raum in einem Kreis, in unserer zweidimensionalen Zeichnung in zwei Punkten. Ein dritter Satellit liefert eine dritte Fläche. In der Zeichnung bleibt dann nur noch ein gemeinsamer Punkt übrig: der Ort des Empfängers. Mehrere Kugelflächen schränken die Position also immer weiter ein. Das sieht so aus, als würden drei Messungen für drei Koordinaten reichen. Aber das gilt nur, wenn die gemessenen Laufzeiten wirklich stimmen. Und genau da liegt der Haken: bei der Uhr des Empfängers.

## 32_03 — Das Problem der Empfängeruhr

Duration: 70
Visual: e32_clock
### Animation

Dieselben drei Kreise, aber jeder Radius ist um c₀Δt zu groß; die paarweisen Schnittpunkte liegen auseinander. Ein Regler für Δt verkleinert alle Radien gleichzeitig, bis sich die Kreise wieder in einem Punkt treffen.

### Voice-over

Die Satelliten tragen sehr genaue Atomuhren. Der Empfänger im Flugzeug hat dagegen eine einfachere Uhr. Er kennt seine Zeit im Allgemeinen nicht exakt. Angenommen, die Empfängeruhr geht um Delta t falsch. Dann ist jede gemessene Laufzeit um denselben Betrag verfälscht, und jede Entfernung um c null mal Delta t. Deshalb sprechen wir nicht von Entfernungen, sondern von Pseudostrecken. Seht, was passiert: Alle Kreise sind gleichmäßig zu groß, und sie treffen sich nicht mehr in einem Punkt. Wie groß ist der Effekt? Eine Mikrosekunde Uhrenfehler mal c null ergibt rund dreihundert Meter. Der Ausweg: Wir behandeln den Uhrenfehler als weitere Unbekannte. Wir verändern Delta t so lange, bis alle Kreise wieder einen gemeinsamen Schnittpunkt haben. Damit bestimmen wir die Position und gleichzeitig den Uhrenfehler.

## 32_04 — Die Pseudostreckengleichung

Duration: 75
Visual: e32_equation
### Animation

Die Gleichung für ρᵢ wird aufgebaut; Klammern markieren geometrischen Abstand, Uhrenfehler und Messabweichung. Darunter die vier Unbekannten x, y, z und Δt und die Folgerung „mindestens vier Satelliten“.

### Voice-over

Schreiben wir das als Gleichung. Die gemessene Pseudostrecke Rho i zum Satelliten i setzt sich aus drei Teilen zusammen. Erstens der geometrische Abstand: die Wurzel aus x minus x i zum Quadrat plus y minus y i zum Quadrat plus z minus z i zum Quadrat. Dabei sind x, y, z die gesuchte Empfängerposition und x i, y i, z i die bekannten Satellitenkoordinaten. Zweitens der Uhrenfehler: c null mal Delta t. Drittens Epsilon i, die zusammengefassten Messabweichungen. Jetzt zählen wir die Unbekannten: x, y, z und Delta t. Das sind vier. Für vier Unbekannte brauchen wir mindestens vier Gleichungen, also mindestens vier geeignete Satellitensignale. Das ist der Kern dieser Folge: drei für den Ort, einer für die Uhr. Weitere Satelliten verbessern die Lösung, weil sich Messabweichungen dann besser ausgleichen lassen.

## 32_05 — Raum-, Kontroll- und Nutzersegment

Duration: 54
Visual: e32_segments
### Animation

Oben Satelliten (Raumsegment), unten links das Kontrollsegment, unten rechts das Nutzersegment; Pfeile für Navigationssignale, Überwachung und Uplink erscheinen nacheinander.

### Voice-over

Ein GNSS besteht aus drei Segmenten. Das Raumsegment sind die Satelliten, englisch Space Vehicles, kurz SV, dazu Ersatzsatelliten. Das Kontroll- oder Bodensegment besteht aus Monitoring-, Kontroll- und Steuerstationen. Es überwacht die Funktionsfähigkeit der Satelliten, unterstützt die Aktualisierung der Satellitenbahnen und sendet die Systemzeit an die Satelliten, um den Drift der Atomuhren zu kompensieren. Das Nutzersegment sind die Empfänger, also auch das Gerät im Flugzeug. Sie werten die Laufzeiten und die Navigationsnachrichten aus. Beachtet die Richtung der Pfeile: Zum Nutzer gehen nur Signale hin, nichts kommt zurück. Darum können beliebig viele Empfänger das System gleichzeitig nutzen.

## 32_06 — Der Satellit und seine Bahn

Duration: 54
Visual: e32_satellite
### Animation

Erde und Bahnradius ungefähr maßstäblich (20 200 km Bahnhöhe); geneigte Bahn mit 55° gegen die Äquatorebene; ein Satellit läuft um. Rechts die Baugruppen an Bord.

### Voice-over

Im GPS-Beispiel der Vorlesung bewegen sich die Satelliten in etwa zwanzigtausendzweihundert Kilometern Höhe. Ihre Bahnen sind um ungefähr fünfundfünfzig Grad gegen den Äquator geneigt. Im Bild sind Erdradius und Bahnradius ungefähr maßstäblich: Die Bahnhöhe ist mehr als dreimal so groß wie der Erdradius. An Bord liefert eine Atomuhr die hochgenaue Zeitbasis. Weitere Baugruppen sind die Kommunikationseinrichtung, die Missionsdateneinheit sowie die Lage- und Bahnregelung. Die Satellitenelektronik erstellt Navigations- und Referenzierungsdaten, stellt die Zeitbasis bereit, nimmt Uplink-Befehle vom Boden entgegen und kann über Querlinks mit anderen Satelliten kommunizieren. Die konkrete Ausstattung hängt von System und Satellitengeneration ab.

## 32_07 — Ephemeriden: Wo steht der Satellit?

Duration: 57
Visual: e32_ephemeris
### Animation

Stark übertriebene elliptische Bahn um die Erde mit Perigäum P und aktueller Satellitenposition S, die vom Bezugszeitpunkt aus weiterläuft; Uplink der Bahndaten vom Boden.

### Voice-over

Für die Pseudostreckengleichung müssen wir die Satellitenkoordinaten x i, y i, z i genau kennen. Die Position wird nicht aus einer willkürlich angenommenen Kreisbahn abgeleitet. Die Ephemeridendaten beschreiben die tatsächliche Bahn mit einem Bezugszeitpunkt und Bahnparametern. In einem Bahnmodell bezeichnet man den Punkt der größten Erdannäherung als Perigäum, hier P. S ist die aktuelle Position des Satelliten. Aus den Bahnparametern und der Zeit seit dem Bezugszeitpunkt lässt sich berechnen, wo S gerade steht. Das Bodensegment beobachtet die Bahnen und unterstützt ihre Aktualisierung. Ohne hinreichend genaue Zeitbasis und Satellitenortung ist die Pseudostreckenmessung nicht eindeutig. Die Ellipse ist hier stark übertrieben gezeichnet.

## 32_08 — Kontrollfrage: Warum vier?

Duration: 42
Visual: e32_quiz
### Animation

Drei Fragen mit Denkpause und Lösung: vier Unbekannte, 1 µs Uhrenfehler, Segment mit der Systemzeit.

### Voice-over

Kontrollfragen. Erstens: Warum benötigt ein GNSS-Empfänger normalerweise vier Satellitensignale? Weil neben den drei Ortskoordinaten der Uhrenfehler des Empfängers als vierte Unbekannte bestimmt werden muss. Vier Unbekannte verlangen mindestens vier Gleichungen. Zweitens: Die Empfängeruhr geht um eine Mikrosekunde falsch, und wir würden das ignorieren. Wie groß wäre der Fehler in jeder Strecke? c null mal eine Mikrosekunde, also rund dreihundert Meter. Drittens: Welches Segment sendet die Systemzeit an die Satelliten? Das Kontroll- beziehungsweise Bodensegment.

## 32_09 — Nächste Folge: GNSS-Signale und Fehler

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal schauen wir in das Signal hinein: Pseudozufallscodes, Navigationsnachricht und warum die Lage der Satelliten über die Genauigkeit entscheidet.
