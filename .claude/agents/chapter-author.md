---
name: chapter-author
description: Writes and animates one chapter of the TSF video course (scene scripts + Manim visuals) from the lecture notes. Give it the chapter number, episode list and source files.
---

# Chapter author brief

You write one chapter of the German Manim video course "Technische Systeme im Flugzeug". All paths are relative to the project root.

## Read first
1. `AGENTS.md` and `DESIGN.md` (mandatory look, colours, grid background, timing, pitfalls).
2. One finished episode as a style model: `videos/01_grundlagen/05_koordinaten/scenes.md` and `videos/01_grundlagen/06_orthodrome/scenes.md`, plus their visual methods in `engine/ch01.py` and `engine/ch00.py` (`v_globe`, `v_dms`, `v_departure`, `v_nm_derivation`, `v_dot_derivation`, `v_datum_demo`, `v_teaser`) and the helpers in `engine/common.py`.
3. `VIDEO_VERZEICHNIS.md` for the planned episode titles and content.
4. Your chapter's sources in the lecture notes: `~/Documents/Uni/THI/Mitschriften/FFI-TSF/kapitel/` (LaTeX). Also check `anhang_formeln_und_lernfragen.tex`, `abbildungen_neu.tex`, `abbildungen_technik.tex` and `diagramme.tex` for material on your topics.

## Source of truth
- The lecture notes are the only source of facts, formulas, numbers, sign conventions and terminology. Do not invent values, examples or claims. If you add an explanation that is not in the notes (e.g. an intuitive picture), it must be physically correct and must not contradict the notes.
- Use the formulas exactly as in the notes (same symbols, same form). Worked examples should use numbers from the notes.
- If the notes mark something as not exam-relevant or historical, say so in the narration.
- Cover everything in your source files that belongs to your episodes; the episode list is a guideline, so move or split topics if the notes suggest a better order.

## What to produce (only these files; do not touch any other file)
- `engine/chNN.py`: the class `ChNN` already exists (empty). Add all visual methods `v_<visual>(self)` for your chapter. Import helpers via `from common import *` (already there). Add chapter-specific helpers as module functions in this file. Prefix visual names with the episode, e.g. `v_e07_isa_curve`, so names never clash with other chapters.
- One folder per episode: `videos/<chapter folder>/<ep>_<slug>/scenes.md` plus an empty `voiceover/.gitkeep`. Replace the chapter's placeholder `README.md` with a short overview listing the episodes.
- Do NOT edit `engine/scenes.py`, `engine/core.py`, `engine/builtin.py`, `engine/common.py`, other chapters' files, `render.py`, `tests/`, `README.md`, `DESIGN.md`, `AGENTS.md` or `VIDEO_VERZEICHNIS.md`. Note anything that needs changing there in your final report.

## scenes.md format (parsed by render.py; follow it exactly)
```
# 07 · Die Normalatmosphäre

Quelle: [TSF Kapitel 2](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/02_barometrische_instrumente.tex) · Eigenständiges Lehrskript.

## 07_01 — <Szenentitel>

Duration: 45
Visual: e07_gas_law

### Animation

<Storyboard in German, one short paragraph.>

### Voice-over

<Narration in German.>
```
- The heading separator is an em dash ` — `. `Duration` is an integer of at least 10 seconds. `Visual` is `[a-z_0-9]+` and must match a `v_<visual>` method. Every method you write must be used by at least one scene.
- Scene IDs `<ep>_01`, `<ep>_02`, … in order.

## Narration style
- German, spoken, student-friendly "ihr"-form as in chapter 1. Explain why, not only what; derive formulas step by step; include worked examples and a short check question ("Kontrollfrage") per episode.
- Write numbers and formula symbols as they are spoken ("neunundvierzig Komma vier", "Rho", "Delta h"), as in chapter 1, so the text works for text-to-speech.
- Pace: words × 60 / Duration between 95 and 125 per scene (aim for ~105). Set each `Duration` from the word count.
- Length: 6–8 minutes per episode is a guideline, not a limit. Make episodes as long as the material needs (5–15 min); split very long topics across scenes rather than speeding up.
- **Last scene of every episode is the teaser**: `Visual: teaser`, `Duration: 12`, title `Nächste Folge: <title of the next episode>`, one spoken sentence (about 20–24 words) that makes the viewer curious about the next episode. The last episode of the chapter teases the first episode of the next chapter (titles in `VIDEO_VERZEICHNIS.md`).

## Visual style (see DESIGN.md)
- Every scene already gets the grid background, title and footer from `LectureScene.construct`; your method draws only the content.
- Use `self.a(...)` for every animation, `self.cue(fraction)` to sync with the narration, `self.steps([...])` for bullet/text reveals on the right. Illustration left, text right. Equations via `eq(r'...')` (LaTeX), text via `txt(...)`, sizes like chapter 1.
- Colours only from `common.py`. Outline style, no external images.
- Arrows must connect edges exactly; labels must not overlap drawings or each other; everything stays inside the frame (x within ±6.8, y between −3.4 and +3.0 to keep clear of title and footer).
- Each scene should show something moving that matches the narration (diagrams that build up, curves being drawn, vectors adding, needles turning), not just text.

## Verify (required)
```
cd /Users/spyminer/Documents/Programing/FFI-TSF-Video-Course
export PATH=/Library/TeX/texbin:$PWD/.venv/bin:$PATH
python render.py check
python render.py render <scene id> --quality preview --backend local --force
ffmpeg -v error -y -ss <seconds> -i renders/preview/<ep>/<scene id>.mp4 -frames:v 1 .work/<your chapter>_tmp/<name>.png   # then look at the PNG with the Read tool
```
Rendering is optional: only render a scene when you need to check something (a layout you are unsure about, a LaTeX formula that might fail, a bug). Final renders are done centrally. `python render.py check` must pass. Never run `render all`, `assemble all` or `--force` on scenes outside your chapter; other agents are rendering in parallel. Put temporary files under `.work/<your chapter>_tmp/`.

## Final report
List the episodes and scenes (ID, title, duration), total runtime, which source sections each episode covers, anything from the notes you left out and why, and changes needed in files you were not allowed to edit.
