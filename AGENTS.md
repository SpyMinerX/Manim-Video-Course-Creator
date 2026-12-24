# Agent guide

Tool that turns `.course` files into narrated Manim videos. It serves many courses, so **nothing about a single course belongs in the code**: titles, author, language and links come from the course's `course.json`.

- **To write or change a course:** follow [COURSE_FORMAT.md](COURSE_FORMAT.md) and [DESIGN.md](DESIGN.md). Loaded courses are in `courses/<id>/` (git-ignored): scripts in `videos/**/scenes.md`, own animations in `engine/*.py`.
- **To change the tool:** see [README.md](README.md) for the layout and all commands.

## Commands
```
python render.py import examples/pendulum.course
python render.py --course pendulum check
python render.py --course pendulum render 01_02 --quality preview [--force]
python main.py                                  # the app
python -m unittest discover tests          # with the Python in .venv
```
`render.py` picks up `.venv` and `.tools/TinyTeX` by itself. macOS: `export PATH=/Library/TeX/texbin:$PATH`. Keep Manim's Cairo renderer; OpenGL drops labels.

## Rules for changes
- `main` and `release` are protected: work on a branch and open a pull request to `main`. How versions are published is in [CONTRIBUTING.md](CONTRIBUTING.md).
- App: `app/` (page and server; `window.py` shows the page in the web view of the system and is a process of its own; all scripts of the page share one space for names), `edit.py` (every change from the editor goes through `edit.apply`, which checks the whole course first), `jobs.py` (queue, previews), `paths.py` (`HERE` = program files, read-only when packaged; `ROOT` = user data). The editor's forms come from the `.schema` of the checkers in `course.VISUALS`; a new visual also needs `TYPES` and `START` in `app/write.js`.
- The app is also shipped packaged: use `paths.program()`/`paths.python()` for programs and never write below `HERE`. New Python packages go into `packaging/requirements.txt` or `requirements.txt`, and `packaging/smoke.py` must pass. `update.py` finds installers by the file names that `packaging/` gives them: change both together. With the secrets `MACOS_CERT_P12`, `MACOS_CERT_PASSWORD`, `APPLE_ID`, `APPLE_TEAM_ID` and `APPLE_APP_PASSWORD` the build signs and notarises the macOS app, without them it stays unsigned.
- Engine: `common.py` (colours, helpers, `META`), `core.py` (timing, heading, footer), `builtin.py` (visuals drawn from data), `scenes.py` (entry point, loads the course's own visuals). Existing courses use the names in `common.py` and `core.py`: do not rename or remove any.
- The format, the built-in visuals and their description belong together: change `course.py`, `COURSE_FORMAT.md` and `tests/test_format.py` in one go. Files of version 1 must stay loadable. `examples/pendulum.course` equals the example in the guide.
- Never delete or overwrite recordings and takes, also not when a course is updated or a scene is deleted. Never renumber scene IDs: recordings belong to them.
- Never commit `courses/`, `*-full.course`, renders or voice-over recordings.
