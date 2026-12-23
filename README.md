# Manim Video Course Creator

Turn a script into narrated, animated lecture videos. Based on [Manim Community](https://www.manim.community/).

1. **Write:** an AI agent turns your script into one `.course` file ([guide for the agent](COURSE_FORMAT.md)).
2. **Record:** a browser recorder with teleprompter, takes, cutting and noise removal.
3. **Render:** Manim draws the animations, FFmpeg adds voice and music.

No animation code is needed: there are 11 ready-made visuals (steps, cards, flow, formula, derivation, plot, table, diagram, quiz, title, teaser). Own Manim animations are possible.

## Setup

You need Python 3.11 or 3.12, FFmpeg (with `ffprobe`) and LaTeX with `dvisvgm`.

Windows:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
python tools\recorder\setup_audio.py     # once: speech recognition and noise filter, both offline
```

macOS and Linux: [install the Manim dependencies](https://docs.manim.community/en/stable/installation.html), then the same with `python3 -m venv .venv` and `.venv/bin/python`.

`render.py` finds `.venv` and a portable TinyTeX in `.tools/TinyTeX` by itself. TinyTeX also needs: `tlmgr install standalone preview doublestroke setspace rsfs relsize ragged2e fundus-calligra microtype wasysym physics dvisvgm jknapltx wasy babel-english babel-german mathastext cbfonts-fd xcolor everysel`.

Without a local Manim, `render` uses Docker (`manimcommunity/manim:v0.19.0`), which is the default. Add `--backend local` for the local installation.

## Quick start

```sh
python tools/recorder/server.py          # opens http://127.0.0.1:8790 (Chrome or Edge)
```

Click **Try the example**, or **Load course …** for your own file. **Copy agent guide** gives you the text to paste into an AI agent together with your script. If a file has mistakes, you get a list to hand back to the agent.

Then render the videos:

```sh
python render.py --course pendulum render all --quality final --backend local --jobs 8
python render.py --course pendulum assemble all --quality final --voice-lufs -16
```

The result is `courses/pendulum/renders/final/01/01_complete.mp4`, plus a CSV with scene times.

## Recording

- Choose the microphone and channel. A two-channel interface such as a Focusrite appears as one device; "Input 1" and "Input 2" are its sockets. Recorded is 48 kHz, 24 bit, mono.
- **Space** starts after a countdown and goes to the next line, **↑** repeats a line, **Esc** stops. In German courses the teleprompter moves on by itself when a line has been read.
- The time scale shows how long each line should take (Plan) and how long yours took (green as planned, blue faster, pink slower).
- **Cut takes:** choose the best take per line, trim edges, select an "um" in the waveform and press Delete, change pauses. Ctrl+Z undoes.
- **Clean up** removes background noise, and in German courses also single key clicks. The original recording is kept.
- **Save voice-over** writes the file that `assemble` uses. Recordings made elsewhere work too: put them at `courses/<id>/videos/…/voiceover/<scene id>.wav` (or FLAC, M4A, MP3).
- Deleted takes are kept in the folder `deleted` next to the takes.

## Course files

| File | Contains | Made with |
|---|---|---|
| `.course`, text only | scripts, animations, music | an agent, `render.py export`, or the recorder |
| `.course`, full | the same plus voice-overs, takes and videos (a renamed ZIP) | `render.py export --full`, or the recorder |

- Loaded courses live in `courses/<id>/`. This folder is not part of the repository. The folder is the working copy, a `.course` file is a snapshot.
- Loading a newer version keeps all recordings and saves the old scripts in `backups/`. Existing recordings and videos are never overwritten.
- Deleted takes and temporary files are not exported.
- Loading runs no code, but **rendering runs the Python code in the file**. Only render files you trust.

## Commands

```sh
python render.py import FILE.course [--update]     # load a course, or replace the scripts of a loaded one
python render.py courses                           # loaded courses
python render.py list | check                      # scenes | validate
python render.py render TARGET                     # all, chapter1, 01 (episode) or 01_02 (scene)
python render.py assemble TARGET
python render.py export [FILE] [--full]
```

- Put `--course ID` before the command if more than one course is loaded.
- `--quality preview|medium|final` (final is 1080p). `--force` renders existing scenes again, needed after a script or animation changed.
- `--jobs N` renders N scenes at once. This helps most, because Manim draws on the CPU. Logs: `courses/<id>/.work/<quality>/<scene>/render.log`.
- `assemble --encoder nvenc` encodes on an NVIDIA card. FFmpeg 9 needs driver 610 or newer; with older drivers the FFmpeg from `imageio-ffmpeg` is used.
- `--renderer opengl` draws on the GPU but loses some labels. For experiments only.

## Project layout

```text
render.py              command line: import, check, render, assemble, export
course.py              .course format: reading, checking, writing
COURSE_FORMAT.md       guide for AI agents
DESIGN.md              look and timing of all videos
engine/                Manim: colours and helpers, timing, built-in visuals
tools/recorder/        recorder (browser page and local server)
examples/              example course
tests/                 python -m unittest discover tests
courses/<id>/          loaded courses (not in the repository)
```
