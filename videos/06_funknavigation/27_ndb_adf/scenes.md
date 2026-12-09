# 27 · NDB und ADF

Quelle: [TSF Kapitel 6](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/06_funknavigation.tex) · Eigenständiges Lehrskript.

## 27_01 — Was Funknavigation liefert

Duration: 78
Visual: e27_overview
### Animation

Kurzer Übergang von Bordsensoren zu Funksignalen; danach sechs Verfahren als Kästen links, jeweils ein Pfeil zur gelieferten Information rechts; zum Schluss der Begriff Standlinie (LOP).

### Voice-over

Willkommen im Kapitel Funknavigation und satellitengestützte Navigation. Bisher haben wir Position und Kurs vor allem mit Messungen an Bord bestimmt, etwa mit Kompass, Kreisel oder Inertialnavigation. Jetzt kommen Signale von außen dazu: Funkfeuer am Boden und Satelliten im All. Die Vorlesung behandelt sechs Verfahren. NDB mit ADF liefert eine relative Peilung zum Sender. Das VOR liefert ein Radial, also eine Richtung von der Station weg. DME misst eine Schrägentfernung. LORAN-C erzeugt hyperbolische Standlinien. Das ILS zeigt im Landeanflug die Abweichung von Kurs und Gleitweg. Und GNSS liefert eine vollständige Positionslösung. Merkt euch den Begriff Standlinie, englisch Line of Position, kurz LOP: Eine einzelne Messung legt nur eine Linie fest, auf der wir uns befinden. Erst der Schnitt zweier Standlinien ergibt einen Ort. In dieser Folge beginnen wir mit dem ältesten und einfachsten Verfahren, dem ungerichteten Funkfeuer.

## 27_02 — Relative Peilung mit dem ADF

Duration: 74
Visual: e27_bearing
### Animation

Draufsicht: NDB-Station mit ungerichteten Wellen, Flugzeug mit Längsachse, Peillinie und Winkelbogen der relativen Peilung. Das Flugzeug dreht um 30°: Die relative Peilung ändert sich, die Richtung zur Station bleibt gleich.

### Voice-over

Ein Non-Directional Beacon, kurz NDB, ist ein Sender am Boden, der sein Signal ungerichtet in alle Richtungen ausstrahlt. Das Signal selbst enthält also keine Richtungsinformation. Die Richtung bestimmt erst das Bordgerät: der Automatic Direction Finder, kurz ADF, auch Radiokompass genannt. Er misst den Winkel zwischen der Flugzeuglängsachse und der Richtung zur Station. Diesen Winkel nennen wir relative Peilung. Seht euch an, was passiert, wenn das Flugzeug dreht: Die Station steht still, die Richtung zu ihr ändert sich nicht, aber die relative Peilung ändert sich genau um den Drehwinkel. Die magnetische Richtung zur Station erhalten wir deshalb erst zusammen mit dem magnetischen Steuerkurs: Steuerkurs plus relative Peilung, bei Bedarf auf null bis dreihundertsechzig Grad zurückgerechnet. Bei Seitenwind ist außerdem wichtig, zwischen der Längsachse und dem tatsächlichen Kurs über Grund zu unterscheiden.

## 27_03 — Rahmenantenne und 180-Grad-Mehrdeutigkeit

Duration: 76
Visual: e27_loop
### Animation

Polardiagramm der Rahmenantenne als Acht, die sich dreht, bis ein Minimum zur Station zeigt; Pfeile in beide Minimumrichtungen; Kreis der Hilfsantenne; Überlagerung zur Herzkurve mit nur einem Minimum. Formen schematisch.

### Voice-over

Wie findet das ADF die Richtung? Klassisch mit einer drehbaren Rahmenantenne. Das Funkfeld induziert in der Rahmenschleife eine Spannung, und die hängt von der Orientierung der Schleife zur ankommenden Welle ab. Zeichnen wir die Empfangsstärke über dem Drehwinkel als Polardiagramm, entsteht eine Acht: zwei ausgeprägte Maxima und zwei scharfe Minima. Das Minimum ist gut zu finden, deshalb peilt man darauf. Das Problem: Die Acht ist symmetrisch. Ein Minimum zeigt zur Station, das andere genau entgegengesetzt. Eine Peilung nur mit der Rahmenantenne ist also um hundertachtzig Grad mehrdeutig. Die Lösung ist eine zusätzliche Empfangsantenne, die in alle Richtungen gleich empfängt. Kombiniert man beide Signale passend, verstärkt sich das Signal auf der einen Seite und schwächt sich auf der anderen ab. Es bleibt nur noch eine eindeutige Richtung übrig. Die Formen hier sind schematisch gezeichnet.

## 27_04 — Kenndaten des NDB

Duration: 58
Visual: e27_specs
### Animation

Sendemast mit sich ständig ausbreitenden Kreiswellen; rechts erscheinen nacheinander die Kenndaten als Tabelle.

### Voice-over

Schauen wir auf die technischen Kenndaten aus der Vorlesung. NDBs senden im Bereich von null Komma eins neun bis eins Komma sieben fünf Megahertz, also zwischen hundertneunzig und tausendsiebenhundertfünfzig Kilohertz. Das ist Lang- und Mittelwelle. Das Kanalraster beträgt ein Kilohertz. Die genannte Sendeleistung liegt bei hundert bis zweihundert Watt. Moduliert wird per Amplitudenmodulation, die Polarisation ist vertikal. Als Reichweite nennt die Vorlesung zehn bis hundertfünfzig Seemeilen. Diese Zahlen sind Quellenwerte der Vorlesung; konkrete Anlagen können davon abweichen. Wichtig ist das Prinzip: Weil der Sender ungerichtet strahlt, ist das Bodengerät sehr einfach. Die ganze Arbeit der Richtungsbestimmung steckt im Empfänger an Bord.

## 27_05 — Homing und Kreuzpeilung

Duration: 52
Visual: e27_fix
### Animation

Ein Flugzeug fliegt mit relativer Peilung null auf ein NDB zu (Homing). Danach zwei Stationen mit je einer Standlinie, die sich im Flugzeugort schneiden; leicht gedrehte Standlinien zeigen das Fehlerviereck.

### Voice-over

NDBs werden seit ungefähr neunzehnhundertneununddreißig genutzt. Die Vorlesung nennt vier Anwendungen. Erstens der Anflug auf die Station, das sogenannte Homing: Man hält die Station einfach vorne, also bei relativer Peilung null. Zweitens markieren NDBs Luftstraßen. Drittens die Ortsbestimmung: Eine einzelne Peilung liefert nur eine Standlinie. Irgendwo auf dieser Linie befinden wir uns. Peilen wir eine zweite Station, erhalten wir eine zweite Standlinie, und ihr Schnittpunkt ist unser Ort. Schon ein kleiner Peilfehler verschiebt die Linien, und aus dem Punkt wird ein kleines Fehlerviereck. Viertens dienen NDBs als zusätzliche Markierungspunkte bei Instrumentenanflügen.

## 27_06 — Schweigekegel und Fehlerquellen

Duration: 65
Visual: e27_errors
### Animation

Seitenansicht: Mast mit Schweigekegel (30–40° gegen die Senkrechte), ein Flugzeug überfliegt die Station und der Hinweis „Peilung unzuverlässig“ erscheint. Danach direkte Welle und an der Ionosphäre reflektierte Welle; rechts die Fehlerliste.

### Voice-over

Direkt über der Station gibt es einen Bereich, in dem die Peilung unzuverlässig ist: den Schweigekegel. Laut Vorlesung reicht er ungefähr dreißig bis vierzig Grad gegen die senkrechte Senderachse. Beim Überflug ist die Anzeige deshalb unzuverlässig, bis das Flugzeug den Kegel wieder verlassen hat. Weitere Fehlerquellen: Wellen, die an der Ionosphäre reflektiert werden, überlagern sich mit der direkten Welle. An Küsten und über Gelände wird die Ausbreitung verändert. Leitfähige Teile der Flugzeugstruktur verändern das Feld in der Nähe der Antenne; deshalb muss die Anlage nach dem Einbau kalibriert werden. Auch die Schräglage im Kurvenflug verfälscht die Peilung. Und wie schon gesagt: Bei Seitenwind zeigt die Längsachse nicht in Richtung des Kurses über Grund.

## 27_07 — Entfernung aus der Peilungsänderung

Duration: 96
Visual: e27_distance
### Animation

Station seitlich der Flugbahn; Peillinien fünf Grad vor und hinter der Querlinie (Winkel vergrößert gezeichnet); das Flugzeug fliegt die Strecke v·t; Herleitung der Näherung Schritt für Schritt.

### Voice-over

Eine Peilung allein liefert keine Entfernung. Mit einem Trick geht es trotzdem. Wir fliegen geradeaus, die Station liegt seitlich. Wir stoppen die Zeit, während sich die Peilung insgesamt um etwa zehn Grad ändert, also von fünf Grad vor bis fünf Grad hinter der Querlinie. In dieser Zeit t fliegen wir mit der Geschwindigkeit v eine kurze Strecke. Bei v in Knoten und t in Sekunden sind das v mal t durch dreitausendsechshundert Seemeilen. Aus Sicht der Station ist diese Strecke ungefähr ein Kreisbogen mit dem Radius c, der gesuchten Entfernung. Für kleine Winkel gilt: Bogen gleich Radius mal Winkel im Bogenmaß. Zehn Grad sind ungefähr null Komma eins sieben Radiant, grob ein Sechstel. Also ist die Strecke ungefähr c durch sechs. Umgestellt ergibt sich c in Seemeilen ungefähr gleich t in Sekunden mal v in Knoten durch sechshundert. Bei hundert Knoten wird daraus einfach: Entfernung gleich Zeit durch sechs. Diese Näherung gilt nur für diese Geometrie. Bei anderer Flugrichtung, Seitenwind oder größeren Winkeln braucht ihr die vollständige Trigonometrie.

## 27_08 — Kontrollfrage: Wie weit ist das NDB?

Duration: 61
Visual: e27_quiz
### Animation

Aufgabe einblenden, Denkpause, Lösung mit der Kurzform und der allgemeinen Form; zweite Frage zur einzelnen Standlinie.

### Voice-over

Zeit für eine Kontrollfrage. Ihr fliegt mit hundert Knoten geradeaus, ein NDB liegt querab. Die Peilung ändert sich in neunzig Sekunden um zehn Grad, von fünf Grad vor bis fünf Grad hinter der Querlinie. Wie weit ist die Station entfernt? Haltet das Video kurz an. Die Lösung: Bei hundert Knoten gilt c gleich t durch sechs. Neunzig durch sechs ergibt fünfzehn Seemeilen. Mit der allgemeinen Form: neunzig mal hundert durch sechshundert, ebenfalls fünfzehn. Und eine zweite Frage zum Nachdenken: Warum liefert eine einzige Peilung keinen Standort? Weil sie nur eine Standlinie festlegt. Für einen Ort braucht ihr eine zweite Peilung zu einer anderen Station oder eine Entfernung.

## 27_09 — Nächste Folge: VOR

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal schauen wir uns an, wie ein Drehfunkfeuer mit zwei Dreißig-Hertz-Signalen jedem Ort ringsum seine eigene Richtung mitteilt.
