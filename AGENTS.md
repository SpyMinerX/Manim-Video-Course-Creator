# Agent guide

Tool that turns `.course` files into narrated Manim videos. It serves many courses, so **nothing about a single course belongs in the code**: titles, author, language and links come from the course's `course.json`.

- **To write or change a course:** follow [COURSE_FORMAT.md](COURSE_FORMAT.md) and [DESIGN.md](DESIGN.md). Loaded courses are in `courses/<id>/` (git-ignored): scripts in `videos/**/scenes.md`, own animations in `engine/*.py`.
- **To change the tool:** see [README.md](README.md) for the layout and all commands.

## Commands
```
python render.py import examples/pendulum.course
python render.py --course pendulum check
python render.py --course pendulum render 01_02 --quality preview --backend local [--force]
python tools/recorder/server.py
python -m unittest discover tests          # with the Python in .venv
```
`render.py` picks up `.venv` and `.tools/TinyTeX` by itself. macOS: `export PATH=/Library/TeX/texbin:$PATH`. Keep the default Cairo renderer; `--renderer opengl` drops labels.

## Rules for changes
- Engine: `common.py` (colours, helpers, `META`), `core.py` (timing, heading, footer), `builtin.py` (visuals drawn from data), `scenes.py` (entry point, loads the course's own visuals). Existing courses use the names in `common.py` and `core.py`: do not rename or remove any.
- The format, the built-in visuals and their description belong together: change `course.py`, `COURSE_FORMAT.md` and `tests/test_format.py` in one go. Files of version 1 must stay loadable. `examples/pendulum.course` equals the example in the guide.
- Never delete or overwrite recordings and takes, also not when a course is updated.
- Never commit `courses/`, `*-full.course`, renders or voice-over recordings.
