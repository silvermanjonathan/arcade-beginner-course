# arcade-beginner-course

A three-hour beginner course on the Python `arcade` library, for students in grades 5 to 8 who
already know variables, `if`, loops, lists and `def`. One block, four parts, four programs: a
night scene, a starry night, snowfall, and a pinball table. The same course is also written
with `pygame`, as a backup for a room where arcade will not install.

## The website

- arcade course: https://silvermanjonathan.github.io/arcade-beginner-course/arcade_course_hub.html
- pygame backup: https://silvermanjonathan.github.io/arcade-beginner-course/pygame_course_hub.html

Both homepages are at the repo root (`arcade_course_hub.html` and `pygame_course_hub.html`).
There is no `index.html`, so the bare site address shows nothing; use one of the two links above.

## Pages

| File | What it is |
|---|---|
| `arcade_course_hub.html` | Course home: the four parts with their times, the break, how a part runs. |
| `arcade_part1_window_and_shapes.html` | Part 1, 45 minutes. Setup check, the window, x and y, shapes, a list of stars. |
| `arcade_part2_starry_night.html` | Part 2, 40 minutes. `on_update`, a colour as four numbers, 150 twinkling stars. |
| `arcade_part3_snowfall.html` | Part 3, 30 minutes. Movement, wrapping at an edge, the arrow keys. |
| `arcade_part4_pinball.html` | Part 4, 55 minutes. Speed, gravity, walls, bumpers, flippers, a score. |
| `arcade_big_ideas.html` | Seven patterns from the four programs: what each is, where it appeared, something new to make with it and a button that shows one answer, and five planning questions with the Fish tank answers. |
| `arcade_your_own_idea.html` | Make your own idea: multiple choice on the patterns, Fish tank planned with think-about-it questions that each have a Show the answer button, a plan sheet, a starter file built up in six steps with a check after each, writing your own drawing functions with blanks filled in one question at a time, and an answer key at the end. |
| `pygame_*.html` | The same seven pages for pygame. |
| `arcade_*.py`, `pygame_*.py` | The finished programs, and the pinball starter and the file after each pinball step, and the starter file for your own idea. |

The parts add up to 170 minutes and the break after part 2 is 10, which makes the 180-minute block.

## What the classroom machines need

- arcade 3.3.3 needs Python 3.10 or newer: `python3 -m pip install arcade`
- the backup needs pygame (built with 2.6.1): `python3 -m pip install pygame`

Part 1 of each version opens with a setup check and a short table of what can go wrong.

## How the programs are written

- No classes. The arcade programs use `arcade.open_window`, two plain functions (`on_update`
  and `on_draw`) handed to the window, and `window.keyboard` for held keys. The pygame
  programs use one frame loop with an update part and a draw part.
- Things on screen are lists of small lists with named positions (`star[GLOW]`), so no
  function needs `global`.
- Pinball physics is written by hand. A flipper is up for as long as its arrow key is held, and a
  raised flipper sends the ball up with a random speed across.

## Build

Pages are generated, never hand-edited. The content is in `build/`:

| File | Holds |
|---|---|
| `arcade_programs.py`, `pygame_programs.py` | Every program, as staged sources (`stages.py`). |
| `arcade_parts.py`, `arcade_parts_b.py`, `arcade_ideas.py` | The arcade pages' text and questions. |
| `pygame_parts.py`, `pygame_parts_b.py`, `pygame_ideas.py` | The pygame pages' text and questions. |
| `render.py` | Writes every page and program file. |
| `harness.py` | Runs a program for real with no screen and saves what its window shows. |
| `style.py`, `hl.py`, `figures.py` | The page look, the code colours, the drawn figures. |
| `validate.py` | The page checks. |

```
python3 build/render.py
python3 build/validate.py
```

The build needs `arcade`, `pygame`, and `xvfb-run` (arcade needs a display; pygame runs with
SDL's dummy video driver). Every program on a page, every stage of every build, and every
example on the big ideas pages is run at build time, and the pictures on the pages are what
those runs drew. Random programs run with a fixed seed and are labelled "on one run".

## Printing of 17 December 2026

First printing. Checked: 52 program runs at build time with no failures; `validate.py` passes
on all twelve pages; the reason given for each wrong choice that names an error was tested by
running the program with that choice; pages looked at in a browser at 1280px and 390px with
the reveals open. Not checked: the programs on a real Mac with a real window, since the build
machine has no screen. No standards are mapped yet.

## Printing of 21 December 2026

Fixes from a review of the whole course. Checked: 66 program runs at build time with no failures;
`validate.py` passes on all fourteen pages. In a 40,000-frame run of the pygame table with both
arrow keys held, the score kept going up (it had stuck for over 36,000 frames before the flippers
gave a random speed across). The build's held keys are now held for every frame they are meant to
be, so the pictures with keys come out the same on every rebuild.

