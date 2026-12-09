# 23 · Luftfahrtkarten

Quelle: [TSF Kapitel 5](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/05_flugnavigation.tex) · Eigenständiges Lehrskript.

## 23_01 — Drei Wege zum Ziel

Duration: 89
Visual: e23_methods

### Animation

Schematische Landschaft links: Fluss, Straße und Ort (Sichtnavigation), Funkfeuer mit Wellenringen (Funknavigation), dann Koppelnavigation als Kette von Weg-Pfeilen mit Flugzeug; rechts die drei Verfahren und das Rechenbeispiel 120 kt · 10 min = 20 NM.

### Voice-over

Willkommen in Kapitel fünf. Flugnavigation soll ein Flugzeug mit geeigneten Hilfsmitteln sicher vom Abflugort zum Ziel führen. Die Mitschrift unterscheidet dafür drei grundsätzliche Verfahren. Bei der Sichtnavigation orientiert ihr euch an erkennbaren Merkmalen am Boden, etwa einem Fluss, einer Straße oder einem Ort, und ordnet sie der Luftfahrtkarte zu. Bei der Funknavigation bestimmt ihr Position oder Richtung mithilfe empfangener Funksignale; die Technik dazu folgt im nächsten Kapitel. Die dritte Methode ist die Koppelnavigation, englisch dead reckoning. Hier bestimmt ihr den Ort fortlaufend aus Bewegungsrichtung, Geschwindigkeit und vergangener Zeit. Für jedes Berechnungsintervall wird die Geschwindigkeit als konstant angenommen. Fliegt ihr zum Beispiel zehn Minuten lang mit hundertzwanzig Knoten, also hundertzwanzig Seemeilen pro Stunde, legt ihr zwanzig Seemeilen zurück. Diesen Weg hängt ihr in Flugrichtung an die letzte Position an, und das nächste Intervall beginnt von dort. Für die Flugplanung werden Positionsbestimmung, Kartenbezug und Kursrechnung zu einer gemeinsamen Navigationsaufgabe zusammengeführt. Genau darum geht es in diesem Kapitel.

## 23_02 — Warum keine Karte alles kann

Duration: 82
Visual: e23_sphere_triangle

### Animation

Globus; ein Kugeldreieck vom Äquator zum Nordpol, entlang eines zweiten Meridians zurück und am Äquator zum Start; drei rechte Winkel markiert. Rechts Flächen-, Längen- und Winkeltreue sowie 270° gegenüber 180°.

### Voice-over

Bei der Flugvorbereitung wird die gekrümmte Erdoberfläche auf einer ebenen Karte dargestellt. Wünschenswert wären drei Eigenschaften: Flächentreue, Längentreue und Winkeltreue. Bei der Abbildung der gesamten Erdoberfläche auf eine Ebene sind diese aber nicht alle zugleich exakt erreichbar. Ein kleines Gedankenexperiment zeigt, warum. Startet auf dem Äquator und fliegt auf einem Meridian nach Norden bis zum Pol. Dort dreht ihr um neunzig Grad, fliegt auf einem anderen Meridian zurück zum Äquator und dann entlang des Äquators zum Startpunkt. Dieses Dreieck auf der Kugel hat drei rechte Winkel, zusammen also zweihundertsiebzig Grad. Ein Dreieck mit geraden Seiten in der Ebene hat dagegen immer genau hundertachtzig Grad Winkelsumme. Eine ebene Karte kann deshalb nicht gleichzeitig alle Winkel und alle Längen der Kugel übernehmen. Jede Luftfahrtkarte ist ein Kompromiss: Man wählt die Eigenschaft, die für die Aufgabe am wichtigsten ist. Für die Kursabnahme ist das die Winkeltreue.

## 23_03 — Der Schnittkegel

Duration: 69
Visual: e23_lambert_cone

### Animation

Seitenansicht der Erde mit Breitenkreisen; ein Kegel mit Spitze über dem Pol wird aufgesetzt und schneidet die Kugel auf zwei gelb hervorgehobenen Standardparallelen; Bereiche „Kegel innen“ und „Kegel außen“ markiert.

### Voice-over

Für Luftfahrtkarten mittlerer Breiten ist die winkeltreue Lambert-Schnittkegelprojektion besonders geeignet, englisch Lambert Conformal Conic. Die Mitschrift behandelt sie am Beispiel der ICAO-Karte. Stellt euch einen Kegel vor, dessen Spitze über dem Pol auf der Verlängerung der Erdachse liegt. Er ist nicht nur aufgesetzt, sondern schneidet die Erde entlang zweier ausgewählter Breitenkreise. Diese beiden Bezugsbreitenkreise heißen Standardparallelen. Dort treffen Kegelmantel und Erdoberfläche zusammen, und auf genau diesen beiden Linien ist der lokale Längenmaßstab korrekt. Zwischen den Standardparallelen liegt der Kegelmantel innerhalb der Kugel, außerhalb davon liegt er außerhalb. In beiden Bereichen weicht der Maßstab ab. Die Projektion ist also konform, das heißt winkeltreu, aber nicht überall längen- oder flächentreu. Unsere Zeichnung ist schematisch; die Lage der Standardparallelen wird passend zum Kartengebiet gewählt.

## 23_04 — Das abgewickelte Gradnetz

Duration: 74
Visual: e23_lambert_grid

### Animation

Kegelumriss wird zum Kreissektor abgerollt; Meridiane als gerade, zum Scheitel konvergierende Linien, Breitenkreise als konzentrische Bögen, zwei Standardparallelen gelb; Nordpfeile am linken und rechten Rand gegenüber dem senkrechten Blattrand; rechter Winkel an einem Schnittpunkt.

### Voice-over

Jetzt schneiden wir den Kegel entlang eines Meridians auf und rollen ihn in die Ebene ab. Es entsteht ein Kreissektor. Die Meridiane werden zu geraden Linien, die alle zum Scheitel des abgewickelten Kegels zusammenlaufen. Die Breitenkreise werden zu konzentrischen Kreisbögen um diesen Scheitel. Zwei dieser Bögen sind die Standardparallelen, hier gelb hervorgehoben; auf ihnen stimmt der Maßstab. Weil die Meridiane auf der Karte konvergieren, zeigt rechtweisend Nord nicht überall zum oberen Blattrand. Am linken Kartenrand ist die Nordrichtung leicht nach rechts geneigt, am rechten Rand leicht nach links. Das ist die Meridiankonvergenz, die ihr aus Folge fünf kennt, jetzt sichtbar auf dem Papier. Breitenkreise und Meridiane schneiden sich überall rechtwinklig, genau wie auf dem Globus. Das ist ein sichtbares Zeichen der Winkeltreue. Die Konvergenz ist in unserer Skizze stark übertrieben.

## 23_05 — Kurs und Entfernung auf der ICAO-Karte

Duration: 79
Visual: e23_icao_course

### Animation

Schematisches Gradnetz mit 11° E, 12° E und 49° N; Strecke A nach B; Maßstabsleiste misst die Länge; Kurswinkel am lokalen Meridian bei A gegenüber dem senkrechten Blattrand; Hinweis „Schema, keine echte ICAO-Karte“.

### Voice-over

Auf einer Luftfahrtkarte bestimmt ihr Streckenlänge und Richtung getrennt. Die Mitschrift nutzt als Beispiel einen Ausschnitt der ICAO-Karte Deutschland im Bereich München. Die Gradzahlen elf Grad Ost, zwölf Grad Ost und neunundvierzig Grad Nord kennzeichnen das geografische Gradnetz und helfen beim lokalen Nordbezug. Unsere Skizze ist nur ein schematisches Gradnetz, keine echte Karte. Die Entfernung von A nach B ergibt sich aus der auf der Karte gemessenen Länge unter Berücksichtigung des Kartenmaßstabs. Den rechtweisenden Kurs bestimmt ihr dagegen an der örtlichen Meridianrichtung. Messt den Winkel also am Meridian durch den Abflugpunkt, nicht an der vertikalen Blattrichtung und nicht an einem anderen Meridian. Die Meridiane zeigen lokal nach Nord, laufen aber zusammen. Bei kurzen Strecken ist der Unterschied klein. Besonders bei größeren Strecken kann die Meridiankonvergenz die Kursabnahme deutlich beeinflussen. Für echte Navigationsmessungen braucht ihr eine maßstabsgerechte, aktuelle Karte.

## 23_06 — Drei Fragen an jede Strecke

Duration: 60
Visual: e23_three_questions

### Animation

Drei nummerierte Fragekästen erscheinen nacheinander: Entfernung, Kursart, Einflüsse; darunter die Kette rwK → Missweisung → Deviation → Wind → Steuerkurs und Kurs über Grund mit Verweisen auf die Folgen 24 und 25.

### Voice-over

Für jede selbst gemessene Flugstrecke beantwortet ihr deshalb drei Fragen. Erstens: Welche Entfernung habt ihr ermittelt, und habt ihr dabei den Kartenmaßstab berücksichtigt? Zweitens: Welcher Kurs wurde gemessen, rechtweisend, magnetisch oder Kompasskurs? Am Meridian der Karte gemessen ist es der rechtweisende Kurs. Drittens: Welche Einflüsse müssen noch berücksichtigt werden? Das sind vor allem die örtliche Missweisung, die Kompassdeviation und die Windkorrektur. Aus dem rechtweisenden Kurs ergeben sich nach Berücksichtigung dieser Einflüsse der zu fliegende Steuerkurs und der Kurs über Grund. Missweisung und Deviation behandeln wir in der nächsten Folge, den Wind in Folge fünfundzwanzig. Die drei Fragen sind damit zugleich die Gliederung des restlichen Kapitels.

## 23_07 — Tageslänge am 21. Juni

Duration: 92
Visual: e23_daylength

### Animation

Erde mit um 23,44° geneigter Achse, Sonnenstrahlen von rechts, Tag- und Nachtseite getrennt durch eine Grenze durch den Erdmittelpunkt; Breitenkreise mit hellem Tagesanteil; rechts die Tageslängen von 24 h bis 0 h.

### Voice-over

Zur Flugplanung gehört auch die Frage, wie lange es hell ist. Die Dauer zwischen Sonnenaufgang und Sonnenuntergang hängt von der geografischen Breite und von der Stellung der Erdachse zur Sonne ab. Die Erdachse ist gegenüber der Senkrechten zur Bahnebene um etwa dreiundzwanzig Komma vier vier Grad geneigt. Am einundzwanzigsten Juni ist die Nordhalbkugel der Sonne zugeneigt. Mittags treffen die Sonnenstrahlen dann am nördlichen Wendekreis, bei dreiundzwanzig Komma fünf Grad Nord, senkrecht auf. Die Grenze zwischen Tag- und Nachtseite verläuft durch den Erdmittelpunkt. Ein Breitenkreis auf der Nordhalbkugel verbringt deshalb einen größeren Anteil seiner Umdrehung im Licht. Am Äquator sind es zwölf Stunden, am nördlichen Wendekreis etwa dreizehneinhalb, am nördlichen Polarkreis vierundzwanzig Stunden. Am Nordpol herrscht Polartag, bis zu sechs Monate lang. Im Süden ist es umgekehrt: etwa zehneinhalb Stunden am südlichen Wendekreis, null Stunden am südlichen Polarkreis und Polarnacht am Südpol. Diese Werte gelten näherungsweise, für idealisierte Geometrie und ohne atmosphärische Refraktion. Für Sichtflüge ist die verfügbare Tageshelligkeit ein wichtiger Planungsfaktor.

## 23_08 — Kontrollfrage: Blattrand oder Meridian?

Duration: 74
Visual: e23_quiz

### Animation

Links zwei konvergierende Meridiane mit Strecke; ein Winkel am senkrechten Blattrand, einer am Meridian; rechts Fragen, Pause, Antworten.

### Voice-over

Zeit für eine Kontrollfrage. Ihr messt auf einer Lambert-Karte eine längere Strecke, deren Abflugpunkt weit links auf dem Kartenblatt liegt. Eine Kommilitonin legt den Winkelmesser an den senkrechten Blattrand an, ihr legt ihn an den Meridian durch den Abflugpunkt. Wer misst den rechtweisenden Kurs, und auf welchen Linien stimmt der Maßstab der Karte? Haltet das Video kurz an. Den rechtweisenden Kurs misst ihr am örtlichen Meridian. Weil die Meridiane konvergieren, weicht der Blattrand umso stärker davon ab, je weiter der Abflugpunkt vom senkrecht verlaufenden Mittelmeridian entfernt liegt. Der Maßstab stimmt auf den beiden Standardparallelen; dazwischen und außerhalb weicht er ab. Und eine Zusatzfrage: Warum dauert der Tag am einundzwanzigsten Juni am Äquator trotzdem zwölf Stunden? Weil die Tag-Nacht-Grenze durch den Erdmittelpunkt verläuft und den Äquator als Großkreis genau halbiert.

## 23_09 — Nächste Folge: Kursbegriffe

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Von der Karte zum Kompass: In der nächsten Folge verfolgen wir einen Kurs durch drei Nordrichtungen und lesen eine echte Deviationstabelle.
