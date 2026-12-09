# TSF · Animierte Vorlesung

Eigenständige, deutschsprachige Hochschul-Videoreihe zu **Technische Systeme im Flugzeug**. Mathematisch-visuelle Erklärweise mit eigenen Manim-Grafiken, angelehnt an die Idee intuitiver mathematischer Animationen. Keine Zugehörigkeit zu 3Blue1Brown oder zur Hochschule wird behauptet.

## Laufzeit und Lehrformat

Vierzig Lehrfolgen in sieben Kapiteln (je etwa 5–12 Minuten, zusammen 5:56:44) plus das Einführungsvideo „Was ist dieser Kurs?“ (4:30). Die 379 Szenen ergeben 6:01:14 Soll-Laufzeit; jede Lehrfolge beginnt beim Zusammenfügen zusätzlich mit dem Intro (0:19). Gesprochenes Tempo ca. 100–105 Wörter pro Minute für die Lehrfolgen einschließlich Denkpausen; tatsächliche Laufzeit hängt von der Aufnahme ab. Die zusätzlichen Szenen zeigen konkrete Rechenbeispiele, Herleitungen und physikalische Zusammenhänge.

## Quickstart (Docker, empfohlen)

Installiere Python 3.10+, Docker Desktop/Engine und FFmpeg (inkl. `ffprobe`, beide im PATH). Starte Docker. Alle Befehle im Ordner ausführen, in dem `render.py` liegt. Unter Windows ggf. `py` statt `python` verwenden.

```sh
python render.py check
python render.py list
python render.py render 00_01 --quality preview
python render.py render 00 --quality preview
python render.py assemble 00 --quality preview
```

Das erste Kommando mit Docker lädt bei Bedarf das Manim-Image `manimcommunity/manim:v0.19.0`. Es enthält Manim und die LaTeX-Abhängigkeiten. Der Python-Wrapper benötigt keine pip-Pakete. FFmpeg wird beim Zusammenfügen auf dem Host benötigt. Unter Windows Docker für Linux-Container nutzen. Bei einem Volume- oder Berechtigungsfehler siehe [offizielle Docker-Anleitung](https://docs.manim.community/en/stable/installation/docker.html).

**Ergebnis:** `renders/preview/00/00_complete.mp4` und `00_complete.csv` mit Szenen-IDs, Zeitmarken und Sprechertext. Noch ohne Ton, solange keine Sprachaufnahmen vorhanden sind.

## Lokal statt Docker

[Manim CE installieren](https://docs.manim.community/en/stable/installation.html) (inkl. Cairo, Pango, LaTeX und dvisvgm). Python 3.11 oder 3.12 ist für die hier festgelegte Version eine gute Wahl. In einer virtuellen Umgebung:

```sh
python -m pip install -r requirements.txt
manim --version
python render.py render 00_01 --backend local --quality preview
```

## Sprachaufnahme und Schnitt

1. Öffne `videos/00_intro/scenes.md` und rendere eine Vorschau.
2. Schaue jede Szene an, während du den Abschnitt **Voice-over** einsprichst. Nimm in OBS, Audacity, Reaper oder DaVinci Resolve auf. Export als WAV, vorzugsweise 48 kHz, ohne Musik. Kurze Pausen an Anfang und Ende erleichtern den Schnitt.
3. Speichere die Aufnahme pro Szene nach ID, z. B. `videos/00_intro/voiceover/00_01.wav`. WAV, FLAC, M4A und MP3 werden akzeptiert. Verwende pro ID nur eine Datei.
4. Füge Bild und Ton zusammen:

```sh
python render.py assemble 00 --quality preview --require-voice
```

Ohne `--require-voice` fügt das Programm bei fehlender Sprachaufnahme Stille ein. Kürzere Aufnahmen werden mit Stille ergänzt. Längere Aufnahmen werden nicht abgeschnitten: Das letzte Bild wird gehalten. Für eine genauere Synchronisierung passe `Duration:` in der jeweiligen Markdown-Szene an deine Sprachaufnahme an, rendere sie mit `--force` neu und erstelle den Zusammenschnitt erneut. Interne Animationen orientieren sich an relativen Zeitpunkten der Szenendauer. Für präzises Timing innerhalb eines Satzes die `cue()`-Zeitpunkte in `engine/scenes.py` ändern oder im Schnittprogramm nacharbeiten. Die Markdown-Animationsbeschreibung ist ein Storyboard, kein frei interpretierbarer Animationscode.

## Rendern

```sh
# Nur ein Video (Flugzeugachsen)
python render.py render 02 --quality preview
python render.py assemble 02 --quality preview

# Ein ganzes Kapitel (chapter1 … chapter7; jede Folge beginnt mit dem Intro 00_00)
python render.py render chapter2 --quality final
python render.py assemble chapter2 --quality final --require-voice

# Alles inklusive Intro
python render.py render all --quality final
python render.py assemble all --quality final
```

`preview` entspricht Manim -ql, `medium` -qm, `final` -qh (1080p60 bei Manim 0.19). Beim Zusammenfügen werden Clips auf 30 fps normalisiert, damit sie problemlos mit AAC-Ton zusammengefügt werden können. `renders/final/<Video-ID>/<Video-ID>_complete.mp4` ist die fertige Datei; die CSV enthält tatsächliche Schnittzeiten. Mit `--force` wird eine vorhandene Szene neu gerendert.

## Ordnerstruktur

```text
README.md
VIDEO_VERZEICHNIS.md              # Gesamtplanung der sieben Kapitel
render.py                        # CLI: list, check, render, assemble
requirements.txt
engine/common.py                  # Farben und Zeichenhelfer
engine/scenes.py                  # LectureScene, Folge 00, Intro, Teaser
engine/ch01.py … ch07.py          # Visuals je Kapitel
tools/make_intro_music.py         # synthetische Intro-Musik
videos/
  00_intro/scenes.md
  00_intro/voiceover/
  01_grundlagen/
    01_bauteile/scenes.md
    02_achsen/scenes.md
    03_avionik/scenes.md
    04_kompass/scenes.md
    05_koordinaten/scenes.md
    06_orthodrome/scenes.md
    ... jeweils voiceover/
  02_barometrie/07_normalatmosphaere/ … 12_variometer_fehler/
  03_kreisel/13_drehimpuls/ … 16_kreiselhorizont/
  04_ins/17_messgroessen/ … 22_ecef_ned/
  05_flugnavigation/23_luftfahrtkarten/ … 26_flugplanung/
  06_funknavigation/27_ndb_adf/ … 34_dgps_sbas_gbas/
  07_radar/35_primaerradar/ … 40_slar_sar/
renders/                          # automatisch erstellt
.work/                            # Manim-Zwischendateien
```

Die Markdown-Szenen enthalten stabile Szenen-ID, Titel, Soll-Dauer in Sekunden, eine Visual-ID, Animationsbeschreibung und ausformulierten Sprechertext. Um eine weitere Szene hinzuzufügen, kopiere eine Szene, vergib eine neue ID und implementiere eine Methode `v_<visual>` in der Kapiteldatei `engine/chNN.py`. Gestaltungsregeln: [DESIGN.md](DESIGN.md). Neue Episoden brauchen eine eindeutige zweistellige Nummer in der ersten Markdown-Zeile. `python render.py check` kontrolliert Zuordnung, doppelte IDs und fehlende Texte. Bei visuellen Fehlern direkt die Python-Szene bearbeiten.

## Gestaltungsregeln

- 16:9, dunkles Blau-Grau, helle Formeln, keine fremden Logos.
- Blau, Gelb und Rosa sind in Körperkoordinaten fest x, y und z zugeordnet; Grün betont gemessene Größen oder Ergebnisse. Farbmarkierungen immer mit Text oder Symbol koppeln.
- Eine Frage pro Szene; zunächst Bild, dann Definition und Rechnung. Keine statischen Textwände.
- Alle Flugzeuggrafiken, Anzeigen und Erdmodelle sind schematische Lehrbilder, keine zertifizierten Instrumente oder operationellen Flugplanungswerkzeuge.
- Formeln und Zahlenbeispiele folgen dem Stand der Mitschrift; Kartenbezug und Vorzeichen werden explizit genannt. Die Darstellung der Abplattung ist überhöht.
- Vor Veröffentlichung die eigene Mitschrift und die Rechte an fremden Folien prüfen. Diese Grafiken sind neu konstruiert und enthalten keine übernommenen Folienbilder. Quellen in der YouTube-Beschreibung angeben.

## Quellen und Status

- [FFI-TSF: main.tex](https://github.com/SpyMinerX/FFI-TSF/blob/main/main.tex)
- [Kapitel 1: Grundlagen, Avionik und Navigation](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/01_grundlagen_avionik_navigation.tex)
- [Formeln und Lernfragen](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/anhang_formeln_und_lernfragen.tex)
- [Manim CE](https://docs.manim.community/en/stable/)

Validierung dieser Fassung: Markdown-Zuordnung, Python-Syntax, ausgewählte Zahlenrechnungen sowie FFmpeg-Zusammenschnitt mit synthetischen Testclips geprüft. Manim selbst konnte im Erstellungscontainer mangels Manim/Docker und nativer Cairo/Pango-Entwicklungsbibliotheken nicht ausgeführt werden. Daher sind die eigentlichen Manim-Renders noch lokal zu prüfen (zuerst 00_01). Keine fertigen gerenderten Lehrvideos oder Sprachaufnahmen enthalten. Geplante Kapitel 2–7 haben noch keine Implementierung.
