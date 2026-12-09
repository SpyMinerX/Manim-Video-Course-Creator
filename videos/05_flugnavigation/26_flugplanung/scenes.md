# 26 · Flugplanung

Quelle: [TSF Kapitel 5](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/05_flugnavigation.tex) und [Orthodromenkurse](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01b_orthodromen_kurse.tex) · Eigenständiges Lehrskript.

## 26_01 — Die Planungskette

Duration: 61
Visual: e26_chain

### Animation

Kästen erscheinen nacheinander und werden mit Pfeilen verbunden: Koordinaten → Entfernung → rwK → Winddreieck → OM · dev → Kompasskurs; von der Entfernung nach unten zur Flugzeit t = s / GS; unten Koppelnavigation als Pfeilkette.

### Voice-over

In dieser Folge führen wir alles zu einer Flugplanung zusammen. Die Mitschrift beschreibt die Aufgabe so: Positionsbestimmung, Kartenbezug und Kursrechnung werden zu einer gemeinsamen Navigationsaufgabe. Die Kette sieht so aus. Aus den Koordinaten von Start und Ziel folgt die Entfernung, entweder mit dem Kartenmaßstab gemessen oder als Großkreisentfernung berechnet. Dazu kommt der rechtweisende Kurs, gemessen am örtlichen Meridian. Das Winddreieck liefert Vorhaltewinkel und Groundspeed und damit den rechtweisenden Steuerkurs. Ortsmissweisung und Deviation machen daraus den Kompasskurs, den der Pilot tatsächlich steuert. Aus Entfernung und Groundspeed folgt schließlich die Flugzeit. Im Flug prüft ihr den Fortschritt mit Koppelnavigation: Richtung, Geschwindigkeit und vergangene Zeit ergeben fortlaufend die aktuelle Position.

## 26_02 — Großkreisentfernung, kurz wiederholt

Duration: 73
Visual: e26_distance

### Animation

Erdquerschnitt mit zwei Radiusvektoren, Mittelpunktswinkel σ und hervorgehobenem Bogen s; rechts die Formel aus der Mitschrift, s = R_E σ, Hinweise Bogenmaß und R_E = 6378,137 km.

### Voice-over

Für die rechnerische Entfernung betrachtet die Flugnavigation Großkreiswege auf der kugelförmig angenäherten Erde. Die Herleitung kennt ihr aus Folge sechs; hier nur das Werkzeug. Aus den beiden Positionen Phi eins, Lambda eins und Phi zwei, Lambda zwei liefert der sphärische Kosinussatz den Mittelpunktswinkel Sigma. Er ist der Arkuskosinus von Sinus Phi eins mal Sinus Phi zwei plus Kosinus Phi eins mal Kosinus Phi zwei mal Kosinus von Lambda zwei minus Lambda eins. Die Strecke ist s gleich R E mal Sigma. Dabei gibt es zwei Fallen. Erstens muss Sigma im Bogenmaß vorliegen, bevor ihr mit dem Radius multipliziert. Zweitens müsst ihr Breite und Länge eindeutig unterscheiden und Minuten vorher in Dezimalgrad umrechnen. Für die Kugelnäherung verwendet die Mitschrift R E gleich sechstausenddreihundertachtundsiebzig Komma eins drei sieben Kilometer.

## 26_03 — Nürnberg nach Hof: die Entfernung

Duration: 93
Visual: e26_nue_hof

### Animation

Schematisches Gradnetz 49°–51° N, 10,5°–12,5° E; EDDN und EDQM als Punkte, Verbindungslinie wird gezeichnet; rechts Koordinaten, Dezimalgrad, σ in Grad und Radiant, s in km und NM.

### Voice-over

Unser Beispielflug führt von Nürnberg, E D D N, nach Hof, E D Q M. Die Koordinaten stehen in Grad und Dezimalminuten. Nürnberg liegt bei neunundvierzig Grad neunundzwanzig Komma neun zwei Minuten Nord und elf Grad null vier Komma sechs neun Minuten Ost. Hof liegt bei fünfzig Grad siebzehn Komma drei drei Minuten Nord und elf Grad einundfünfzig Komma drei null Minuten Ost. In Dezimalgrad ergibt das für Nürnberg ungefähr neunundvierzig Komma vier neun acht sieben und elf Komma null sieben acht zwei Grad, für Hof fünfzig Komma zwei acht acht acht und elf Komma acht fünf fünf null Grad. Eingesetzt in den Kosinussatz liefert das einen Mittelpunktswinkel Sigma von etwa null Komma neun drei fünf drei Grad oder null Komma null eins sechs drei zwei vier Radiant. Mal R E ergibt das etwa hundertvier Komma eins Kilometer, also rund sechsundfünfzig Komma zwei Seemeilen. Ihr kennt die Rechnung aus der Übung in Folge sechs; jetzt wird sie zum ersten Baustein unserer Planung.

## 26_04 — Der Kurs auf kurzer Strecke

Duration: 90
Visual: e26_short_course

### Animation

Rechtwinkliges Dreieck Nürnberg–Hof: Nordschenkel 47,4 NM, Ostschenkel 30,0 NM, Hypotenuse 56,1 NM; Kurswinkel gegen Nord ≈ 32°; Hinweis „Näherung für kurze Strecken“.

### Voice-over

Für die Planung brauchen wir außerdem den rechtweisenden Kurs. Auf der Karte würdet ihr ihn am Meridian messen. Für eine so kurze Strecke können wir ihn auch mit den Werkzeugen aus Folge fünf abschätzen, indem wir die Umgebung näherungsweise als eben betrachten. Die Breitendifferenz beträgt null Komma sieben neun Grad. Das sind siebenundvierzig Komma vier Bogenminuten und damit siebenundvierzig Komma vier Seemeilen nach Norden. Die Längendifferenz von null Komma sieben sieben sieben Grad rechnen wir mit der Abweitung bei der mittleren Breite von knapp fünfzig Grad um: sechzig mal null Komma sieben sieben sieben mal Kosinus neunundvierzig Komma neun Grad ergibt etwa dreißig Seemeilen nach Osten. Der Kurs ist der Winkel dieses Dreiecks gegen Nord: Arkustangens von dreißig durch siebenundvierzig Komma vier, also etwa zweiunddreißig Grad. Die Hypotenuse ergibt sechsundfünfzig Komma eins Seemeilen, passend zur Großkreisrechnung. Für lange Strecken funktioniert diese Näherung nicht mehr, denn dort ändert sich der Kurs entlang der Orthodrome. Das sehen wir als Nächstes.

## 26_05 — Langstrecke: Anfangs- und Endkurs

Duration: 93
Visual: e26_jfk_lhr

### Animation

Schematische Mercator-Skizze: Orthodrome JFK–LHR als Bogen, Loxodrome als Gerade; an Start und Ziel lokale Meridiane mit Kurspfeilen; rechts Δλ, φ_m, Konvergenz c, loxodromischer Kurs, Anfangs- und Endkurs.

### Voice-over

Ganz anders auf einer Langstrecke. Nehmen wir New York J F K nach London Heathrow. Die geografische Längendifferenz beträgt vierundsiebzig Komma eins sieben fünf Grad, die mittlere geografische Breite sechsundvierzig Komma null fünf sieben Grad. Mit der Näherung für die Meridiankonvergenz aus Folge fünf, c ungefähr Delta Lambda mal Sinus Phi m, erhalten wir etwa dreiundfünfzig Komma vier null neun Grad. Den loxodromischen Kurs, also den konstanten Kurswinkel der Loxodrome, gibt die Musterrechnung mit siebenundsiebzig Komma neun drei Grad an. In der dort verwendeten vereinfachten Kurskonvergenz werden Anfangs- und Endkurs der Orthodrome symmetrisch um die Hälfte der Konvergenz verschoben. Der Anfangskurs ist etwa siebenundsiebzig Komma neun drei minus sechsundzwanzig Komma sieben, also einundfünfzig Komma zwei drei Grad. Der Endkurs ist entsprechend etwa hundertvier Komma sechs drei Grad. Die Orthodrome startet also nach Nordosten und fliegt am Ziel etwas südlich von Ost. Der Steuerkurs einer Orthodrome ändert sich entlang des Großkreisbogens relativ zum örtlichen Meridian. Die Winkel sind Modellwerte der Kugel- und Konvergenznäherung.

## 26_06 — Hin und zurück ist nicht dasselbe

Duration: 86
Visual: e26_direction

### Animation

Zeichnerisches Beispiel der Mitschrift: A bei 30° N, 10° W und B bei 50° N, 11° E zwischen zwei konvergierenden Meridianen; Großkreisstrecke und Kursgleiche; Nordpfeile an A und B; dann Rückflug-Pfeil an B mit Endkurs + 180°.

### Voice-over

Daraus folgt eine wichtige Regel: Anfangskurs, Endkurs und konstanter loxodromischer Kurs dürfen nicht ohne Angabe der Richtung gleichgesetzt werden. Die Mitschrift zeigt dazu ein zeichnerisches Beispiel mit A bei dreißig Grad Nord und zehn Grad West und B bei fünfzig Grad Nord und elf Grad Ost. Zwischen den beiden Meridianen sind eine Großkreisstrecke und eine davon abweichende Kursgleiche eingezeichnet, also die Loxodrome. Die Kurswinkel werden jeweils an der örtlichen Nordrichtung gemessen, am Start also an einem anderen Meridian als am Ziel. Wer von B zurück nach A fliegt, startet deshalb nicht mit dem Anfangskurs plus hundertachtzig Grad, sondern mit dem Endkurs der Hinroute plus hundertachtzig Grad. Für unser Beispiel von London nach New York wären das etwa hundertvier Komma sechs plus hundertachtzig, also zweihundertvierundachtzig Komma sechs Grad, und nicht zweihunderteinunddreißig Komma zwei. Bei der Loxodrome ist der Rückkurs dagegen einfach der Hinkurs plus hundertachtzig Grad, weil ihr Kurswinkel konstant ist.

## 26_07 — Komplette Planung Nürnberg–Hof

Duration: 103
Visual: e26_plan

### Animation

Links schematische Strecke EDDN–EDQM mit Windpfeilen aus 300°, Flugzeug mit vorgehaltener Nase fliegt auf der Kurslinie; rechts die Planungsschritte von der Entfernung bis zum Kompasskurs und der Flugzeit.

### Voice-over

Jetzt planen wir den Flug von Nürnberg nach Hof vollständig. Aus der Mitschrift haben wir die Entfernung von sechsundfünfzig Komma zwei Seemeilen; den rechtweisenden Kurs haben wir eben mit etwa zweiunddreißig Grad abgeschätzt. Für den Rest wählen wir Übungswerte: T A S hundert Knoten, Wind aus dreihundert Grad mit zwanzig Knoten und eine Ortsmissweisung von drei Grad Ost. Der Wind kommt fast genau von links. Die Querkomponente ist zwanzig mal Sinus von achtundachtzig Grad, also knapp zwanzig Knoten nach rechts. Der Vorhaltewinkel ist etwa elf Komma fünf Grad, der rechtweisende Steuerkurs also zweiunddreißig minus elf Komma fünf gleich zwanzig Komma fünf Grad. Für die Groundspeed ist a rund achtundneunzig Knoten, dazu kommen null Komma sieben Knoten Rückenwindanteil, zusammen etwa achtundneunzig Komma sieben Knoten. Die Flugzeit ist sechsundfünfzig Komma zwei durch achtundneunzig Komma sieben Stunden, also etwa vierunddreißig Minuten. Ziehen wir die Ortsmissweisung ab, erhalten wir den missweisenden Steuerkurs von siebzehn Komma fünf Grad. Laut Deviationstabelle beträgt die Deviation zwischen Nord und dreißig Grad minus eins. Der Kompasskurs ist damit siebzehn Komma fünf plus eins, also etwa achtzehn Komma fünf Grad.

## 26_08 — Kontrollfrage: Rückflug und Flugzeit

Duration: 82
Visual: e26_quiz

### Animation

Links ein Großkreisbogen mit Meridianen, an denen der Kurswinkel von Start zu Ziel wächst; rechts zwei Fragen, Pause, Antworten.

### Voice-over

Zum Abschluss zwei Fragen. Erstens: Warum ist bei J F K nach London der Endkurs größer als der Anfangskurs, und mit welchem Kurs beginnt der Rückflug? Zweitens: Wie lange dauert unser Flug nach Hof ohne Wind, wenn die Groundspeed gleich der T A S von hundert Knoten ist? Haltet das Video an. Zu Frage eins: Die Orthodrome schneidet die Meridiane unter wechselnden Winkeln, weil die Meridiane zwischen Start und Ziel konvergieren. Auf dem Weg nach Osten wächst der Kurswinkel deshalb von etwa einundfünfzig auf etwa hundertfünf Grad. Der Rückflug beginnt mit dem Endkurs plus hundertachtzig Grad, also bei rund zweihundertvierundachtzig Komma sechs Grad. Zu Frage zwei: sechsundfünfzig Komma zwei Seemeilen durch hundert Knoten sind null Komma fünf sechs zwei Stunden, also knapp vierunddreißig Minuten. Der fast reine Seitenwind hat uns also nur rund eine halbe Minute gekostet, obwohl er einen großen Vorhaltewinkel verlangt.

## 26_09 — Nächste Folge: NDB und ADF

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Bisher kamen Kurs und Position aus Karte und Rechnung. Ab dem nächsten Kapitel zeigen uns Funkfeuer den Weg, beginnend mit NDB und ADF.
