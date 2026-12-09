# 31 · ILS und VASI

Quelle: [TSF Kapitel 6](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/06_funknavigation.tex) · Eigenständiges Lehrskript.

## 31_01 — Die drei Bausteine des ILS

Duration: 58
Visual: e31_overview
### Animation

Seitenansicht des Endanflugs: Landebahn, Localizer-Antenne hinter dem Bahnende, Gleitwegsender nahe der Schwelle, Outer und Middle Marker auf der Anfluglinie. Ein Flugzeug fliegt den Gleitweg hinunter, die drei Bausteine werden nacheinander benannt; unten die Frequenzbereiche.

### Voice-over

Das Instrument Landing System, kurz ILS, führt ein Flugzeug im Endanflug präzise zur Landebahn. Laut Vorlesung besteht es aus drei Komponenten. Erstens der Localizer, kurz LLZ. Er liefert die seitliche Führung zur verlängerten Bahnachse und arbeitet zwischen hundertacht Komma eins null und hundertelf Komma neun fünf Megahertz. Zweitens der Glide Slope, der Gleitwegsender. Er liefert die vertikale Führung auf dem Gleitweg, im Bereich dreihundertneunundzwanzig Komma eins fünf bis dreihundertfünfunddreißig Megahertz. Drittens die Marker, das Außen- und das Mittelzeichen. Sie markieren feste Punkte auf der Anfluglinie in definiertem Abstand zur Schwelle. Im Cockpit zeigt der ILS-Kreuzzeiger die seitliche und die vertikale Abweichung an.

## 31_02 — Localizer: zwei Töne, zwei Seiten

Duration: 61
Visual: e31_localizer
### Animation

Draufsicht: Localizer-Antenne hinter der Bahn, Sendesektor mit überwiegendem 150-Hz-Anteil auf der einen und 90-Hz-Anteil auf der anderen Seite der Anflugachse. Ein anfliegendes Flugzeug wandert quer durch den Sektor, zwei Balken zeigen m₉₀ und m₁₅₀. Schematisch.

### Voice-over

Wie erzeugt der Localizer seitliche Führung? Er sendet einen Träger, der mit zwei Tönen amplitudenmoduliert ist, neunzig Hertz und hundertfünfzig Hertz. Die Antennen strahlen beide Töne so ab, dass sie in benachbarten Raumrichtungen unterschiedlich stark aufmoduliert sind. Auf der einen Seite der Anflugachse überwiegt der Hundertfünfzig-Hertz-Ton, auf der anderen Seite der Neunzig-Hertz-Ton. Genau auf der Mittellinie sind beide gleich stark. Beobachtet die beiden Balken, während das Flugzeug quer durch den Sektor fliegt. Je weiter es von der Mitte entfernt ist, desto größer ist der Unterschied. Die Richtcharakteristik kann laut Vorlesung durch Überlagerung von bis zu einundzwanzig Dipolen gebildet werden. Die Sendekegel in der Skizze sind schematisch.

## 31_03 — Die Differenz der Modulationsgrade

Duration: 82
Visual: e31_ddm
### Animation

Localizer-Fächer mit Kurssektor ±10° und Außensektoren bis ±35°, Markierungen 15,5 %, Off Course Clearance über 18 % und ±107 m an der Schwelle; ein Flugzeug wandert quer, das Vorzeichen der DDM wird angezeigt. Rechts DDM = m₁₅₀ − m₉₀.

### Voice-over

Die eigentliche Messgröße des ILS ist die Differenz der Modulationsgrade, englisch Difference in Depth of Modulation, kurz DDM. Sie ist definiert als DDM gleich m hundertfünfzig minus m neunzig. Auf dem idealen Leitstrahl beträgt der Modulationsgrad für beide Töne jeweils ungefähr zwanzig Prozent. Ihre Differenz ist dann null. Auf der Seite, wo hundertfünfzig Hertz überwiegt, ist die DDM positiv, auf der anderen Seite negativ. Das Vorzeichen sagt also, auf welcher Seite ihr seid, der Betrag, wie weit. Die Lehrgrafik zeigt einen nutzbaren Kurssektor von ungefähr plus minus zehn Grad und breitere Außensektoren bis plus minus fünfunddreißig Grad. Abseits der Mitte ist beispielhaft eine DDM von fünfzehn Komma fünf Prozent markiert, im Außensegment eine Off Course Clearance bei DDM über achtzehn Prozent. An der Schwelle sind seitliche Abstände von je hundertsieben Metern zur Mittellinie eingetragen. Das sind Werte einer konkreten Lehrgrafik, keine allgemeinen Anlagenvorgaben.

## 31_04 — Der Gleitweg

Duration: 78
Visual: e31_glideslope
### Animation

Seitenansicht: Gleitwegsender mit drei Antennen übereinander und gestrichelten Spiegelbildern im Boden; Gleitweg unter dem Winkel θ (übertrieben steil), darüber die obere Randzone (m₉₀ > m₁₅₀), darunter die untere (m₁₅₀ > m₉₀); ein Flugzeug fliegt den Gleitweg entlang.

### Voice-over

Der Glide Slope überträgt dasselbe Prinzip in die Senkrechte. Im Modell der Vorlesung verwendet der Gleitwegsender drei horizontal polarisierte Antennen übereinander. Der Erdboden wirkt dabei wie ein Spiegel. Man kann sich zu jeder Antenne ein virtuelles Spiegelbild im Boden vorstellen. Direkte und am Boden reflektierte Wellen überlagern sich zu einem räumlichen Interferenzfeld mit Zonen konstanter DDM. Die Gleitwegfläche unter dem Winkel Theta hat DDM gleich null. Darüber liegt eine obere Randzone mit DDM minus siebzehn Komma fünf Prozent, dort überwiegt neunzig Hertz. Darunter liegt eine untere Randzone mit DDM plus siebzehn Komma fünf Prozent, dort überwiegt hundertfünfzig Hertz. Die Lehrgrafik markiert zusätzlich null Komma zwei vier, null Komma drei null und eins Komma sieben fünf Theta, eine beispielhafte Schwellenhöhe von fünfzehn Metern und den Abstand D zum Gleitwegsender. Auch das sind Kennzeichnungen einer Lehrgrafik, keine universellen Vorgaben.

## 31_05 — Der Kreuzzeiger

Duration: 59
Visual: e31_crosspointer
### Animation

Links Draufsicht und Seitenansicht mit Anflugachse und Gleitweg, rechts das Kreuzzeigerinstrument. Das Flugzeug sinkt unter den Gleitweg (waagerechte Nadel nach oben) und versetzt nach rechts (senkrechte Nadel nach links), dann zurück zum Kreuz in der Mitte.

### Voice-over

Im Cockpit zeigt der ILS-Kreuzzeiger beide Abweichungen in einem Instrument. Die senkrechte Nadel gehört zum Localizer, die waagerechte zum Gleitweg. Der Empfänger wandelt die gemessene Modulationsdifferenz in einen proportionalen Gleichstrom um, und dieser lenkt die Nadel aus. Bei DDM null steht die Nadel in der Mitte. Die Nadeln zeigen, wo der Leitstrahl liegt. Fliegt das Flugzeug unterhalb des Gleitwegs, liegt der Gleitweg über ihm, und die waagerechte Nadel wandert nach oben. Liegt das Flugzeug rechts der Anflugachse, liegt die Achse links, und die senkrechte Nadel wandert nach links. Der Pilot fliegt der Nadel nach, bis beide wieder ein Kreuz in der Mitte bilden.

## 31_06 — Outer und Middle Marker

Duration: 67
Visual: e31_markers
### Animation

Seitenansicht des Anflugs mit Outer Marker bei 7200 m und Middle Marker bei 1050 m vor der Schwelle; beim Überflug leuchtet die blaue beziehungsweise gelbe Lampe, darunter werden die Tonmuster als Balkenfolge gezeichnet.

### Voice-over

Die Marker sind kleine Sender, die nach oben strahlen und feste Punkte auf der Anfluglinie markieren. Der Outer Marker liegt in der beschriebenen Anordnung etwa siebentausendzweihundert Meter, plus minus dreihundert, vor der Schwelle. Beim Überflug leuchtet im Cockpit eine blaue Anzeige, und man hört einen Ton mit vierhundert Hertz: dreihundert Millisekunden an, hundert Millisekunden aus, immer wieder. Der Middle Marker liegt etwa tausendfünfzig Meter, plus minus hundertfünfzig, vor der Schwelle. Er ist der gelben Anzeige zugeordnet und sendet tausenddreihundert Hertz im Muster dreihundert an, hundert aus, hundert an, hundert aus. So sind die Marker an Tonfolge, Anzeige und Abstand zur Schwelle unterscheidbar. Zusammen mit dem Gleitweg könnt ihr an jedem Marker prüfen, ob eure Höhe zum Abstand passt.

## 31_07 — Kenndaten und Antennenstandorte

Duration: 64
Visual: e31_specs
### Animation

Draufsicht einer Landebahn 10/28 mit Localizer- und Gleitwegantennen für beide Anflugrichtungen (schematisch, Beispiel Nürnberg); darunter die Kenndatentabelle von Localizer und Glide Slope.

### Voice-over

Zu den Kenndaten der betrachteten Anlagen. Der Localizer arbeitet von hundertacht Komma eins null bis hundertelf Komma neun fünf Megahertz mit fünfzig Kilohertz Kanalraster, typisch mit fünfundzwanzig Watt und fünfundzwanzig Seemeilen. Der Glide Slope arbeitet von dreihundertneunundzwanzig Komma eins fünf bis dreihundertfünfunddreißig Megahertz mit hundertfünfzig Kilohertz Raster, typisch mit zehn Watt und zehn Seemeilen. Das sind Lehrwerte, keine universellen Betriebsgrenzen. Ein praktisches Beispiel ist der Flughafen Nürnberg mit Localizer zehn und achtundzwanzig sowie Glideslope zehn und achtundzwanzig. Die Antennenpositionen hängen von der Anflugrichtung ab. Der Localizer steht hinter dem Ende der Bahn auf der verlängerten Achse. Der Gleitwegsender steht seitlich neben der Bahn in der Nähe der Aufsetzzone. Die Skizze ist schematisch.

## 31_08 — VASI: Landehilfe mit Licht

Duration: 59
Visual: e31_vasi
### Animation

Seitenansicht mit nahem und fernem Lichtbalken und ihren Rot-Weiß-Grenzen; das Flugzeug steht nacheinander unter, auf und über dem Gleitpfad, rechts das jeweilige Bild der beiden Balken. Zum Schluss die Merkregel. Schematisches Zweibalkenprinzip.

### Voice-over

Unabhängig vom ILS gibt es optische Gleitweghilfen. Die Vorlesung zeigt den Visual Approach Slope Indicator, kurz VASI. Er besteht aus zwei Lichtbalken neben der Bahn, einem nahen und einem fernen. Jeder Balken strahlt nach oben weiß und nach unten rot ab. Welche Farbe ihr seht, hängt also vom Blickwinkel ab. Unter dem Gleitpfad seht ihr beide Balken rot. Auf dem Gleitpfad ist der ferne Balken rot und der nahe weiß. Über dem Gleitpfad sind beide weiß. Als Merkregel: Rot über Weiß, alles gut. Rot über Rot, ihr seid zu tief. Weiß über Weiß, ihr seid zu hoch. Die Darstellung zeigt schematisch das Zweibalkenprinzip.

## 31_09 — Decision Height, Decision Altitude und RVR

Duration: 55
Visual: e31_minima
### Animation

Seitenansicht des Endanflugs mit Schwellenhöhe und MSL-Linie; am Entscheidungspunkt zeigen ein Pfeil die DH über der Schwelle und einer die DA über MSL; Pfeile für Landung und Durchstarten; RVR als Pfeil entlang der Bahn.

### Voice-over

Drei Begriffe solltet ihr für den Anflug kennen. Die Decision Height, kurz DH, und die Decision Altitude, kurz DA, bezeichnen den Punkt im Anflug, an dem entschieden wird: weiter zur Landung oder Durchstarten. Der Unterschied liegt im Bezug. Eine Height ist eine Höhe über einem Bezugspunkt am Boden, bei der DH über der Schwellenhöhe. Eine Altitude ist eine Höhe über dem mittleren Meeresspiegel. Die Runway Visual Range, kurz RVR, ist die Sichtweite entlang der Landebahn. Die Vorlesung nennt diese Begriffe als wichtige Begriffe des Anflugs, ohne Zahlenwerte. Merkt euch vor allem den Unterschied zwischen Height und Altitude.

## 31_10 — Kontrollfrage: Komponenten, DDM und VASI

Duration: 54
Visual: e31_quiz
### Animation

Drei Fragen mit Denkpause und Lösung: drei ILS-Komponenten, Vorzeichen der DDM bei m₁₅₀ > m₉₀, VASI mit zwei weißen Balken.

### Voice-over

Kontrollfragen zum ILS. Erstens: Welche drei Komponenten besitzt ein ILS laut Vorlesung? Localizer für die seitliche Führung, Glide Slope für die vertikale Führung und die Marker als Bezugspunkte. Zweitens: Ihr messt beim Gleitwegempfänger m hundertfünfzig größer als m neunzig. Ist die DDM positiv oder negativ, und wo seid ihr? DDM gleich m hundertfünfzig minus m neunzig ist positiv, also seid ihr in der unteren Zone, unterhalb des Gleitwegs. Drittens: Ihr seht am VASI beide Balken weiß. Was bedeutet das? Ihr seid zu hoch und müsst steiler sinken, bis der ferne Balken wieder rot erscheint.

## 31_11 — Nächste Folge: GNSS: Vier Satelliten

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal verlassen wir die Bodenstationen und fragen, warum ein Empfänger für eine Position nicht drei, sondern vier Satelliten braucht.
