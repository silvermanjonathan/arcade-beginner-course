# arcade-beginner-course

A three-hour beginner course on the Python `pygame` library, for students in grades 5 to 8 who
already know variables, `if`, loops, lists and `def`. One block, four parts, four programs: a
night scene, a starry night, snowfall, and a pinball table. The course was first written for the
`arcade` library, which is where the repository's name comes from. It now uses pygame only.

## The website

https://silvermanjonathan.github.io/arcade-beginner-course/pygame_course_hub.html

The homepage is `pygame_course_hub.html`, at the repo root. There is no `index.html`, so the
bare site address shows nothing. The old homepage, `arcade_course_hub.html`, only sends the
visitor on to the new one, so that saved links still work.

## Pages

| File | What it is |
|---|---|
| `pygame_course_hub.html` | Course home: the four parts with their times, the break, how a part runs. |
| `pygame_part1_window_and_shapes.html` | Part 1, 45 minutes. Setup check, the window, x and y, shapes, a list of stars. |
| `pygame_part2_starry_night.html` | Part 2, 40 minutes. The update part of the frame loop, a colour that changes, 150 twinkling stars. |
| `pygame_part3_snowfall.html` | Part 3, 30 minutes. Movement, wrapping at an edge, the arrow keys. |
| `pygame_part4_pinball.html` | Part 4, 55 minutes. Speed, gravity, walls, bumpers, flippers, a score. |
| `pygame_big_ideas.html` | Seven patterns from the four programs: what each is, where it appeared, something new to make with it and a button that shows one answer, and five planning questions with the Fish tank answers. |
| `pygame_your_own_idea.html` | Make your own idea: multiple choice on the patterns, Fish tank planned with think-about-it questions that each have a Show the answer button, a plan sheet, a starter file built up in six steps with a check after each, writing your own drawing functions with blanks filled in one question at a time, and an answer key at the end. |
| `arcade_course_hub.html` | Sends an old link on to `pygame_course_hub.html`. |
| `pygame_*.py` | The finished programs, and the pinball starter and the file after each pinball step, and the starter file for your own idea. |

The parts add up to 170 minutes and the break after part 2 is 10, which makes the 180-minute block.

## What the classroom machines need

- pygame (built with 2.6.1): `python3 -m pip install pygame`

Part 1 opens with a setup check and a short table of what can go wrong.

## How the programs are written

- No classes. Every program has one frame loop with an update part and a draw part.
- Things on screen are lists of small lists with named positions (`star[GLOW]`).
- Pinball physics is written by hand. A flipper is up for as long as its arrow key is held, and a
  raised flipper sends the ball up with a random speed across.

## Build

Pages are generated, never hand-edited. The content is in `build/`:

| File | Holds |
|---|---|
| `pygame_programs.py` | Every program, as staged sources (`stages.py`). |
| `pygame_parts.py`, `pygame_parts_b.py`, `pygame_ideas.py` | The pages' text and questions. |
| `own_idea.py` | The Make your own idea page and its programs. |
| `render.py` | Writes every page and program file. |
| `harness.py` | Runs a program for real with no screen and saves what its window shows. |
| `style.py`, `hl.py`, `figures.py` | The page look, the code colours, the drawn figures. |
| `validate.py` | The page checks. |

```
python3 build/render.py
python3 build/validate.py
```

The build needs `pygame`, which runs with no screen through SDL's dummy video driver. Every
program on a page, every stage of every build, and every example on the big ideas page is run at
build time, and the pictures on the pages are what those runs drew. Random programs run with a
fixed seed and are labelled "on one run".

## Printing of 17 December 2026

First printing. Checked: 52 program runs at build time with no failures; `validate.py` passes
on all twelve pages (arcade and pygame); the reason given for each wrong choice that names an error was tested by
running the program with that choice; pages looked at in a browser at 1280px and 390px with
the reveals open. Not checked: the programs on a real Mac with a real window, since the build
machine has no screen. No standards are mapped yet.

## Printing of 21 December 2026

Fixes from a review of the whole course. Checked: 66 program runs at build time with no failures;
`validate.py` passes on all fourteen pages. In a 40,000-frame run of the pygame table with both
arrow keys held, the score kept going up (it had stuck for over 36,000 frames before the flippers
gave a random speed across). The build's held keys are now held for every frame they are meant to
be, so the pictures with keys come out the same on every rebuild.

## Printing of 27 December 2026

The arcade course was taken out, and pygame is the only course. Its programs did not change. The
loop box in part 2 and one paragraph in part 4 no longer compare pygame with arcade. The night
scene has two wide hills. Checked: 33 program runs at build time with no failures; `validate.py`
passes on all eight pages; the old homepage address was opened in a browser and went to the new one.
