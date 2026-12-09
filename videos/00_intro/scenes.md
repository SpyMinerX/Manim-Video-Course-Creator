# 00 · Was ist dieser Kurs?

Quelle: [TSF Kapitel 1](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex) · Eigenständiges Lehrskript.

## 00_00 — Technische Systeme im Flugzeug

Duration: 19
Visual: intro_title

### Animation

Flugzeug fliegt ein; Zoom durch sechs technische Systeme mit ihren Gleichungen (Pitotrohr, Höhenmesser, Kreisel, Kompass, GNSS, Radar); Zoom zurück zum Flugzeug; Titel und Name SpyMiner. Musik: videos/00_intro/music/00_00.wav (tools/make_intro_music.py).

### Voice-over

Technische Systeme im Flugzeug. Vom Messwert zum Verständnis.

## 00_01 — Wie kennt ein Flugzeug seinen Zustand?

Duration: 24
Visual: hook

### Animation

Flugzeugsilhouette; nacheinander Geschwindigkeit, Höhe und Richtung als geometrische Größen hervorheben.

### Voice-over

Ein Flugzeug bewegt sich durch einen dreidimensionalen Raum. Aber woher weiß es eigentlich, wie schnell es fliegt, in welche Richtung es sich bewegt und wie hoch es ist? Hinter diesen scheinbar einfachen Fragen stecken Druckmessung, Mechanik, Geometrie und Signalverarbeitung. Genau diese Zusammenhänge wollen wir in dieser Reihe verstehen.

## 00_02 — Sieben Kapitel, ein Zusammenhang

Duration: 31
Visual: roadmap

### Animation

Sieben Themen entlang eines visuellen Pfades einblenden; die Kette vom Sensor zum Zustand zeigen.

### Voice-over

Wir beginnen mit der Geometrie des Flugzeugs und der Navigation. Danach leiten wir die Funktionsweise barometrischer Instrumente her, betrachten Kreisel und bauen daraus das Verständnis für Inertialnavigation auf. Anschließend kommen Flugplanung, Funknavigation, Satellitennavigation und Radar. Wir werden dabei nicht nur fragen, was ein Instrument anzeigt, sondern wie es zu dieser Anzeige kommt.

## 00_03 — Vom Messsignal zur Information

Duration: 22
Visual: pipeline

### Animation

Messgröße → Modell → Rechnung → Interpretation; abschließender Kurstitel.

### Voice-over

In jeder Folge starten wir mit einem physikalischen Problem. Daraus entwickeln wir ein Modell, leiten die wichtigsten Gleichungen her und wenden sie auf ein Beispiel an. Die Mitschrift dient als Nachschlagewerk. Haltet das Video ruhig an und rechnet selbst mit. Vorher noch ein paar Worte dazu, wie dieser Kurs funktioniert.


## 00_04 — Für wen ist dieser Kurs?

Duration: 41
Visual: course_audience

### Animation

Drei Karten nacheinander: Zielgruppe, Vorwissen (Trigonometrie, Vektoren, Mechanik), Ziel (Anzeigen verstehen und herleiten).

### Voice-over

Dieser Kurs richtet sich an Studierende der Luftfahrttechnik und an alle, die verstehen wollen, wie ein Flugzeug seinen eigenen Zustand misst. An Vorwissen braucht ihr nicht viel: Trigonometrie, ein wenig Vektorrechnung und die Grundlagen der Mechanik, also Kraft, Masse und Beschleunigung. Alles, was darüber hinausgeht, leiten wir gemeinsam her. Am Ende sollt ihr bei jedem Instrument erklären können, welche physikalische Größe es misst, welches Modell dahintersteckt und wo seine Grenzen liegen.

## 00_05 — Woher kommen die Inhalte?

Duration: 36
Visual: course_source

### Animation

Mitschrift als Dokumentsymbol, Pfeil zu Skript, Pfeil zu Videobild mit Gitter; Hinweis: Mitschrift ist Grundlage, Vorlesungsunterlagen bleiben maßgeblich.

### Voice-over

Grundlage der ganzen Reihe ist meine Mitschrift zur Vorlesung Technische Systeme im Flugzeug. Aus ihr entsteht für jede Folge ein eigenes Skript, und daraus entstehen die Animationen. Alle Grafiken sind selbst gezeichnet und bewusst schematisch, also nicht maßstäblich. Formeln, Zahlenwerte und Beispiele stammen aus der Mitschrift. Die Videos ersetzen die Vorlesung nicht. Wenn sich etwas widerspricht, gelten immer die offiziellen Unterlagen eurer Lehrveranstaltung.

## 00_06 — Wie eine Folge aufgebaut ist

Duration: 43
Visual: course_structure

### Animation

Zeitleiste aus sechs Blöcken mit Pfeilen: Intro, Frage, Modell und Herleitung, Rechenbeispiel, Kontrollfrage, Ausblick.

### Voice-over

Jede Folge hat denselben Aufbau. Nach dem kurzen Intro steht eine konkrete Frage, zum Beispiel: Wie misst ein Fahrtmesser die Geschwindigkeit? Dann bauen wir ein Modell auf und leiten die Gleichungen Schritt für Schritt her. Danach rechnen wir ein Beispiel mit Zahlen aus der Mitschrift. Zum Schluss kommt eine Kontrollfrage, mit der ihr prüfen könnt, ob ihr den Kern verstanden habt. Ganz am Ende zeigt ein kurzer Ausblick, worum es in der nächsten Folge geht.

## 00_07 — So lernt ihr am meisten

Duration: 42
Visual: course_howto

### Animation

Checkliste mit vier Punkten wird abgehakt: Anhalten, Mitrechnen, Skizzen nachzeichnen, Kontrollfragen beantworten.

### Voice-over

Ein paar Tipps, damit ihr möglichst viel mitnehmt. Haltet das Video an, sobald eine Kontrollfrage erscheint, und beantwortet sie, bevor ihr weiterschaut. Rechnet die Beispiele selbst mit, am besten mit Stift und Papier. Zeichnet die Skizzen nach, denn wer eine Skizze selbst zeichnen kann, hat das Prinzip verstanden. Und schaut die Folgen ruhig mehrmals an: Die Reihenfolge der Kapitel baut aufeinander auf, vom Flugzeug selbst bis zum Radar. Los geht es mit den Grundlagen.

## 00_08 — Nächste Folge: Bauteile und Steuerflächen

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Als Nächstes schauen wir uns an, aus welchen Bauteilen ein Flugzeug besteht und wie Steuerflächen aus einer Luftströmung gezielte Drehmomente machen.
