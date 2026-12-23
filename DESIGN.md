# Design rules

Every scene, intro, teaser and new episode follows these rules. The code lives in `engine/core.py` and `engine/ch00.py`; the constants in `engine/common.py` are the single source of truth for colours.

## Look
- **Background:** dark `#101820` with the **checkered grid** (faint `NumberPlane`, lines `#344958` at 35 % opacity). `LectureScene.construct` adds it to every scene automatically, so do not add another one and do not hide it.
- **Colours:** text `FG #E9F0F5`, secondary text `MUTED #9CAFBF`, accents `X #58B8E8` (blue), `Y #FFCF66` (yellow), `Z #E98491` (pink), `GREEN #67D9AB`. Blue/yellow/pink also mean the x/y/z axes (roll/pitch/yaw) in the axis scenes. Use no other colours.
- **Style:** flat, schematic, outline-first: coloured strokes (3–5 px), fills at ~30 % opacity. Drawings are schematic and not to scale; say so in the voice-over where it matters. No external images, clip art or fonts: everything is drawn in Manim.
- **Layout:** title at the top (`self.heading`), footer `TSF / <scene id> · Technische Systeme im Flugzeug` at the bottom, content in between. Illustration left, text/steps right (`self.steps`). Keep 0.35 units of margin to the frame edge.
- **Language:** all on-screen text and narration is German. Code, comments and docs are English.

## Structure of a lesson
1. **Intro `00_00`** (about 19 s, with music) is prepended to every lesson by `render.py assemble` (use `--no-intro` to skip).
2. The scenes of the lesson.
3. **Teaser scene** (last scene, visual `teaser`, 12 s): one spoken sentence about the next lesson. It doubles as the YouTube end screen: a 16:9 frame labelled "Nächste Folge" (left) and, on the right, the SpyMiner logo (`spyminer_logo`, black on a light badge; the only black in the course) with one circle per website link (`SITE_LINKS` in `engine/common.py`, currently spyminer.dev/lectures/tsf). After upload, put the end-screen elements over them in YouTube Studio ("video" on the frame, "link" on each circle) for the whole 12 s.

## Motion and timing
- Every animation goes through `self.a(...)` and every pause through `self.cue(fraction)` / `self.at(seconds)`, so the scene ends exactly at its `Duration`.
- Typical times: fade-in 0.65–1.15 s, drawing 1.5–2 s, arrows 0.4–0.5 s. One idea at a time; reveal steps in the order the narration says them.
- Arrows run from the edge of one box to the edge of the next (see `v_roadmap`); they must never start or end inside a box or miss their target.
- Zooms/tunnels use `LectureScene.tunnel`, never `set_opacity(1)`, which turns outline shapes into solid fills.

## Sound
- Music is optional per scene: put `videos/<episode folder>/music/<scene id>.wav` next to the voice-over. `assemble` plays it at full level without narration and at 30 % under it.
- The intro theme is synthesised by `tools/make_intro_music.py` (original, no licensing). Third-party music needs a licence that covers YouTube; record the attribution in the video description.

## Pitfalls we already hit
- `Scene.duration` is overwritten by Manim; the target length is `self.total`.
- Do not run two animations that modify the same mobject at once (e.g. `FadeIn` + `Indicate`): the object can stay invisible.
- Equations need LaTeX: `export PATH=/Library/TeX/texbin:$PATH` (macOS) plus `dvisvgm`.
