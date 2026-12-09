# Agent guide

Manim video course "Technische Systeme im Flugzeug" (German). Read this first.

- **Design rules (mandatory):** [DESIGN.md](DESIGN.md): look, colours, checkered background, intro in every lesson, teaser, timing, sound and known pitfalls. Follow it for every scene or episode you create or change.
- **Project overview and scene scripts:** [README.md](README.md), `videos/**/scenes.md` (script, `Duration`, `Visual` per scene), animations in `engine/scenes.py`, CLI in `render.py`.

## Commands (macOS, local backend)
```
export PATH=/Library/TeX/texbin:$PWD/.venv/bin:$PATH
python render.py check                                   # validate scripts
python -m unittest tests.test_course                     # scene counts etc.
python render.py render 00_00 --quality preview --backend local [--force]
python render.py assemble 01 --quality preview           # prepends the intro 00_00
python tools/make_intro_music.py                         # regenerate the intro theme
```

## Rules for changes
- Adding or removing a scene changes the counts in `tests/test_course.py` and the numbers in the README; update both.
- Scene IDs are `<episode>_<nn>` and the visual method is `v_<visual>`. Engine layout: `engine/common.py` (colours, helpers), `engine/scenes.py` (`LectureScene` core, episode 00, intro, teaser), `engine/chNN.py` (one mixin class per chapter 1–7). Put new visuals in the chapter's file.
- Chapter agents: the brief is `.claude/agents/chapter-author.md`; the lecture notes in `~/Documents/Uni/THI/Mitschriften/FFI-TSF/kapitel/` are the source of truth.
- Never commit `renders/`, `.work/` or voice-over recordings (they are git-ignored).
