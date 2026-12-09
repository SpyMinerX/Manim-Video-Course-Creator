# 29 · DME

Quelle: [TSF Kapitel 6](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/06_funknavigation.tex) · Eigenständiges Lehrskript.

## 29_01 — Frage und Antwort per Funk

Duration: 55
Visual: e29_principle
### Animation

Ein Abfrageimpuls läuft vom Flugzeug zur Bodenstation, diese wartet und antwortet; darunter wächst eine Zeitachse aus Hinweg, 50 µs Verzögerung und Rückweg, die zusammen Δt ergeben.

### Voice-over

Distance Measuring Equipment, kurz DME, misst Entfernungen über die Laufzeit von Funkimpulsen. Das Prinzip ist ein Frage-Antwort-Spiel. Das Bordgerät, der Interrogator, sendet einen Abfrageimpuls. Die Bodenstation, ein Transponder, empfängt ihn, wartet eine fest definierte Zeit und sendet dann einen Antwortimpuls zurück. An Bord wird die gesamte Zeit Delta t vom Senden der Abfrage bis zum Empfang der Antwort gemessen. Diese Zeit setzt sich aus drei Teilen zusammen: dem Hinweg, der festen Antwortverzögerung von fünfzig Mikrosekunden und dem Rückweg. Beachtet die Rollenverteilung: Anders als bei VOR und NDB sendet hier das Flugzeug zuerst. Die Bodenstation reagiert nur.

## 29_02 — Die DME-Gleichung

Duration: 79
Visual: e29_formula
### Animation

Zeitbalken aus R/c₀, 50 µs und R/c₀; Herleitung von R = c₀/2 · (Δt − 50 µs). Unten läuft ein Impuls eine Mikrosekunde lang (300 m) und dann hin und zurück (150 m Entfernung).

### Voice-over

Leiten wir die DME-Gleichung her. Die Funkwelle breitet sich mit der Geschwindigkeit c null aus, ungefähr dreihunderttausend Kilometer pro Sekunde. Für die Strecke R braucht sie die Zeit R durch c null, für Hin- und Rückweg also zwei R durch c null. Dazu kommen die fünfzig Mikrosekunden Verzögerung der Bodenstation. Insgesamt gilt also: Delta t gleich zwei R durch c null plus fünfzig Mikrosekunden. Wir ziehen die Verzögerung ab und lösen nach R auf. Es ergibt sich R gleich c null halbe mal Klammer Delta t minus fünfzig Mikrosekunden. Der Faktor ein halb kommt vom doppelten Weg. Was bedeutet das für die Genauigkeit? In einer Mikrosekunde legt die Welle dreihundert Meter zurück. Weil dieser Weg hin und zurück führt, entspricht eine Mikrosekunde Unsicherheit der Gesamtlaufzeit etwa hundertfünfzig Metern Entfernung. Die Zeitmessung muss also auf Bruchteile von Mikrosekunden genau sein.

## 29_03 — Schrägentfernung statt Bodenentfernung

Duration: 68
Visual: e29_slant
### Animation

Rechtwinkliges Dreieck aus Station, Bodenpunkt und Flugzeug mit R, d und h; das Flugzeug fliegt auf die Station zu, d schrumpft auf null, R bleibt bei h stehen.

### Voice-over

DME misst die direkte Strecke zwischen Flugzeug und Station, also die Schrägentfernung R. Für die Navigation interessiert oft die Entfernung über Grund d. Das Flugzeug fliegt in der Höhe h über der Station. Station, Bodenpunkt und Flugzeug bilden ein rechtwinkliges Dreieck. Nach Pythagoras gilt R Quadrat gleich d Quadrat plus h Quadrat. Daraus folgt die Bodenentfernung d gleich Wurzel aus R Quadrat minus h Quadrat. Ist das Flugzeug weit entfernt, ist h klein gegenüber d, und R und d sind fast gleich. Nähert es sich der Station, wächst der Unterschied. Direkt über der Station ist d null, aber R ist gleich der Höhe h. Ein DME zeigt beim Überflug deshalb nicht null, sondern ungefähr die Höhe über der Station.

## 29_04 — Doppelimpulse und Kanalgruppen

Duration: 60
Visual: e29_pulses
### Animation

Zeitdiagramm mit Zeilen „Bord“ und „Boden“: Abfragedoppelimpuls, Laufzeit, Sperrzeit von etwa 100 µs, Antwortverzögerung 50 bzw. 56 µs und Antwortdoppelimpuls. Rechts die Kenndaten.

### Voice-over

Schauen wir genauer auf die Signale. DME arbeitet im UHF-Bereich von neunhundertsechzig bis zwölfhundertfünfzehn Megahertz mit einem Kanalraster von einem Megahertz und pulsförmiger Amplitudenmodulation. Die Flugzeuganlage sendet keinen einzelnen Impuls, sondern jeweils einen Doppelimpuls. Empfängt der Bodentransponder einen solchen Doppelimpuls, unterbricht er für etwa hundert Mikrosekunden weitere Abfragen. Innerhalb dieser Zeit wartet er die festgelegte Verzögerung ab, je nach Kanalgruppe fünfzig oder sechsundfünfzig Mikrosekunden, und sendet dann seinen Antwortdoppelimpuls. Bei der Kanalgruppe mit sechsundfünfzig Mikrosekunden ist in der Gleichung entsprechend dieser Wert abzuziehen. Die Beispiele der Vorlesung nennen Sendeleistungen von einem bis fünfzehn Kilowatt am Boden und etwa eins Komma zwei fünf Kilowatt an Bord.

## 29_05 — Welche Antwort ist meine?

Duration: 72
Visual: e29_correlation
### Animation

Sechs Abfragezyklen als Zeilen, jeweils ab dem eigenen Sendezeitpunkt: fremde Antworten liegen zufällig, die eigene immer an derselben Stelle. Alle Antworten fallen in ein Histogramm, nur an einer Stelle wächst eine Säule.

### Voice-over

Eine Bodenstation bedient viele Flugzeuge gleichzeitig, und alle Antworten gehen auf demselben Kanal hinaus. Wie erkennt euer Bordgerät, welche Antwort zu seiner eigenen Abfrage gehört? Der Trick ist die Zeitfolge. Jedes Flugzeug sendet seine Abfragen nicht in einem festen Takt, sondern in einer individuell variierenden Zeitfolge. Schauen wir uns mehrere Abfragen untereinander an, jeweils ab dem eigenen Sendezeitpunkt. Die Antworten auf die eigenen Abfragen kommen immer nach derselben Zeit an, denn die Entfernung ändert sich zwischen zwei Abfragen kaum. Die Antworten an andere Flugzeuge dagegen landen jedes Mal an einer anderen Stelle, weil deren Abfragezeitpunkte nicht mit unseren zusammenhängen. Legt man die Zeilen übereinander, wächst nur an einer Stelle eine Säule. Das ist die Zeitkorrelation: Sie trennt die eigenen Antworten von den Antworten an andere Flugzeuge.

## 29_06 — Zeitfenster für 200 Seemeilen

Duration: 66
Visual: e29_window
### Animation

Station mit Kreis für 200 NM Betriebsradius, ein Impuls läuft zum Rand und zurück; rechts die Rechnung Schritt für Schritt bis rund 2,5 ms.

### Voice-over

Wie lange muss das Bordgerät auf eine Antwort warten? Die Vorlesung nennt als Beispiel einen Betriebsradius von zweihundert Seemeilen und ein Zeitfenster von etwa zwei Komma fünf Millisekunden. Rechnen wir nach. Zweihundert Seemeilen mal eintausendachthundertzweiundfünfzig Meter sind dreihundertsiebzigtausendvierhundert Meter. Für Hin- und Rückweg verdoppeln wir das und teilen durch c null, dreihundert Millionen Meter pro Sekunde. Das ergibt etwa zwei Komma vier sieben Millisekunden. Plus fünfzig Mikrosekunden Verzögerung, also null Komma null fünf Millisekunden, kommen wir auf ungefähr zwei Komma fünf zwei Millisekunden. Das passt zu den rund zwei Komma fünf Millisekunden aus der Vorlesung. Eine Antwort, die noch später eintrifft, kann als Antwort auf diese Abfrage nicht von einer Station innerhalb dieses Radius stammen.

## 29_07 — Fehlerquellen bei DME

Duration: 62
Visual: e29_errors
### Animation

Oben direkter und reflektierter Signalweg; unten ein Impuls mit fester Erkennungsschwelle, dessen Amplitude durch Fading sinkt, sodass die Flanke die Schwelle später schneidet. Rechts die Fehlerliste mit ±1 µs → ±150 m.

### Voice-over

Jeder Fehler in der Zeitmessung wird zu einem Entfernungsfehler, und zwar mit etwa hundertfünfzig Metern pro Mikrosekunde. Die Vorlesung nennt mehrere Ursachen. Reflektierte Impulse kommen auf einem längeren Weg an, etwa über Gebäude oder Gelände. Wertet der Empfänger einen solchen Impuls aus, erscheint die Entfernung zu groß. Fading lässt die Signalstärke schwanken. Damit wird auch die Bestimmung des Zeitpunkts der Impulsflanke unsicher: Der Empfänger erkennt den Impuls, wenn die Flanke eine Schwelle überschreitet. Ist der Impuls schwächer, überschreitet die Flanke die Schwelle später. Schließlich hat auch die Zeitbasis selbst eine Unsicherheit. Und eine Abweichung der Antwortverzögerung um plus minus eine Mikrosekunde erzeugt etwa plus minus hundertfünfzig Meter Entfernungsfehler.

## 29_08 — Kontrollfrage: Was zeigt das DME?

Duration: 53
Visual: e29_quiz
### Animation

Drei Fragen mit Denkpause und Lösung: Schräg- oder Bodenentfernung, Anzeige beim senkrechten Überflug, Fehler bei 1 µs verspäteter Antwort.

### Voice-over

Kontrollfragen zum DME. Erstens: Was misst DME direkt, die Bodenentfernung oder die Schrägentfernung? Die Schrägentfernung. Erst mit der Höhe über der Station könnt ihr nach Pythagoras auf die Bodenentfernung umrechnen. Zweitens: Ihr überfliegt die Station genau senkrecht. Was zeigt das DME? Nicht null, sondern ungefähr eure Höhe über der Station, umgerechnet in Seemeilen. Drittens: Die Bodenstation antwortet eine Mikrosekunde später als vorgesehen. Wie groß ist der Entfernungsfehler? Eine Mikrosekunde mal c null halbe, also etwa hundertfünfzig Meter. Und die Entfernung erscheint zu groß, denn die zusätzliche Verzögerung wird als zusätzlicher Laufweg interpretiert.

## 29_09 — Nächste Folge: LORAN-C

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal geht es um ein historisches System, das keine Entfernungen misst, sondern Zeitdifferenzen, und daraus Hyperbeln über ganze Meere spannt.
