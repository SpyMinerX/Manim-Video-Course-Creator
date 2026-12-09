# 34 · DGPS, SBAS und GBAS

Quelle: [TSF Kapitel 6](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/06_funknavigation.tex) · Eigenständiges Lehrskript.

## 34_01 — Die Idee der differenziellen Korrektur

Duration: 70
Visual: e34_principle
### Animation

Ein Satellit, eine Referenzstation mit bekannter Position und ein Flugzeug in der Nähe. An beiden ist die gemessene Strecke um fast denselben Betrag zu lang; die Station bestimmt die Abweichung als Korrektur und funkt sie zum Flugzeug, dessen Messung schrumpft auf den richtigen Wert.

### Voice-over

Viele GNSS-Fehler sind für Empfänger in derselben Gegend fast gleich: Eine ungenaue Bahnangabe oder eine Verzögerung in der Ionosphäre wirkt auf zwei benachbarte Empfänger ähnlich. Diese Idee nutzt Differential GPS, kurz DGPS. Eine Referenzstation steht an einer genau bekannten Position. Sie misst die Pseudostrecken zu den Satelliten wie jeder Empfänger. Gleichzeitig kann sie aus ihrem bekannten Standort berechnen, wie groß diese Strecken eigentlich sein müssten. Die Abweichung zwischen gemessenem und berechnetem Wert ergibt die Korrektur. Die Station stellt diese Korrekturen den Empfängern in der Umgebung zur Verfügung. Diese bringen sie an ihren eigenen Messungen an. Die präzisere Positionsbestimmung stützt sich also auf eine zusätzliche, referenzierte Messung und nicht allein auf die unkorrigierten Satellitensignale. Lokale Effekte am eigenen Empfänger, etwa Mehrwegeempfang, bleiben dabei bestehen.

## 34_02 — SBAS: Korrekturen für große Gebiete

Duration: 53
Visual: e34_sbas
### Animation

Ein großes Gebiet mit vielen Referenzstationen; ihre Daten gehen zu einer Bodenstation, per Uplink zu einem geostationären Satelliten und von dort an Flugzeuge im ganzen Gebiet. Rechts WAAS und EGNOS.

### Voice-over

Eine einzelne Referenzstation hilft nur in ihrer Umgebung. Für größere Gebiete gibt es das Satellite Based Augmentation System, kurz SBAS. Hier werden die Daten vieler Referenzstationen genutzt. Die daraus bestimmten Korrekturen werden über geostationäre Satelliten weitergesendet. So erreichen sie Flugzeuge in einem großen Gebiet. Neben Genauigkeitsverbesserungen überträgt SBAS auch Integritätsinformationen. Das heißt, das System liefert Angaben darüber, wie weit man den Satellitensignalen vertrauen kann. Für die Luftfahrt ist das genauso wichtig wie die Genauigkeit selbst. Die Vorlesung nennt zwei Beispiele: WAAS in Nordamerika und EGNOS, das European Geostationary Navigation Overlay System, in Europa.

## 34_03 — GBAS am Flughafen

Duration: 57
Visual: e34_gbas
### Animation

Flughafen mit Referenzempfängern und VHF-Antenne; Datenlink-Wellen laufen zu einem anfliegenden Flugzeug; ein gestrichelter Kreis markiert das kleine Flughafenumfeld.

### Voice-over

Das Ground Based Augmentation System, kurz GBAS, ist dagegen örtlich auf den Flughafenbereich bezogen. Eine lokale Referenzstation am Flughafen bestimmt die Korrekturen. Sie überträgt sie über einen VHF-Datenlink, also über eine Bodenstation im UKW-Bereich, direkt an Flugzeuge in der Umgebung. Weil die Referenzstation nahe am anfliegenden Flugzeug liegt, sind die Fehler an beiden Orten besonders ähnlich. GBAS stellt so im Umfeld eines Flughafens präzise bodengestützte Ergänzungsinformationen bereit. Der Unterschied zu SBAS liegt vor allem in der räumlichen Abdeckung und in der Art, wie die Korrekturdaten übertragen werden: SBAS über geostationäre Satelliten für große Gebiete, GBAS über VHF für den Flughafen.

## 34_04 — Vergleich und Kontrollfrage

Duration: 59
Visual: e34_compare
### Animation

Vergleichstabelle für DGPS, SBAS und GBAS mit Korrekturquelle, Übertragung, Abdeckung und Beispielen; darunter die Kontrollfrage mit Lösung.

### Voice-over

Fassen wir zusammen. Bei allen drei Verfahren gilt dasselbe Prinzip: Stationen mit bekannter Position bestimmen Fehler und stellen Korrekturen bereit. DGPS ist das Grundprinzip mit einer Referenzstation für die Umgebung. SBAS verteilt Korrektur- und Integritätsdaten großräumig über geostationäre Satelliten, Beispiele sind WAAS und EGNOS. GBAS versorgt das Flughafenumfeld über einen VHF-Datenlink. Kontrollfrage: Ein Flugzeug fliegt quer durch Europa, weit weg von jedem Flughafen. Welches Ergänzungssystem kann es dort nutzen, SBAS oder GBAS? Denkt kurz nach. SBAS, denn es versorgt große Gebiete, und mit EGNOS gibt es in Europa ein solches System. GBAS hilft erst im Umfeld eines Flughafens, der eine entsprechende Bodenstation betreibt.

## 34_05 — Rückblick auf das Kapitel

Duration: 55
Visual: e34_chapter_recap
### Animation

Sieben Kacheln mit Verfahren und Messprinzip erscheinen nacheinander; DME, LORAN-C und GNSS werden als Laufzeitverfahren hervorgehoben, ein Pfeil weist zum Radar.

### Voice-over

Damit endet das Kapitel Funknavigation. Ein Rückblick auf die Messprinzipien: Das NDB liefert mit dem ADF eine relative Peilung. Das VOR codiert das Radial in der Phasendifferenz zweier Dreißig-Hertz-Signale. DME misst eine Laufzeit und daraus die Schrägentfernung. LORAN-C misst Laufzeitdifferenzen und erzeugt hyperbolische Standlinien. Das ILS wertet die Differenz der Modulationsgrade aus. GNSS misst Pseudostrecken zu mindestens vier Satelliten. Und DGPS, SBAS und GBAS verbessern diese Messung mit Korrekturen von Referenzstationen. Fällt euch etwas auf? Die Laufzeit einer Funkwelle taucht immer wieder auf. Genau dieses Prinzip nutzt auch das Radar, mit dem das nächste Kapitel beginnt.

## 34_06 — Nächste Folge: Primärradar

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Im nächsten Kapitel senden wir selbst und lauschen auf das Echo: So bestimmt das Primärradar aus der Laufzeit eines reflektierten Impulses die Entfernung.
