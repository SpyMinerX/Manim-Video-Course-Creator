# Manim Video Course Creator

Turn a script into narrated, animated lecture videos. Based on [Manim Community](https://www.manim.community/).

One app, four steps:

1. **Write** the script, choose the animations and set the timing, with a preview of every scene.
2. **Record** the voice-over with a teleprompter that shows video and text together.
3. **Cut** the takes: best take per line, trimming, noise removal.
4. **Render** the finished videos.

No animation code is needed: there are 11 ready-made animations (points, cards, flow chart, formula, calculation, graph, table, diagram, quiz, title, end screen). Own Manim animations in Python are possible.

## Install

Download the latest version from **[Releases](../../releases/latest)**. Python, Manim, FFmpeg and LaTeX are included.

- **Windows:** run `VideoCourseCreator-…-Windows-Setup.exe`. No administrator needed. The program is not signed, so Windows may warn: *More info → Run anyway*. If your antivirus program removes the app, restore it from the quarantine there, allow it and report it as a false alarm.
- **macOS 15 or newer:** open the `.dmg` for your chip (Apple Silicon or Intel) and drag the app to *Applications*. The app is signed and notarised by Apple.

The app has its own window. It uses the web view that belongs to the system (WebView2 on Windows, WebKit on macOS), no browser has to be installed. If the window cannot be shown, the app opens in the browser. With *Settings → Use the browser instead of this window* you can choose that yourself. Your courses are in the folder `Video Course Creator` in your home folder. Updating or removing the app does not touch them.

**Updates:** the app looks for a new version whenever you open it and once a day, downloads it from the Releases page and checks its checksum. A button at the top right installs it: on Windows the app restarts by itself, on macOS drag the new app to *Applications*. Switch the automatic download off in the menu **Settings**. Nothing about you or your courses is sent.

## Open, save, close

- The app starts with a page where you open a `.course` file, create a course or choose one that is on this computer. Nothing is opened by itself.
- **Save** (Ctrl+S) writes the course to its file. The first time it asks for a place, and whether recordings and videos should be in the file.
- **File → Save as …** writes it to another file.
- **Close course** leads back to the start page. If the file does not have your last changes, the app asks before it closes the course or the window. Rendering goes on when the window is closed. Your work is also kept in the folder `courses/`, even if you do not save the file.
- If a file has another version of a course than this computer, the app asks which one to use. Recordings stay in both cases.

## Writing

- Chapters, episodes, scenes and course settings are all in the window.
- *Length follows the text* sets the duration of a scene from its text and your reading speed.
- *Appears: with line 2* shows a part of the picture when that line is spoken.
- **Timing:** drag the spoken lines and the parts of the picture to their time, or use the arrow keys. What belongs to a line moves with it; with Shift all later lines move too. Drag the first line to the right to let the animation go first. The other lines move along, with Shift only the first one moves. The white line sets the end of the scene. In own animations the times in the code change.
- **Preview picture** shows the end of the scene, **Preview video** the whole scene. Both work before saving.
- *Own animation (Python)* opens the Manim code of a scene. A course file from someone else that contains code asks once before it is run.
- The symbols in the scene list show voice-over and video: outline = missing, green = done, yellow = the scene changed since. Changing a scene never deletes a recording, not even deleting the scene.
- Alternatively an AI agent can turn an existing script into a course file: **More → Copy guide for an AI agent** ([guide](COURSE_FORMAT.md)).

## Rendering

- **Make video** renders what is missing or outdated and puts the episode together with voice-over and music. You can go on writing meanwhile. Rendering pauses while you record.
- *Draft* is quick, *Final* is 1080p. The videos are in `courses/<id>/renders/<quality>/<episode>/`, with a CSV of all scene times; **Show file** opens the folder.
- If a scene fails, the reason is shown and the other scenes are finished.

## Recording

- Choose the microphone and channel in the menu **Settings**, or with the button next to the level meter. A two-channel interface such as a Focusrite appears as one device; "Input 1" and "Input 2" are its sockets. Recorded is 48 kHz, 24 bit, mono.
- **Space** starts after a countdown and goes to the next line, **↑** repeats a line, **Esc** stops. In German courses the teleprompter moves on by itself when a line has been read.
- While recording only the video, the text and the time scale are shown. In the menu **View** you can put the text under or next to the video and change the sizes. If the first line starts later (*Timing* above), the text stays dimmed and counts down until it is your turn.
- The time scale shows how long each line should take (Plan) and how long yours took (green as planned, blue faster, pink slower).
- **Cut:** choose the best take per line, trim edges, select an "um" in the waveform and press Delete. Drag a line in the time scale to its place, or move it to its planned time with one click. Ctrl+Z undoes.
- **Clean up** (menu **Settings**) removes background noise, and in German courses also single key clicks. The original recording is kept.
- **Save voice-over** writes the file that is used for the video. Recordings made elsewhere work too: put them at `courses/<id>/videos/…/voiceover/<scene id>.wav` (or FLAC, M4A, MP3).
- Deleted takes are kept in the folder `deleted` next to the takes.

## Course files

| File | Contains | Made with |
|---|---|---|
| `.course`, text only | scripts, animations, music | **Save as …**, `render.py export`, or an agent |
| `.course`, full | the same plus voice-overs, takes and videos (a renamed ZIP) | **Save as …**, or `render.py export --full` |

- Loaded courses live in `courses/<id>/`. This folder is not part of the repository. The folder is the working copy, a `.course` file is a snapshot.
- Opening a newer version keeps all recordings and saves the old scripts in `backups/`. Existing recordings are never overwritten. A full file only replaces the videos of scenes that the new version changed.
- Deleted takes and temporary files are not exported.
- Loading runs no code, but **previewing and rendering run the Python code in the file**. The app asks once per file; only agree for files you trust.

## Run from source

You need Python 3.11 or 3.12, FFmpeg and LaTeX with `dvisvgm`.

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
python app\setup_audio.py      # once: speech recognition and noise filter, both offline
python main.py                 # opens http://127.0.0.1:8790; --window opens it as a window
```

macOS and Linux: [install the Manim dependencies](https://docs.manim.community/en/stable/installation.html), then the same with `python3 -m venv .venv` and `.venv/bin/python`. A portable TinyTeX in `.tools/TinyTeX` is found automatically; it also needs the packages in [packaging/tex-packages.txt](packaging/tex-packages.txt). From source, courses are in `courses/` in this folder; the variable `COURSE_HOME` chooses another place.

### Command line

Everything also works without the window:

```sh
python render.py import FILE.course [--update]     # load a course, or replace the scripts of a loaded one
python render.py courses                           # loaded courses
python render.py list | check                      # scenes | validate
python render.py render TARGET                     # all, chapter1, 01 (episode) or 01_02 (scene)
python render.py assemble TARGET --voice-lufs -16
python render.py export [FILE] [--full]
```

- Put `--course ID` before the command if more than one course is loaded.
- `--quality preview|medium|final`. Only changed scenes are rendered; `--force` renders all. Logs: `courses/<id>/.work/<quality>/<scene>.log`.
- `assemble --encoder nvenc` encodes on an NVIDIA card. The app uses it by itself if it works.
- `render --backend docker` uses the image `manimcommunity/manim:v0.19.0` instead of a local Manim.

### Build the app

```sh
python -m pip install -r packaging/requirements.txt
python packaging/build.py --version 1.0.0          # also tests the result; Windows needs Inno Setup
```

GitHub Actions does the same for Windows and both kinds of Mac ([build.yml](.github/workflows/build.yml)): a tag such as `v1.2.0` on the branch `release` publishes a version, a manual run only builds.

## Project layout

```text
main.py                starts the app
app/                   the page (HTML, JavaScript) and its local server, sound processing
edit.py                changes made in the editor
jobs.py                render queue and previews
update.py              finds, downloads and starts new versions of the packaged app
render.py              rendering, assembling, command line
course.py              .course format: reading, checking, writing
paths.py               where program files, tools and courses are
engine/                Manim: colours and helpers, timing, built-in animations
packaging/             app build, installer, smoke test
COURSE_FORMAT.md       guide for AI agents
DESIGN.md              look and timing of all videos
examples/, tests/      example course, python -m unittest discover tests
courses/<id>/          loaded courses (not in the repository)
```

## License

Free to use, change and share, but **not to sell** and **not for training AI**: see [LICENSE.md](LICENSE.md). The courses and videos you make with the app are yours. The bundled programs have [their own licenses](packaging/THIRD_PARTY.md).

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [Code of conduct](CODE_OF_CONDUCT.md)
