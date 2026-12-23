# Design rules

Every scene of every course follows these rules. The code lives in `engine/core.py` and `engine/builtin.py`; the constants in `engine/common.py` are the single source of truth for colours.

## Look
- **Background:** dark `#101820` with the **checkered grid** (faint `NumberPlane`, lines `#344958` at 35 % opacity). `LectureScene.construct` adds it to every scene automatically, so do not add another one and do not hide it.
- **Colours:** text `FG #E9F0F5`, secondary text `MUTED #9CAFBF`, accents `X #58B8E8` (blue), `Y #FFCF66` (yellow), `Z #E98491` (pink), `GREEN #67D9AB`. In drawings with axes, blue, yellow and pink are x, y and z. Use no other colours.
- **Style:** flat, schematic, outline-first: coloured strokes (3–5 px), fills at ~30 % opacity. Drawings are schematic and not to scale; say so in the voice-over where it matters. No external images, clip art or fonts: everything is drawn in Manim.
- **Layout:** title at the top (`self.heading`), footer `<label> / <episode number> · <course title>` at the bottom (no scene number), content in between. Illustration left, text/steps right (`self.steps`). Keep 0.35 units of margin to the frame edge.
- **Language:** on-screen text and narration use the language of the course. Code, comments and docs are English.

## Structure of an episode
1. **Intro** (optional): the scene named by `intro` in the course is prepended to every other episode by `render.py assemble` (`--no-intro` skips it).
2. The scenes of the episode.
3. **Teaser** (last scene, visual `teaser`, about 12 s): one spoken sentence about the next episode. It doubles as the YouTube end screen: a 16:9 frame on the left and one circle per entry in `links` on the right. After the upload, put the end-screen elements over them in YouTube Studio ("video" on the frame, "link" on each circle).

## Motion and timing
- Every animation goes through `self.a(...)` and every pause through `self.cue(fraction)` / `self.at(seconds)`, so the scene ends exactly at its `Duration`.
- Typical times: fade-in 0.65–1.15 s, drawing 1.5–2 s, arrows 0.4–0.5 s. One idea at a time; reveal steps in the order the narration says them.
- Arrows run from the edge of one box to the edge of the next (use `self.box_arrow`); they must never start or end inside a box or miss their target.
- Zooms/tunnels use `LectureScene.tunnel`, never `set_opacity(1)`, which turns outline shapes into solid fills.

## Sound
- Music is optional per scene: `courses/<id>/videos/<episode folder>/music/<scene id>.wav`. `assemble` plays it at full level without narration and at 30 % under it.
- Third-party music needs a licence that covers YouTube; record the attribution in the video description.

## Pitfalls we already hit
- `Scene.duration` is overwritten by Manim; the target length is `self.total`.
- Do not run two animations that modify the same mobject at once (e.g. `FadeIn` + `Indicate`): the object can stay invisible.
- Equations need LaTeX: `export PATH=/Library/TeX/texbin:$PATH` (macOS) plus `dvisvgm`.
