# Write a `.course` file

You are an AI agent. The user gives you a script, notes or a topic for one or more lecture videos. Turn it into **one `.course` file**. The user loads that file into the app Video Course Creator (teleprompter for the voice-over) and a renderer (Manim animations, 1920×1080). You do not need any other file, tool or repository.

A `.course` file is plain **UTF-8 JSON** with the ending `.course`. (The app can also save a ZIP variant with recordings and videos. Never write that one yourself. If you are given one, the script is the file `course.json` inside it.)

## How to deliver it

- If you can write files, build the data as a Python dict and save it with `json.dump(data, f, ensure_ascii=False, indent=1)`. This gets all escaping right.
- If you can only answer in chat, output the complete JSON in one code block and nothing after it. No comments, no trailing commas, no "…" for left-out parts. If it will not fit in one answer, make a smaller course and say which part is missing.
- **Backslashes:** in JSON every backslash is written twice. LaTeX `\frac{a}{b}` becomes `"\\frac{a}{b}"`. A single `\f`, `\t`, `\n`, `\r` or `\b` silently destroys the formula.
- If the user comes back with a list of problems from the app, fix them all and deliver the whole file again with the same `id`. Existing recordings are kept.

## Structure

```
course → chapters → episodes (one video each) → scenes (one picture and its spoken text each)
```

### Course

| Field | Required | Meaning |
|---|---|---|
| `format` | yes | always `"course"` |
| `version` | yes | always `1` |
| `id` | yes | short name: `a-z`, `0-9`, `-`. Never change it later, the recordings belong to it |
| `title` | yes | shown in the footer of every scene |
| `language` | yes | two letters: `"de"`, `"en"`, … All spoken and displayed text uses this language |
| `author`, `tagline` | no | shown on title and end screens |
| `footer` | no | short label at the start of the footer, for example `"BIO"` |
| `links` | no | up to two pairs `["label", "address"]` for the end screen |
| `wpm` | no | speaking speed in words per minute, 60 to 260. Default 150. Ask the user, or leave it out |
| `intro` | no | ID of a scene that is put in front of every other episode, for example `"00_00"` |
| `chapters` | yes | list, see below |
| `python` | no | own animations, see the last section |
| `music` | no | leave it out |

### Chapter, episode, scene

| Object | Fields |
|---|---|
| Chapter | `id` (two digits as text, `"01"`), `title`, `episodes`. Chapter `"00"` is for a general introduction to the course |
| Episode | `id` (two digits, **unique in the whole course**, keep counting across chapters), `title`, `scenes`, optional `note` (sources, not shown) |
| Scene | `id` (`<episode>_<two digits>`: `"01_01"`, `"01_02"`), `title`, `visual`, `animation`, `voice`, optional `duration` |

- `title` (scene): the heading on screen, up to about 45 characters.
- `voice`: exactly what is spoken. Text, or a list of texts with one entry per paragraph.
- `visual`: one of the built-in visuals below, or the name of an own animation.
- `animation`: one or two sentences for the speaker about what is on screen. Write the word `Pause` in it if the viewer gets time to think after a question.
- `duration`: whole seconds, at least 10. **Leave it out** and it is computed from the text. Set it only to give an animation more time.

No other fields are allowed. Lines in `voice`, `animation` and `note` must not start with `#`.

## Writing the spoken text

- Write for the ear: short sentences, one idea each, direct address. Every sentence becomes one line on the teleprompter that can be recorded again on its own, so end each with `.`, `!` or `?`.
- Spell out what is said: "x squared", "nine point eight one metres per second squared". No symbols, LaTeX, Markdown, brackets or URLs in `voice`.
- Do not write pause marks. Pauses come from punctuation, paragraphs and questions.
- Keep a scene between 15 and 60 seconds (about 30 to 130 words). Split longer ones. An episode is usually 4 to 10 minutes.
- Stay with the facts of the user's script. Do not invent numbers, sources or quotes. Check every calculation. Tell the user about mistakes you find.
- Good order for an episode: question or example, picture, definition, formula, worked example, quiz, summary, teaser for the next episode.

## Built-in visuals

`"visual": {"type": "…", …}`. No code needed; prefer these. The parts appear one after the other, spread over the scene.

**Shared parts**
- *item*: a text `"Water boils"`, or an object with either `"text"` or `"math"` (LaTeX) plus optional `"color"` and `"at"`.
- `color`: `"blue"`, `"yellow"`, `"green"`, `"pink"`, `"white"`, `"muted"`. Use one colour for one meaning.
- `at`: when the part appears, from `0` (start of the scene) to `1` (end). Set it to match the sentence that talks about it; values must rise. Leave it out for even spacing.
- `math` is LaTeX math mode without `$`. Words inside need `\\text{…}`. Units: `9.81\\,\\mathrm{m/s^2}`.

| `type` | Fields | Use it for |
|---|---|---|
| `title` | optional `title`, `subtitle`, `author` | opening screen |
| `steps` | `items`: 1–8 items | short list, summary |
| `cards` | `cards`: 2–4 of `{title, lines: 1–5 items, color?, at?}` | comparison |
| `flow` | `boxes`: 2–8 items, 1–3 words each | process, cause and effect |
| `formula` | `math`; optional `terms`: 1–5 of `{math, text, color?, at?}`, `color` | formula and its symbols |
| `derivation` | `lines`: 1–6 of `{math, note?, color?, at?}` | calculation step by step, the last line is the result |
| `plot` | `x` and `y`: `[min, max, step]`, `curves`: 1–4 of `{expr, label?, color?, at?}`; optional `xlabel`, `ylabel`, `points`: 1–6 of `{x, y, label?, color?, at?}` | graph of a function |
| `table` | `headers`: 1–6 texts, `rows`: 1–7 lists with the same number of texts | overview |
| `diagram` | `nodes`: 1–12 of `{id, x, y, text or math, color?, at?}`; optional `edges`: 1–20 of `{from, to, label?, color?, at?}` | structure, network |
| `quiz` | `question`, `answer`: 1–5 items; optional `answer_at` (default 0.55) | question, thinking time, answer |
| `teaser` | `next`: text such as `"Next: Acids"` | last scene of an episode, end screen |

- `expr` is a formula in `x` with `+ - * / **`, `pi`, `e` and `sin cos tan asin acos atan sinh cosh tanh exp sqrt log log10 abs floor ceil min max`. Example: `"2*exp(-x/3)"`. `log` is the natural logarithm. `expr` is not LaTeX.
- `plot`: at most 10 to 12 steps per axis.
- `diagram`: positions from `x` −5.5 to 5.5 and `y` −2.6 to 2.3, centre is `0, 0`. Leave at least 3.2 between neighbours in a row and 1.6 between rows.
- On-screen text is short. The voice explains, the picture shows. Never put the spoken text on screen.

## Complete example

```json
{
 "format": "course",
 "version": 1,
 "id": "pendulum",
 "title": "Physics in Five Minutes",
 "language": "en",
 "author": "Example Author",
 "footer": "PHY",
 "wpm": 150,
 "chapters": [
  {
   "id": "01",
   "title": "Oscillations",
   "episodes": [
    {
     "id": "01",
     "title": "The simple pendulum",
     "scenes": [
      {
       "id": "01_01",
       "title": "What sets the pace?",
       "visual": {"type": "flow", "boxes": ["Pull aside", "Let go", "Gravity pulls back", {"text": "Swing", "color": "green"}]},
       "animation": "Four boxes appear one after the other: pull aside, let go, gravity, swing.",
       "voice": ["Pull a small weight on a string to the side and let go. Gravity pulls it back, it overshoots, and the game starts again.", "But what decides how long one swing takes?"]
      },
      {
       "id": "01_02",
       "title": "The period",
       "visual": {"type": "formula", "math": "T = 2\\pi\\sqrt{\\frac{l}{g}}", "terms": [{"math": "T", "text": "period in seconds"}, {"math": "l", "text": "length of the string"}, {"math": "g", "text": "gravitational acceleration"}]},
       "animation": "The formula for the period, then its three symbols.",
       "voice": "For small swings, the period is two pi times the square root of length over gravity. T is the time for one full swing. L is the length of the string. G is the gravitational acceleration. The mass does not appear at all."
      },
      {
       "id": "01_03",
       "title": "Try it yourself",
       "visual": {"type": "quiz", "question": "The string becomes four times as long. What happens to the period?", "answer": [{"math": "\\sqrt{4} = 2"}, "One swing takes twice as long."], "answer_at": 0.6},
       "animation": "The question, a bar for the thinking time, then the answer. Pause after the question.",
       "voice": ["Now it is your turn. The string becomes four times as long. What happens to the period?", "The square root of four is two. So one swing takes twice as long."]
      },
      {
       "id": "01_04",
       "title": "The swing",
       "visual": "pendulum_swing",
       "animation": "A pendulum swings from side to side.",
       "voice": "Watch it closely. In the middle it is fastest, and at both ends it stands still for a moment. That is the pattern of every oscillation."
      }
     ]
    }
   ]
  }
 ],
 "python": {
  "oscillations.py": [
   "from common import *",
   "",
   "class Oscillations:",
   "    def v_pendulum_swing(self):",
   "        top = point(0, 2.2)",
   "        angle = ValueTracker(0.5)",
   "        def bob():",
   "            a = angle.get_value()",
   "            return top + 4 * point(np.sin(a), -np.cos(a))",
   "        string = always_redraw(lambda: line(top, bob(), MUTED))",
   "        ball = always_redraw(lambda: Circle(radius=0.3, color=X, fill_opacity=0.3).move_to(bob()))",
   "        self.a(FadeIn(string), FadeIn(ball), t=0.8)",
   "        rest = self.total - self.elapsed - 0.5",
   "        n = max(1, round(rest / 2.5))",
   "        for i in range(n):",
   "            self.a(angle.animate.set_value(-0.5 if i % 2 == 0 else 0.5), t=rest / n)"
  ]
 }
}
```

## Own animations (optional)

Only when a drawing or a movement explains something that no built-in visual can show, and only if you know Manim Community 0.19. Scenes without working code can be recorded, but not rendered.

- `python` maps a file name (`a-z`, `0-9`, `_`, ending in `.py`; not `common.py`, `core.py`, `builtin.py`, `scenes.py`) to the code as a **list of lines**. Indent with spaces. LaTeX in code: `"        f = eq(r'\\frac{a}{b}')"`.
- Start the file with `from common import *` (this includes `from manim import *` and `np`). Write one class without a base class. A method `v_<name>(self)` belongs to the scene with `"visual": "<name>"`. Names are unique in the course.
- The renderer draws the background grid, the title and the footer. Do not add them. Do not write a `Scene` class or `construct`.
- Never use `self.play` or `self.wait`. Use these, so the scene ends exactly on time:

| Call | Meaning |
|---|---|
| `self.a(anim, …, t=1.15)` | play animations together for `t` seconds |
| `self.cue(0.4)` | wait until 40 % of the scene |
| `self.at(12)` | wait until second 12 |
| `self.total`, `self.elapsed` | length of the scene and time used so far |
| `self.steps([mobjects], pos=RIGHT*3.2, width=6)` | show a list step by step |
| `self.box_arrow(p, q, half_width, half_height)` | arrow between two equal boxes centred at `p` and `q` |
| `txt("text", size=34, color=FG)`, `eq(r"\frac{a}{b}", size=42, color=FG)` | text, formula |
| `fit(mobject, width)` | shrink to a maximum width |
| `point(x, y)`, `line(a, b, color, width)`, `arrow(a, b, color)`, `path(points, color, width)` | geometry |
| `stack([mobjects], pos, gap, width)` | left-aligned column |

- Frame: x −7.1 to 7.1, y −4 to 4. Keep content within x −6.6 to 6.6 and **y −3.1 to 2.6**.
- Colours only `FG` (text), `MUTED`, `X` (blue), `Y` (yellow), `GREEN`, `Z` (pink), `GRID`. Outlines 3 to 5 wide, fills at about 0.3 opacity. No images, fonts, files or network.
- `eq` needs ASCII LaTeX. Write words with umlauts or accents with `txt`.
- `self.duration` is overwritten by Manim, use `self.total`. Do not run two animations on the same object in one `self.a`.
- The sum of all times must not exceed `self.total`. Scenes become shorter when the user shortens the text, so prefer `cue` over fixed times.

## Check before you deliver

1. The JSON parses. All backslashes are doubled.
2. Episode IDs are unique in the whole course. Scene IDs start with their episode ID.
3. Every scene has `id`, `title`, `visual`, `animation` and `voice`.
4. Every `visual` is a built-in object with the right fields, or has a `v_…` method in `python`.
5. `voice` contains no symbols, formulas or Markdown, and matches what appears on screen.
6. All facts and calculations come from the script or have been checked.

Then tell the user: open the file in the app with **Open a .course file …**.
