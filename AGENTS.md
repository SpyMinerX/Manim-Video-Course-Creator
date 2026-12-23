# Agent guide

Manim video course "Technische Systeme im Flugzeug" (German). Read this first.

- **Design rules (mandatory):** [DESIGN.md](DESIGN.md): look, colours, checkered background, intro in every lesson, teaser, timing, sound and known pitfalls. Follow it for every scene or episode you create or change.
- **Project overview and scene scripts:** [README.md](README.md), `videos/**/scenes.md` (script, `Duration`, `Visual` per scene), animations in `engine/chNN.py`, CLI in `render.py`.

## Commands (macOS, local backend)
```
export PATH=/Library/TeX/texbin:$PWD/.venv/bin:$PATH
python render.py check                                   # validate scripts
python -m unittest tests.test_course                     # scene counts etc.
python render.py render 00_00 --quality preview --backend local [--force]
python render.py assemble 01 --quality preview           # prepends the intro 00_00
python tools/make_intro_music.py                         # regenerate the intro theme
```

## Commands (Windows, local backend)
`render.py` picks up `.venv` and `.tools/TinyTeX` by itself.
```
python render.py render 00 --quality final --backend local --jobs 8
python tools/recorder/server.py                          # voice-over recorder (teleprompter, takes, cutting)
python -m unittest tests.test_course tests.test_recorder tests.test_format
```
Keep the default Cairo renderer: `--renderer opengl` drops labels and is not faster (see README).

## Rules for changes
- Adding or removing a scene changes the counts in `tests/test_course.py` and the numbers in the README; update both.
- Scene IDs are `<episode>_<nn>` and the visual method is `v_<visual>`. Engine layout: `engine/common.py` (colours, helpers), `engine/core.py` (timing, heading, footer), `engine/builtin.py` (visuals drawn from data), `engine/scenes.py` (entry point, loads the course's visuals), `engine/chNN.py` (one class per chapter; `ch00.py`: episode 00, intro, teaser). Put new visuals in the chapter's file.
- Chapter agents: the brief is `.claude/agents/chapter-author.md`; the lecture notes in `~/Documents/Uni/THI/Mitschriften/FFI-TSF/kapitel/` are the source of truth.
- `common.py`, `core.py`, `builtin.py`, `course.py`, `render.py` and the recorder serve every course: keep TSF texts out of them (they come from `course.json`). Changes to the `.course` format or the built-in visuals go into `course.py`, `COURSE_FORMAT.md` and `tests/test_format.py` together.
- `tsf.course` is a snapshot of the folders. After changing scripts, visuals or music: `python render.py export tsf.course`.
- Never commit `renders/`, `.work/`, `*-full.course` or voice-over recordings (they are git-ignored).
