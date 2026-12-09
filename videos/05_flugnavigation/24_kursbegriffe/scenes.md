# 24 · Kursbegriffe

Quelle: [TSF Kapitel 5](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/05_flugnavigation.tex) · Eigenständiges Lehrskript.

## 24_01 — Drei Nordrichtungen, drei Kurse

Duration: 87
Visual: e24_norths

### Animation

Kompassrose mit rwN, mwN und KN sowie einem Kurspfeil (Winkel schematisch vergrößert); rechts die Abkürzungstabelle deutsch/englisch Zeile für Zeile.

### Voice-over

In Folge vier haben wir rechtweisend Nord, missweisend Nord und Kompassnord schon kennengelernt. Hier sammeln wir die Begriffe so, wie sie in der Flugplanung verwendet werden, deutsch und englisch. Rechtweisend Nord, kurz r w N, heißt True North, die geografische Nordrichtung entlang des Meridians. Missweisend Nord, kurz m w N, ist Magnetic North, die magnetische Nordrichtung. Kompassnord, kurz K N, englisch Compass North, ist die Richtung, die der Kompass im Flugzeug als Nord anzeigt. Den Winkel zwischen rechtweisend und missweisend Nord nennt die Mitschrift in diesem Kapitel Ortsmissweisung, kurz O M, englisch Variation. In Folge vier hatten wir dafür das Formelzeichen M w benutzt; gemeint ist dieselbe Größe. Den Winkel zwischen missweisend Nord und Kompassnord nennen wir Deviation, kurz dev. Zu jeder Nordrichtung gehört ein Kurs: rechtweisender Kurs oder True Course, missweisender Kurs oder Magnetic Course und Kompasskurs oder Compass Course. Alle drei beschreiben dieselbe Richtung, nur von einem anderen Nullpunkt aus gemessen.

## 24_02 — Die Kurskette

Duration: 91
Visual: e24_chain

### Animation

Kompassrose: Bogen für rwK, dann der kürzere Bogen für mwK, dann KK; rechts mwK = rwK − OM, KK = mwK − dev und die eingerahmte Kurskette; Ost positiv, West negativ.

### Voice-over

Wie hängen die drei Kurse zusammen? Wir messen alle Winkel im Uhrzeigersinn und legen fest: Östliche Ortsmissweisung und östliche Deviation sind positiv. Liegt missweisend Nord östlich von rechtweisend Nord, beginnt die Zählung des magnetischen Kurses weiter rechts. Derselbe Kurspfeil hat deshalb gegenüber missweisend Nord einen kleineren Winkel. Daraus folgt: missweisender Kurs gleich rechtweisender Kurs minus O M. Dasselbe Argument wiederholt sich eine Stufe tiefer. Kompassnord ist um die Deviation gegenüber missweisend Nord gedreht, also ist der Kompasskurs gleich missweisender Kurs minus dev. Setzen wir beides zusammen, erhalten wir die Kurskette der Mitschrift: Kompasskurs gleich rechtweisender Kurs minus O M minus dev. Westliche Werte gehen mit negativem Vorzeichen ein; das Minus vor einer negativen Zahl wird also zum Plus. Die Ortsmissweisung entnehmt ihr der Karte. Die Deviation hängt dagegen vom Flugzeug sowie von Geräten und elektrischen Störfeldern ab. Wichtig: Diese Vorzeichen gehören zu unserer Ost-West-Konvention. Übernehmt ihr Werte aus einer anderen Quelle, prüft zuerst, welche Richtung dort als positiv gilt.

## 24_03 — Die Deviationstabelle

Duration: 87
Visual: e24_dev_table

### Animation

Deviationstabelle der Mitschrift baut sich spaltenweise auf; Spalte 240° → 237° wird hervorgehoben; Rechnung dev = 240° − 237° = +3°. Unten ein kleines Flugzeug dreht sich, sein flugzeugfester Störvektor dreht mit, der Erdfeldpfeil bleibt.

### Voice-over

Ein Magnetkompass kann durch ferromagnetische Teile, Leitungsströme und elektrische Anlagen im Flugzeug von der magnetischen Nordrichtung abweichen. Diese Deviation hängt im Allgemeinen vom Steuerkurs ab. Warum? Die Störquellen drehen sich mit dem Flugzeug, das Erdmagnetfeld nicht. Je nach Kurs addiert sich die Störung also anders zum Erdfeld. Deshalb wird für bestimmte Kurse eine Abweichungstabelle ermittelt. Hier seht ihr das Beispiel aus der Mitschrift: Oben stehen die geflogenen Steuerkurse in Schritten von dreißig Grad, darunter die abgelesenen Kompasswerte. Bei einem Steuerkurs von zweihundertvierzig Grad zeigt der Kompass zweihundertsiebenunddreißig Grad. Die Abweichung beträgt bei dieser Kursrichtung also drei Grad. Setzen wir den geflogenen Steuerkurs als magnetischen Kurs in unsere Kette ein, Kompasskurs gleich missweisender Kurs minus dev, folgt dev gleich zweihundertvierzig minus zweihundertsiebenunddreißig, also plus drei Grad. Achtung: Die Zahlen sind Messwerte einer beispielhaften Flugzeugkonfiguration und keine allgemeine Korrekturtabelle. Jede Tabelle wird flugzeugspezifisch erstellt, und bei eingeschalteter elektrischer Anlage können die Werte anders ausfallen.

## 24_04 — Zwischenwerte interpolieren

Duration: 83
Visual: e24_interpolation

### Animation

Diagramm Deviation über Steuerkurs; die zwölf Tabellenpunkte erscheinen und werden verbunden; bei 255° gestrichelte Hilfslinien zwischen den Stützstellen 240° und 270°; Ergebnis dev ≈ +2°, Kompass ≈ 253°.

### Voice-over

Die Tabelle liefert nur Werte im Abstand von dreißig Grad. Rechnen wir für jede Spalte die Deviation als Steuerkurs minus Kompasswert aus, entsteht eine Kurve über dem Kurs. Bei Nord und bei dreißig Grad beträgt sie minus eins, bei sechzig Grad minus zwei, bei Ost null, dann bis Süd plus eins, bei zweihundertzehn Grad plus zwei und bei zweihundertvierzig Grad plus drei. Bei West ist sie wieder plus eins, danach minus eins und minus zwei. Die Mitschrift sagt: Zwischenwerte sind bei Bedarf zu interpolieren. Nehmen wir einen Steuerkurs von zweihundertfünfundfünfzig Grad. Er liegt genau in der Mitte zwischen zweihundertvierzig und zweihundertsiebzig Grad. Linear interpoliert liegt die Deviation deshalb in der Mitte zwischen plus drei und plus eins, also bei plus zwei Grad. Der Kompass zeigt dann etwa zweihundertdreiundfünfzig Grad. Die gerade Verbindung zwischen zwei Tabellenpunkten ist eine Näherung; die Tabelle selbst kennt nur ihre Stützstellen.

## 24_05 — Heading und Track

Duration: 87
Visual: e24_heading_track

### Animation

Flugzeug von oben mit Nasenrichtung H (blau) und Spur über Grund T (grün); ohne Wind fallen beide zusammen; dann erscheinen Windpfeile, das Flugzeug wird seitlich versetzt, die Spur dreht weg, während die Nase gleich bleibt.

### Voice-over

Bisher haben wir Kurse auf der Karte betrachtet. Im Flug kommen weitere Richtungsbegriffe dazu; die Mitschrift nennt dafür die Kurzzeichen C für Compass, H für Heading und T für Track. Das Heading, auf Deutsch Steuerkurs, ist die Richtung der Flugzeuglängsachse, also dorthin, wohin die Nase zeigt. Der Track ist der Kurs über Grund, also die Spur, die das Flugzeug tatsächlich über dem Boden zieht. C steht für den Kompasskurs, also die Anzeige, die im Cockpit abgelesen und gesteuert wird. Ohne Wind stimmt die Richtung der Längsachse näherungsweise mit dem Kurs über Grund überein: Das Flugzeug fliegt dorthin, wohin die Nase zeigt. Bei Seitenwind unterscheiden sich Heading und Track. Das Flugzeug bewegt sich relativ zur Luft, und die Luftmasse selbst wird vom Wind versetzt. Über Grund bewegt es sich deshalb schräg zu seiner Längsachse. Wie groß dieser Unterschied ist und wie man ihn vorab ausgleicht, berechnen wir in der nächsten Folge mit dem Winddreieck.

## 24_06 — Rechenbeispiel: vom Kartenkurs zum Kompasskurs

Duration: 81
Visual: e24_example

### Animation

Kompassrose mit Kurs 213°, mwN um OM und KN um dev gedreht (Winkel vergrößert); rechts drei Rechenschritte und die Kette in einem Zug.

### Voice-over

Jetzt setzen wir alles zusammen. Auf der Karte habt ihr am Meridian einen rechtweisenden Kurs von zweihundertdreizehn Grad gemessen. Für unser Übungsbeispiel nehmen wir eine Ortsmissweisung von drei Grad Ost an; in der Praxis entnehmt ihr sie der Karte. Den Wind lassen wir hier noch weg. Schritt eins: Der missweisende Kurs ist zweihundertdreizehn minus drei, also zweihundertzehn Grad. Schritt zwei: Für zweihundertzehn Grad lesen wir in der Deviationstabelle den Kompasswert zweihundertacht Grad ab. Die Deviation beträgt hier also plus zwei Grad. Schritt drei: Der Kompasskurs ist zweihundertzehn minus zwei, also zweihundertacht Grad. Zur Kontrolle rechnen wir die ganze Kette in einem Zug: zweihundertdreizehn minus drei minus zwei ergibt zweihundertacht Grad. Zeichnet euch bei jeder Aufgabe kurz die drei Nordrichtungen auf. Dann seht ihr sofort, ob ein Ergebnis größer oder kleiner werden muss. In unserer Skizze sind die kleinen Winkel stark vergrößert.

## 24_07 — Kontrollfrage: westliche Missweisung

Duration: 63
Visual: e24_quiz

### Animation

Kompassrose mit mwN westlich von rwN; rechts Aufgabe, Pause und Lösung Schritt für Schritt; der typische Vorzeichenfehler wird als Warnung gezeigt.

### Voice-over

Eure Aufgabe: Der rechtweisende Kurs beträgt zweihundertachtunddreißig Grad, die Ortsmissweisung zwei Grad West. Benutzt die Deviationstabelle aus dieser Folge und bestimmt den Kompasskurs. Haltet das Video an. Westliche Missweisung ist in unserer Konvention negativ, also minus zwei Grad. Der missweisende Kurs ist zweihundertachtunddreißig minus minus zwei, also zweihundertvierzig Grad. Für zweihundertvierzig Grad kennen wir die Deviation bereits: plus drei Grad. Der Kompasskurs ist damit zweihundertvierzig minus drei gleich zweihundertsiebenunddreißig Grad, genau der Wert aus der Tabelle. Habt ihr etwa zweihundertdreiunddreißig Grad erhalten, dann habt ihr das Vorzeichen der westlichen Missweisung vertauscht. Prüft solche Ergebnisse immer an der Skizze: Liegt missweisend Nord westlich, wird der magnetische Kurs größer als der rechtweisende.

## 24_08 — Nächste Folge: Winddreieck

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Die Nase zeigt nach Osten, und trotzdem fliegt das Flugzeug schräg: In der nächsten Folge zerlegen wir den Wind und berechnen den Vorhaltewinkel.
