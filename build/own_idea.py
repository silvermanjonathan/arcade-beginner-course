"""The make your own idea page: questions that walk a student from the patterns to a
program of their own, a starter file built up in six steps, and an answer key.

One module serves both libraries. make(lib) gives the page's content for arcade or
pygame; the words are the same except where the two libraries differ (where code goes,
which way y goes, how the score is shown).

Programs here use the tags from stages.py: the starter file is stage 0, and the file
after step n of the build is stage n.
"""
import re

from stages import stage

# ------------------------------------------------------------------ programs: arcade
ARCADE_MINE = '''
import arcade
import random

WIDTH = 800
HEIGHT = 600
THING_COUNT = 20
PLAYER_R = 25  #@5
PLAYER_SPEED = 5  #@5

X = 0
Y = 1
SIZE = 2
SPEED = 3  #@2
SCORE = 0  #@6
  #@6
  #@6
def distance(ax, ay, bx, by):  #@6
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5  #@6


def on_update(delta_time):
    if window.keyboard[arcade.key.LEFT]:  #@5
        player[X] = player[X] - PLAYER_SPEED  #@5
    if window.keyboard[arcade.key.RIGHT]:  #@5
        player[X] = player[X] + PLAYER_SPEED  #@5
    if window.keyboard[arcade.key.UP]:  #@5
        player[Y] = player[Y] + PLAYER_SPEED  #@5
    if window.keyboard[arcade.key.DOWN]:  #@5
        player[Y] = player[Y] - PLAYER_SPEED  #@5
  #@5
    for thing in things:
        thing[X] = thing[X] + 0  #@0-2
        thing[X] = thing[X] + thing[SPEED]  #@3
  #@4
        if thing[X] > WIDTH:  #@4
            thing[X] = 0  #@4
  #@6
        gap = distance(thing[X], thing[Y], player[X], player[Y])  #@6
        if gap < PLAYER_R + thing[SIZE]:  #@6
            game[SCORE] = game[SCORE] + 1  #@6
            thing[X] = 0  #@6


def on_draw():
    window.clear(arcade.color.DARK_SLATE_GRAY)

    for thing in things:
        arcade.draw_circle_filled(thing[X], thing[Y], thing[SIZE], arcade.color.ORANGE)
  #@5
    arcade.draw_circle_filled(player[X], player[Y], PLAYER_R, arcade.color.WHITE)  #@5
    arcade.draw_text(f"Score: {game[SCORE]}", 20, HEIGHT - 40, arcade.color.WHITE, 18)  #@6


things = []
for i in range(THING_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(10, 30)
    things.append([x, y, size])  #@0-1
    speed = random.randint(1, 5)  #@2
    things.append([x, y, size, speed])  #@2

player = [400, 300]  #@5
game = [0]  #@6
  #@5
window = arcade.open_window(WIDTH, HEIGHT, "My idea")
window.on_update = on_update
window.on_draw = on_draw
arcade.run()
'''

ARCADE_FISH = '''
import arcade
import random

WIDTH = 800
HEIGHT = 600
FISH_COUNT = 12
DIVER_R = 20
DIVER_SPEED = 5

X = 0
Y = 1
SIZE = 2
SPEED = 3
HELLOS = 0


def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


def on_update(delta_time):
    if window.keyboard[arcade.key.LEFT]:
        diver[X] = diver[X] - DIVER_SPEED
    if window.keyboard[arcade.key.RIGHT]:
        diver[X] = diver[X] + DIVER_SPEED
    if window.keyboard[arcade.key.UP]:
        diver[Y] = diver[Y] + DIVER_SPEED
    if window.keyboard[arcade.key.DOWN]:
        diver[Y] = diver[Y] - DIVER_SPEED

    for fish in school:
        fish[X] = fish[X] + fish[SPEED]

        if fish[X] > WIDTH:
            fish[X] = 0

        gap = distance(fish[X], fish[Y], diver[X], diver[Y])
        if gap < DIVER_R + fish[SIZE]:
            game[HELLOS] = game[HELLOS] + 1
            fish[X] = 0


def on_draw():
    window.clear(arcade.color.OCEAN_BOAT_BLUE)

    for fish in school:
        tail = fish[X] - 2 * fish[SIZE]
        arcade.draw_triangle_filled(fish[X], fish[Y], tail, fish[Y] + fish[SIZE], tail, fish[Y] - fish[SIZE], arcade.color.ORANGE)
        arcade.draw_circle_filled(fish[X], fish[Y], fish[SIZE], arcade.color.ORANGE)

    arcade.draw_circle_filled(diver[X], diver[Y], DIVER_R, arcade.color.YELLOW)
    arcade.draw_text(f"Hellos: {game[HELLOS]}", 20, HEIGHT - 40, arcade.color.WHITE, 18)


school = []
for i in range(FISH_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(40, HEIGHT - 40)
    size = random.randint(10, 25)
    speed = random.randint(1, 4)
    school.append([x, y, size, speed])

diver = [400, 300]
game = [0]

window = arcade.open_window(WIDTH, HEIGHT, "Fish tank")
window.on_update = on_update
window.on_draw = on_draw
arcade.run()
'''.lstrip("\n")

# ------------------------------------------------------------------ programs: pygame
PYGAME_MINE = '''
import pygame
import random

WIDTH = 800
HEIGHT = 600
BACKGROUND = (47, 79, 79)
ORANGE = (255, 165, 0)
WHITE = (255, 255, 255)  #@5
THING_COUNT = 20
PLAYER_R = 25  #@5
PLAYER_SPEED = 5  #@5

X = 0
Y = 1
SIZE = 2
SPEED = 3  #@2


def distance(ax, ay, bx, by):  #@6
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5  #@6
  #@6
  #@6
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My idea")
clock = pygame.time.Clock()

things = []
for i in range(THING_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(10, 30)
    things.append([x, y, size])  #@0-1
    speed = random.randint(1, 5)  #@2
    things.append([x, y, size, speed])  #@2

player = [400, 300]  #@5
score = 0  #@6
  #@5
running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    keys = pygame.key.get_pressed()  #@5
    if keys[pygame.K_LEFT]:  #@5
        player[X] = player[X] - PLAYER_SPEED  #@5
    if keys[pygame.K_RIGHT]:  #@5
        player[X] = player[X] + PLAYER_SPEED  #@5
    if keys[pygame.K_UP]:  #@5
        player[Y] = player[Y] - PLAYER_SPEED  #@5
    if keys[pygame.K_DOWN]:  #@5
        player[Y] = player[Y] + PLAYER_SPEED  #@5
  #@5
    for thing in things:
        thing[X] = thing[X] + 0  #@0-2
        thing[X] = thing[X] + thing[SPEED]  #@3
  #@4
        if thing[X] > WIDTH:  #@4
            thing[X] = 0  #@4
  #@6
        gap = distance(thing[X], thing[Y], player[X], player[Y])  #@6
        if gap < PLAYER_R + thing[SIZE]:  #@6
            score = score + 1  #@6
            print(f"Score: {score}")  #@6
            thing[X] = 0  #@6

    # draw
    screen.fill(BACKGROUND)
    for thing in things:
        pygame.draw.circle(screen, ORANGE, (thing[X], thing[Y]), thing[SIZE])
    pygame.draw.circle(screen, WHITE, (player[X], player[Y]), PLAYER_R)  #@5

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''

PYGAME_FISH = '''
import pygame
import random

WIDTH = 800
HEIGHT = 600
WATER = (0, 119, 190)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
FISH_COUNT = 12
DIVER_R = 20
DIVER_SPEED = 5

X = 0
Y = 1
SIZE = 2
SPEED = 3


def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fish tank")
clock = pygame.time.Clock()

school = []
for i in range(FISH_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(40, HEIGHT - 40)
    size = random.randint(10, 25)
    speed = random.randint(1, 4)
    school.append([x, y, size, speed])

diver = [400, 300]
hellos = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        diver[X] = diver[X] - DIVER_SPEED
    if keys[pygame.K_RIGHT]:
        diver[X] = diver[X] + DIVER_SPEED
    if keys[pygame.K_UP]:
        diver[Y] = diver[Y] - DIVER_SPEED
    if keys[pygame.K_DOWN]:
        diver[Y] = diver[Y] + DIVER_SPEED

    for fish in school:
        fish[X] = fish[X] + fish[SPEED]

        if fish[X] > WIDTH:
            fish[X] = 0

        gap = distance(fish[X], fish[Y], diver[X], diver[Y])
        if gap < DIVER_R + fish[SIZE]:
            hellos = hellos + 1
            print(f"Hellos: {hellos}")
            fish[X] = 0

    # draw
    screen.fill(WATER)
    for fish in school:
        tail = fish[X] - 2 * fish[SIZE]
        pygame.draw.polygon(screen, ORANGE, [(fish[X], fish[Y]), (tail, fish[Y] - fish[SIZE]), (tail, fish[Y] + fish[SIZE])])
        pygame.draw.circle(screen, ORANGE, (fish[X], fish[Y]), fish[SIZE])
    pygame.draw.circle(screen, YELLOW, (diver[X], diver[Y]), DIVER_R)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''.lstrip("\n")


# ------------------------------------------------------------------ the page's content
def make(lib):
    a = lib == "arcade"

    def L(arcade_text, pygame_text):
        return arcade_text if a else pygame_text

    mine = ARCADE_MINE if a else PYGAME_MINE
    fish = ARCADE_FISH if a else PYGAME_FISH
    starter_file = lib + "_my_idea_starter.py"
    update_place = L("<code>on_update</code>", "the update part of the frame loop, under <code># update</code>")
    draw_place = L("<code>on_draw</code>", "the draw part of the frame loop, under <code># draw</code>")
    clear_line = L("<code>window.clear</code>", "<code>screen.fill</code>")
    every = L("on every update", "in every frame")
    each = L("on each update", "in each frame")
    next_one = L("on the next update", "in the next frame")
    up_sign = L("+", "-")
    down_sign = L("-", "+")

    intro = [
        "On this page you plan a program of your own and then build it one step at a time. The questions "
        "check your thinking as you go. There are two kinds:",
        '<ul><li><b>Pick one.</b> Think it over, choose a letter, then click it. The button says whether it '
        'is right and why.</li>'
        '<li><b>Think about it.</b> Think of an answer, or talk it over with the person next to you, then click '
        '<b>Show the answer</b>.</li></ul>',
        "Every answer is also in the answer key at the end of the page.",
        '<ol class="plan">'
        '<li><b>Part A, spot the pattern.</b> Eight questions on the seven big ideas.</li>'
        '<li><b>Part B, plan one together.</b> A fish tank, planned with the five planning questions.</li>'
        '<li><b>Part C, plan your own.</b> The same questions, for your idea.</li>'
        '<li><b>Part D, build it.</b> A starter file and six steps, with a check after each step.</li>'
        '<li><b>Part E, make your own functions.</b> A flower function with blanks that fill in one question '
        'at a time, a snowman with fewer blanks, and then a function that is all yours.</li>'
        '</ol>',
    ]

    # ---------------------------------------------------------- part A
    part_a = [
        dict(q="You want 30 fireflies in the window. Each firefly needs an x, a y and a glow. "
               "What is the best way to keep all their numbers?",
             options=["90 variables, such as <code>x1</code>, <code>y1</code>, <code>glow1</code>, <code>x2</code> and so on",
                      "A list of small lists: one small list <code>[x, y, glow]</code> for each firefly, all in one big list",
                      "One list of 30 numbers",
                      "A <code>def</code> for each firefly"],
             answer="B",
             why="This is big idea 1. One loop makes all 30, one loop moves them and one loop draws them. "
                 "One list of 30 numbers has room for only one number per firefly."),
        dict(q="A balloon grows until its size passes 80, then shrinks until its size passes 20, again and again. "
               "Which big idea is this?",
             options=["Wrap at an edge", "Touching is a distance", "Back and forth between two limits",
                      "Is the key down right now?"],
             answer="C",
             why="The size goes up to one limit and down to the other, like the glow of a star in part 2. "
                 "A second number, the change, is added " + every + ", and a gate at each limit sets it."),
        dict(q="A car drives to the right. When it leaves the window on the right, it should come back on the left. "
               "What goes inside this gate?",
             code="if car[X] > WIDTH:\n    ____",
             options=["<code>car[X] = 0</code>", "<code>car[X] = WIDTH</code>", "<code>car[X] = car[X] + 1</code>",
                      "<code>car[SPEED] = -car[SPEED]</code>"],
             answer="A",
             why="This is wrapping (big idea 4). The left edge is where x is 0. <code>car[X] = WIDTH</code> leaves "
                 "the car at the right edge, and turning the speed round makes the car drive back, which is a bounce, not a wrap."),
        dict(q="You have a line that draws a circle. Where does it go?",
             options=["In the lines near the bottom of the file that run one time",
                      "With the names at the top of the file",
                      L("In <code>on_update</code>", "In the update part of the frame loop"),
                      L("In <code>on_draw</code>, after <code>window.clear</code>",
                        "In the draw part of the frame loop, after <code>screen.fill</code>")],
             answer="D",
             why="Big idea 2: a drawing line goes in " + draw_place + ". It has to come after " + clear_line
                 + ", or the clear paints over it."),
        dict(q="A frog jumps up, slows down, stops, and falls back down faster and faster. Which big idea makes that happen?",
             options=["Is the key down right now?", "Speed and gravity", "A list of small lists", "Wrap at an edge"],
             answer="B",
             why="Gravity is a small amount taken off the speed up " + every + ". The frog slows on the way up "
                 "and speeds up on the way down, like the pinball."),
        dict(q="One circle has a radius of 10. Another has a radius of 30. Their centres are 35 apart. Are they touching?",
             options=["No, because 35 is more than 30", "No, because 35 is more than 10",
                      "You cannot tell without the x and y of each one",
                      "Yes, because 35 is less than 10 + 30, which is 40"],
             answer="D",
             why="Big idea 6: two circles touch when the distance between their centres is less than their two radii added together."),
        dict(q="Your player is the small list <code>player = [x, y]</code>. It should move up the window while the up "
               "arrow key is held. What goes in the blank?",
             code=L("if window.keyboard[arcade.key.UP]:\n    player[Y] = player[Y] ____ PLAYER_SPEED",
                    "if keys[pygame.K_UP]:\n    player[Y] = player[Y] ____ PLAYER_SPEED"),
             options=["<code>+</code>", "<code>-</code>", "<code>*</code>", "<code>=</code>"],
             answer=L("A", "B"),
             why=L("In arcade, y is 0 at the bottom of the window and gets bigger going up. So up is +.",
                   "In pygame, y is 0 at the top of the window and gets bigger going down. So up is -.")),
        dict(q="Each fish is the small list <code>[x, y, size, speed]</code>. You give the positions names. "
               "Which name should be 3?",
             options=["<code>X</code>", "<code>Y</code>", "<code>SIZE</code>", "<code>SPEED</code>"],
             answer="D",
             why="Positions are counted from 0: x is at 0, y at 1, size at 2 and speed at 3. So <code>SPEED = 3</code>, "
                 "and <code>fish[SPEED]</code> means the same as <code>fish[3]</code>."),
    ]

    # ---------------------------------------------------------- part B
    fish_idea = ("<b>The idea.</b> Fish swim across a tank from left to right, each at its own speed. When a fish "
                 "swims out on the right, it comes back on the left. You move a diver around the tank with the "
                 "four arrow keys. When the diver touches a fish, the fish says hello: the hello count goes up "
                 "by 1 and the fish starts again from the left. A group of fish is called a <b>school</b>, so "
                 "the list of fish is called <code>school</code>.")
    part_b = [
        dict(kind="write", q="What things are in the window? Which kind is there many of, and which is there one of?",
             answer_text="There are many fish, so the fish are a list of small lists called <code>school</code>. There is one "
                 "diver, so the diver is one small list, <code>diver = [x, y]</code>. The hello count goes in "
                 + L("one more small list, <code>game = [0]</code>, so the functions can change it.",
                     "a variable, <code>hellos</code>.")),
        dict(kind="write", q="What numbers does one fish need? Say them in order and give each position a name.",
             answer_text="An x, a y, a size and a speed: <code>[x, y, size, speed]</code>. The names are <code>X = 0</code>, "
                 "<code>Y = 1</code>, <code>SIZE = 2</code> and <code>SPEED = 3</code>."),
        ladder(
            "{1} = {2}\n"
            "{3} i in range({4}):\n"
            "    x = random.{5}(0, {6})\n"
            "    y = random.randint(40, {7} - 40)\n"
            "    size = random.randint({8}, {9})\n"
            "    speed = random.randint(1, 4)\n"
            "    {10}.{11}([{12}])",
            {1: "school", 2: "[]", 3: "for", 4: "FISH_COUNT", 5: "randint", 6: "WIDTH", 7: "HEIGHT",
             8: "10", 9: "25", 10: "school", 11: "append", 12: "x, y, size, speed"},
            [dict(fills=[1, 2], kind="pick",
                  q="Blanks 1 and 2 make the list of fish. It starts with no fish in it. What goes in them?",
                  options=["<code>school</code> and <code>0</code>", "<code>school</code> and <code>[]</code>",
                           "<code>fish</code> and <code>[]</code>", "<code>[]</code> and <code>school</code>"],
                  answer="B",
                  why="The list is called <code>school</code>, and <code>[]</code> is a list with nothing in it. "
                      "The name always goes on the left of the <code>=</code>."),
             dict(fills=[3, 4], kind="pick",
                  q="Blanks 3 and 4 start a loop that runs once for each fish. What goes in them?",
                  options=["<code>while</code> and <code>FISH_COUNT</code>", "<code>if</code> and <code>FISH_COUNT</code>",
                           "<code>for</code> and <code>FISH_COUNT</code>", "<code>for</code> and <code>school</code>"],
                  answer="C",
                  why="<code>for i in range(FISH_COUNT):</code> runs the lines under it 12 times, because "
                      "<code>FISH_COUNT</code> is 12. The list is still empty here, so it cannot set how many times."),
             dict(fills=[5, 6], kind="pick",
                  q="Blanks 5 and 6 pick an x anywhere from the left edge to the right edge. What goes in them?",
                  options=["<code>randint</code> and <code>WIDTH</code>", "<code>randint</code> and <code>HEIGHT</code>",
                           "<code>choice</code> and <code>WIDTH</code>", "<code>randint</code> and <code>x</code>"],
                  answer="A",
                  why="<code>random.randint(0, WIDTH)</code> picks a whole number from 0 to the window's width. "
                      "x goes across, so it uses <code>WIDTH</code>, not <code>HEIGHT</code>."),
             dict(fills=[7], kind="write",
                  q="Blank 7: the y keeps each fish at least 40 away from the top and the bottom of the tank. What goes there?",
                  answer_text="<code>HEIGHT</code>. y goes up and down, so it runs from 40 to <code>HEIGHT - 40</code>."),
             dict(fills=[8, 9], kind="write",
                  q="Blanks 8 and 9: the smallest fish has a size of 10 and the biggest 25. What goes in them?",
                  answer_text="<code>10</code> and <code>25</code>, smallest first."),
             dict(fills=[10, 11], kind="pick",
                  q="Blanks 10 and 11 add the new fish to the end of the list. What goes in them?",
                  options=["<code>fish</code> and <code>append</code>", "<code>school</code> and <code>add</code>",
                           "<code>list</code> and <code>append</code>", "<code>school</code> and <code>append</code>"],
                  answer="D",
                  why="<code>append</code> adds to the end of a list, and the list is <code>school</code>."),
             dict(fills=[12], kind="write",
                  q="Blank 12 is the small list for one fish: its four numbers, in order. What goes there?",
                  answer_text="<code>x, y, size, speed</code>. The order matters, because <code>X = 0</code>, "
                              "<code>Y = 1</code>, <code>SIZE = 2</code> and <code>SPEED = 3</code> name the positions.")],
            fish, intro="The loop that makes 12 fish. It is shown whole, with blanks. Each question fills some of "
                        "them, and the next code box has those filled in."),
        dict(kind="write", q="What changes " + every + "? Which big ideas are those?",
             answer_text="Each fish's x gets bigger by that fish's speed, and the diver moves while an arrow key is held. "
                 "Big idea 2 says these lines go in " + update_place + ". Moving by a speed is big idea 5, and the keys are big idea 7."),
        dict(kind="write", q="What happens when a fish reaches the right edge? Which big idea is that?",
             answer_text="The fish wraps: a gate sets its x back to 0, so it comes back on the left. That is big idea 4."),
        dict(kind="write", q="What happens when the diver touches a fish? Say the gate in words.",
             answer_text="If the distance between the fish and the diver is less than the diver's radius plus the fish's "
                 "size, add 1 to the hello count and set the fish's x to 0. That is big idea 6."),
        dict(kind="pick", q="Which big idea does Fish tank <b>not</b> use?",
             options=["Back and forth between two limits", "Wrap at an edge", "Touching is a distance", "Is the key down right now?"],
             answer="A",
             why="Nothing in the tank turns round at a limit: a fish that reaches the right edge wraps back to the "
                 "left. Fish tank does use big idea 5, speed, because each fish moves by its own speed. It has no "
                 "gravity, since nothing falls."),
        dict(kind="pick", q="Which line makes each fish swim at its own speed?",
             options=["<code>fish[X] = fish[X] + SPEED</code>",
                      "<code>fish[X] = fish[X] + fish[SPEED]</code>",
                      "<code>fish[SPEED] = fish[SPEED] + 1</code>",
                      "<code>fish[X] = fish[SPEED]</code>"],
             answer="B",
             why="<code>fish[SPEED]</code> is this fish's own speed. <code>SPEED</code> on its own is the name of a "
                 "position, the number 3, so A moves every fish by 3. C makes the fish faster and faster, and "
                 "D puts every fish at an x of 1 to 4, near the left edge."),
    ]

    # ---------------------------------------------------------- part C
    stuck = ('<ul>'
             '<li><b>Fireflies</b> that glow brighter and dimmer as they drift up the window, and a jar you move to catch them.</li>'
             '<li><b>Rain</b> that falls on a person with an umbrella you move left and right.</li>'
             '<li><b>Balloons</b> that rise and grow, and a pin you move to pop them.</li>'
             '<li><b>Rocks</b> in space that drift across the window, and a ship you move to dodge them.</li>'
             '<li><b>Fireworks</b>: sparks that shoot up and fall back down with gravity.</li>'
             '</ul>')
    plan_rows = [
        "My idea, in one sentence",
        "The things there are many of",
        "The things there is only one of",
        "The numbers one of the many things needs, in order, with a name for each position",
        "What changes " + every,
        "What happens at an edge: turn round, wrap, or nothing",
        "What the player does, and which keys",
        "What happens when two things touch",
        "The big ideas I will use (their numbers, 1 to 7)",
    ]
    plan_checks = [
        dict(q="Your plan says each balloon needs an x, a y, a size, a colour and a speed. Your program uses the "
               "x, the y and the size, and never uses the other two. What should you do?",
             options=["Leave them in. More numbers make a better program.",
                      "Take them out of the plan, or add the lines that use them.",
                      "Give them the same name.",
                      "Put them in a second list."],
             answer="B",
             why="Every number in a small list should be there for a reason. If a number is never used, either use "
                 "it (make the balloons move at their speed) or take it out."),
        dict(q="Your idea has 50 raindrops and 1 umbrella. How many small lists does the program make?",
             options=["1", "2", "50", "51"],
             answer="D",
             why="One small list for each raindrop, 50 in all, and one for the umbrella. The 50 raindrop lists go in one big list."),
        dict(q="Which of these is a line that should go in " + update_place + "?",
             options=["<code>rocks = []</code>",
                      "<code>rock[X] = rock[X] - rock[SPEED]</code>",
                      L("<code>arcade.draw_circle_filled(rock[X], rock[Y], rock[SIZE], arcade.color.GRAY)</code>",
                        "<code>pygame.draw.circle(screen, GRAY, (rock[X], rock[Y]), rock[SIZE])</code>"),
                      "<code>ROCK_COUNT = 15</code>"],
             answer="B",
             why="It changes a number " + every + ". A makes the list one time, near the bottom of the file. "
                 "C draws, so it goes in " + draw_place + ". D is a name at the top of the file."),
    ]

    # ---------------------------------------------------------- part D
    def snippet(text, at):
        prog = stage(mine, at)
        have = {l.strip() for l in prog.split("\n")}
        for ln in text.strip("\n").split("\n"):
            assert not ln.strip() or ln.strip() in have, lib + " own idea step %d: not in the program: %s" % (at, ln)
        return text.strip("\n")

    steps = [
        dict(title="Make it yours", stage=1,
             says=["Open <code>" + starter_file + "</code> and save it as <code>Jonathan_idea.py</code>, with your "
                   "own name in place of Jonathan. Run it. You should see 20 orange circles that do not move.",
                   "Now change these to fit your idea, running the file after each change:",
                   '<ul><li>the window title, <code>"My idea"</code></li>'
                   '<li>the background colour, in the ' + clear_line + ' line</li>'
                   '<li>the colour of the things, and their sizes in <code>random.randint(10, 30)</code></li>'
                   '<li><code>THING_COUNT</code>, how many things there are</li></ul>',
                   "You can also change the word <code>thing</code> to the name of your thing, such as "
                   "<code>fish</code> or <code>rock</code>. Change every <code>thing</code> and every "
                   "<code>things</code> in the file, or the program stops with a NameError."],
             code=None,
             check=dict(q="You changed the colours and ran the file. Now you see only the background, with no shapes on it. "
                          "What is the most likely reason?",
                        options=["<code>THING_COUNT</code> is 20",
                                 "The line that draws the things is now above the " + clear_line + " line",
                                 "<code>random.randint</code> picks new numbers on each run",
                                 "The window title has a space in it"],
                        answer="B",
                        why=clear_line + " paints the whole window one colour. Anything drawn before it is painted over. "
                            "Draw the things after it.")),
        dict(title="Give each thing a speed", stage=2,
             says=["Your things will move, and each one needs its own speed. Add a name for the new position under "
                   "<code>SIZE = 2</code>:"],
             code=snippet("SPEED = 3", 2),
             says2=["Then, in the loop that makes the things, pick a speed and put it in the small list. These two "
                    "lines take the place of the old <code>things.append</code> line:"],
             code2=ladder("    speed = random.randint({1}, {2})\n    things.append([x, y, size, {3}])",
                          {1: "1", 2: "5", 3: "speed"},
                          [dict(fills=[1, 2], kind="write",
                                q="Blanks 1 and 2: the slowest thing moves 1 pixel " + each + " and the fastest 5. "
                                  "What goes in them?",
                                answer_text="<code>1</code> and <code>5</code>, smallest first."),
                           dict(fills=[3], kind="pick",
                                q="Blank 3 puts the speed at the end of the small list. What goes there?",
                                options=["<code>SPEED</code>", "<code>speed</code>", "<code>3</code>", "<code>size</code>"],
                                answer="B",
                                why="<code>speed</code> is the number just picked. <code>SPEED</code> is the name of "
                                    "the position, which is always 3, so every thing would get the same speed.")],
                          stage(mine, 2)),
             check=dict(q="Each thing is now <code>[x, y, size, speed]</code>. What is <code>thing[2]</code>?",
                        options=["The x", "The y", "The size", "The speed"],
                        answer="C",
                        why="Positions are counted from 0, so position 2 is the third number, the size. That is why "
                            "the starter file has <code>SIZE = 2</code>.")),
        dict(title="Make them move", stage=3,
             says=["In " + update_place + ", the starter file has the line <code>thing[X] = thing[X] + 0</code>. "
                   "Adding 0 changes nothing, so nothing moves. Change it so each thing moves by its own speed:"],
             code=ladder("        thing[{1}] = thing[X] + {2}",
                         {1: "X", 2: "thing[SPEED]"},
                         [dict(fills=[1], kind="pick", q="Blank 1: the things move across the window. Which number changes?",
                               options=["<code>Y</code>", "<code>SIZE</code>", "<code>X</code>", "<code>SPEED</code>"],
                               answer="C", why="Across is x. The right side of the line reads the old x, so the left "
                                               "side stores the new one in the same place."),
                          dict(fills=[2], kind="pick", q="Blank 2: each thing moves by its own speed. What goes there?",
                               options=["<code>thing[SPEED]</code>", "<code>SPEED</code>", "<code>speed</code>", "<code>0</code>"],
                               answer="A", why="<code>thing[SPEED]</code> is this thing's own speed. <code>SPEED</code> is "
                                               "always 3, and <code>speed</code> was only used while making the list.")],
                         stage(mine, 3)),
             says2=["Run it. The things move to the right and leave the window. To move them up or down instead, "
                    "change <code>thing[Y]</code> in place of <code>thing[X]</code>. " +
                    L("In arcade, + goes up and - goes down.", "In pygame, + goes down and - goes up.")],
             check=dict(q="All your things move at the same speed, but you gave each one its own speed. Which line "
                          "is most likely the problem?",
                        options=["<code>thing[X] = thing[X] + thing[SPEED]</code>",
                                 "<code>speed = random.randint(1, 5)</code>",
                                 "<code>thing[X] = thing[X] + 3</code>",
                                 "<code>SPEED = 3</code>"],
                        answer="C",
                        why="Adding 3 moves every thing by 3. Adding <code>thing[SPEED]</code> moves each thing by "
                            "its own speed.")),
        dict(title="Decide what happens at the edge", stage=4,
             says=["Right now the things leave the window and never come back. Add a gate under the line that "
                   "moves them, inside the same <code>for</code> loop, so they wrap from the right edge to the left:"],
             code=ladder("        if thing[X] {1} {2}:\n            thing[X] = {3}",
                         {1: ">", 2: "WIDTH", 3: "0"},
                         [dict(fills=[1, 2], kind="pick",
                               q="Blanks 1 and 2: the gate is True once the thing has gone past the right edge. What goes in them?",
                               options=["<code>&lt;</code> and <code>0</code>", "<code>&gt;</code> and <code>HEIGHT</code>",
                                        "<code>==</code> and <code>WIDTH</code>", "<code>&gt;</code> and <code>WIDTH</code>"],
                               answer="D", why="Past the right edge, x is more than <code>WIDTH</code>. With "
                                               "<code>==</code>, a thing that moves 3 at a time can jump right over "
                                               "<code>WIDTH</code> and never make the gate True."),
                          dict(fills=[3], kind="write", q="Blank 3 puts the thing back at the left edge. What goes there?",
                               answer_text="<code>0</code>. The left edge is where x is 0.")],
                         stage(mine, 4)),
             says2=["If your things move a different way, check the edge they leave through. If they should turn "
                    "round and not wrap, use big idea 3, back and forth, on their x or y."],
             check=dict(q="Your things leave on the right and never come back. Your gate is "
                          "<code>if thing[X] &lt; 0:</code>. What is wrong?",
                        options=["The gate should be in " + draw_place,
                                 "The gate checks the left edge, but the things leave through the right edge",
                                 "<code>WIDTH</code> is too big",
                                 "The 0 should be a 1"],
                        answer="B",
                        why="x is less than 0 only past the left edge, and these things never go there. They leave "
                            "where x is more than <code>WIDTH</code>, so the gate is <code>if thing[X] &gt; WIDTH:</code>.")),
        dict(title="Add a player", stage=5,
             says=["Add two names at the top, under <code>THING_COUNT</code>:"],
             code=snippet("PLAYER_R = 25\nPLAYER_SPEED = 5", 5),
             says2=["Make the player, a small list of its x and y, after the loop that makes the things:",
                    "<pre-player>",
                    "Add four key gates at the top of " + update_place + ", above the <code>for</code> loop:",
                    "<pre-keys>",
                    "And draw the player in " + draw_place + ", after the things:",
                    "<pre-draw-player>"],
             check=dict(q="You hold the up arrow key and the player goes down the window. What do you change?",
                        options=["Make <code>PLAYER_SPEED</code> bigger",
                                 "Move the up gate into " + draw_place,
                                 "Change UP to DOWN in the line that draws the player",
                                 "In the up gate, change <code>" + down_sign + " PLAYER_SPEED</code> to <code>"
                                 + up_sign + " PLAYER_SPEED</code>"],
                        answer="D",
                        why=L("In arcade, y gets bigger going up, so the up gate adds.",
                              "In pygame, y gets smaller going up, so the up gate takes away."))),
        dict(title="Count the touches", stage=6,
             says=[L("Add a name for the score's position, under <code>SPEED = 3</code>, and the distance function under it:",
                     "Add the distance function under the names, above <code>pygame.init()</code>:")],
             code=snippet(L("SCORE = 0\n\n\ndef distance(ax, ay, bx, by):\n    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5",
                            "def distance(ax, ay, bx, by):\n    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5"), 6),
             says2=[L("Make the score under the player: <code>game = [0]</code>. Then add this gate in the "
                      "<code>for</code> loop in <code>on_update</code>, under the edge gate:",
                      "Make the score under the player: <code>score = 0</code>. Then add this gate in the "
                      "<code>for</code> loop in the update part, under the edge gate:"),
                    "<pre-touch>",
                    L("Last, show the score in <code>on_draw</code>. When you run it, the terminal may show a "
                      "PerformanceWarning about <code>draw_text</code>. That is a warning, not an error, and the "
                      "program still runs.", "The score is printed in the terminal each time it goes up."),
                    L("<pre-score>", "")],
             check=dict(q="When the player touches one thing, the score jumps by 20 or 30, not by 1. Why?",
                        options=["<code>PLAYER_R</code> is too small",
                                 "The <code>distance</code> function gives the wrong answer",
                                 "Nothing moves the thing away, so it is still touching " + next_one + ", and the next",
                                 "The score line is in the wrong function"],
                        answer="C",
                        why="The gate is checked " + every + ", about 60 times a second. While the two still touch, "
                            "the score keeps going up. <code>thing[X] = 0</code> inside the gate sends the thing "
                            "back to the left edge, so one touch counts once.")),
    ]
    pre = {
        "<pre-player>": snippet("player = [400, 300]", 5),
        "<pre-keys>": ladder(L(
            "    if window.keyboard[arcade.key.LEFT]:\n        player[{1}] = player[{1}] {2} PLAYER_SPEED\n"
            "    if window.keyboard[arcade.key.RIGHT]:\n        player[X] = player[X] {3} PLAYER_SPEED\n"
            "    if window.keyboard[arcade.key.{4}]:\n        player[{5}] = player[{5}] + PLAYER_SPEED\n"
            "    if window.keyboard[arcade.key.{6}]:\n        player[Y] = player[Y] {7} PLAYER_SPEED",
            "    keys = pygame.key.get_pressed()\n"
            "    if keys[pygame.K_LEFT]:\n        player[{1}] = player[{1}] {2} PLAYER_SPEED\n"
            "    if keys[pygame.K_RIGHT]:\n        player[X] = player[X] {3} PLAYER_SPEED\n"
            "    if keys[pygame.K_{4}]:\n        player[{5}] = player[{5}] - PLAYER_SPEED\n"
            "    if keys[pygame.K_{6}]:\n        player[Y] = player[Y] {7} PLAYER_SPEED"),
            {1: "X", 2: "-", 3: "+", 4: "UP", 5: "Y", 6: "DOWN", 7: L("-", "+")},
            [dict(fills=[1, 2], kind="pick",
                  q="Blanks 1 and 2: the left arrow key moves the player to the left. What goes in them?",
                  options=["<code>X</code> and <code>-</code>", "<code>X</code> and <code>+</code>",
                           "<code>Y</code> and <code>-</code>", "<code>LEFT</code> and <code>-</code>"],
                  answer="A", why="Left and right change x, and x gets smaller going left."),
             dict(fills=[3], kind="write", q="Blank 3: the right arrow key moves the player to the right. What goes there?",
                  answer_text="<code>+</code>. x gets bigger going right."),
             dict(fills=[4, 5], kind="pick",
                  q="Blanks 4 and 5: this gate " + L("adds to", "takes away from") + " y. Which key, and which number?",
                  options=["<code>DOWN</code> and <code>Y</code>", "<code>UP</code> and <code>X</code>",
                           "<code>UP</code> and <code>Y</code>", "<code>SPACE</code> and <code>Y</code>"],
                  answer="C", why=L("In arcade, y gets bigger going up, so adding to y is the up key.",
                                    "In pygame, y gets smaller going up, so taking away from y is the up key.")),
             dict(fills=[6, 7], kind="write", q="Blanks 6 and 7: the last gate moves the player down. What goes in them?",
                  answer_text="<code>DOWN</code> and <code>" + L("-", "+") + "</code>. " +
                              L("In arcade, y gets smaller going down.", "In pygame, y gets bigger going down."))],
            stage(mine, 5)),
        "<pre-draw-player>": snippet(L(
            "    arcade.draw_circle_filled(player[X], player[Y], PLAYER_R, arcade.color.WHITE)",
            "    pygame.draw.circle(screen, WHITE, (player[X], player[Y]), PLAYER_R)"), 5)
            + L("", "\n\n# and with the colours at the top:\nWHITE = (255, 255, 255)"),
        "<pre-touch>": ladder(
            "        gap = {1}(thing[X], thing[Y], player[X], player[Y])\n"
            "        if gap {2} PLAYER_R + thing[{3}]:\n" + L(
                "            game[SCORE] = game[SCORE] {4}\n",
                "            score = score {4}\n            print(f\"Score: {score}\")\n")
            + "            thing[X] = {5}",
            {1: "distance", 2: "<", 3: "SIZE", 4: "+ 1", 5: "0"},
            [dict(fills=[1], kind="pick", q="Blank 1 works out how far apart the thing and the player are. What goes there?",
                  options=["<code>gap</code>", "<code>abs</code>", "<code>random.randint</code>", "<code>distance</code>"],
                  answer="D", why="<code>distance</code> is the function you just added. It takes the two x's and y's "
                                  "and gives back how far apart the centres are."),
             dict(fills=[2, 3], kind="pick", q="Blanks 2 and 3: the two circles touch when the gap is less than the two radii added together. What goes in them?",
                  options=["<code>&gt;</code> and <code>SIZE</code>", "<code>&lt;</code> and <code>SIZE</code>",
                           "<code>&lt;</code> and <code>SPEED</code>", "<code>==</code> and <code>SIZE</code>"],
                  answer="B", why="Less than is <code>&lt;</code>. A thing's radius is its size, at position "
                                  "<code>SIZE</code>; the player's radius is <code>PLAYER_R</code>."),
             dict(fills=[4], kind="write", q="Blank 4 adds one point to the score. What goes there?",
                  answer_text="<code>+ 1</code>."),
             dict(fills=[5], kind="write", q="Blank 5 sends the thing back to the left edge, so one touch counts once. What goes there?",
                  answer_text="<code>0</code>. If the thing stayed put, it would still be touching " + next_one + ", "
                              "and the score would keep going up.")],
            stage(mine, 6)),
        "<pre-score>": snippet('    arcade.draw_text(f"Score: {game[SCORE]}", 20, HEIGHT - 40, arcade.color.WHITE, 18)', 6) if a else "",
    }

    example_plan = [
        ("My idea, in one sentence", "Fireflies glow brighter and dimmer as they drift up the window, and I move a jar to catch them."),
        ("The things there are many of", "Fireflies, in a list called <code>fireflies</code>."),
        ("The things there is only one of", "The jar, <code>jar = [x, y]</code>, and the count of fireflies caught."),
        ("The numbers one of the many things needs", "<code>[x, y, size, glow, change]</code>, named <code>X = 0</code>, "
         "<code>Y = 1</code>, <code>SIZE = 2</code>, <code>GLOW = 3</code>, <code>CHANGE = 4</code>."),
        ("What changes " + every, "Each firefly's y goes " + L("up (+)", "up (-)") + " a little, and its glow goes up or down by its change. The jar moves while a key is held."),
        ("What happens at an edge", "A firefly that leaves at the top wraps back to the bottom. The glow turns round at its two limits."),
        ("What the player does", "Moves the jar with the left and right arrow keys."),
        ("What happens when two things touch", "A firefly that touches the jar is caught: the count goes up by 1 and the firefly goes back to the bottom."),
        ("The big ideas I will use", "1, 2, 3, 4, 6 and 7."),
    ]

    return dict(
        intro=intro, part_a=part_a, fish_idea=fish_idea, part_b=part_b, stuck=stuck, plan_rows=plan_rows,
        plan_checks=plan_checks, steps=steps, pre=pre, example_plan=example_plan,
        starter=stage(mine, 0), starter_file=starter_file, mine=mine, final=stage(mine, 6), fish=fish,
        fish_run=dict(frames=180, shots=[180], random=True, keys=[["LEFT", 1, 30], ["UP", 40, 55]],
                      terminal=None if a else 4,
                      captions=["After 180 %s with the arrow keys used, on one run" % L("updates", "frames")]),
        final_run=dict(frames=180, shots=[180], random=True, keys=[["LEFT", 1, 40], ["DOWN", 50, 100]],
                       terminal=None if a else 4,
                       captions=["After 180 %s with the arrow keys used, on one run" % L("updates", "frames")]),
        starter_run=dict(frames=30, shots=[30], random=True,
                         captions=["The starter file after 30 %s, on one run" % L("updates", "frames")]),
        update_place=update_place, every=every,
    )


# ------------------------------------------------------------------ part E: your own functions
ARCADE_GARDEN = '''
import arcade
import random

WIDTH = 800
HEIGHT = 600
FLOWER_COUNT = 12

X = 0
Y = 1
SIZE = 2


def draw_flower(x, y, size):
    arcade.draw_circle_filled(x + size, y, size, arcade.color.PINK)
    arcade.draw_circle_filled(x - size, y, size, arcade.color.PINK)
    arcade.draw_circle_filled(x, y + size, size, arcade.color.PINK)
    arcade.draw_circle_filled(x, y - size, size, arcade.color.PINK)
    arcade.draw_circle_filled(x, y, size / 2, arcade.color.YELLOW)


def draw_snowman(x, y, size):
    arcade.draw_circle_filled(x, y, size, arcade.color.WHITE)
    arcade.draw_circle_filled(x, y + size * 1.4, size * 0.7, arcade.color.WHITE)
    arcade.draw_circle_filled(x, y + size * 2.4, size * 0.45, arcade.color.WHITE)


def on_draw():
    window.clear(arcade.color.DARK_GREEN)

    for flower in flowers:
        draw_flower(flower[X], flower[Y], flower[SIZE])

    draw_snowman(150, 150, 40)
    draw_snowman(400, 120, 30)
    draw_snowman(650, 150, 50)


flowers = []
for i in range(FLOWER_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(8, 20)
    flowers.append([x, y, size])

window = arcade.open_window(WIDTH, HEIGHT, "Garden")
window.on_draw = on_draw
arcade.run()
'''.lstrip("\n")

PYGAME_GARDEN = '''
import pygame
import random

WIDTH = 800
HEIGHT = 600
GRASS = (0, 100, 0)
PINK = (255, 192, 203)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
FLOWER_COUNT = 12

X = 0
Y = 1
SIZE = 2


def draw_flower(x, y, size):
    pygame.draw.circle(screen, PINK, (x + size, y), size)
    pygame.draw.circle(screen, PINK, (x - size, y), size)
    pygame.draw.circle(screen, PINK, (x, y + size), size)
    pygame.draw.circle(screen, PINK, (x, y - size), size)
    pygame.draw.circle(screen, YELLOW, (x, y), size / 2)


def draw_snowman(x, y, size):
    pygame.draw.circle(screen, WHITE, (x, y), size)
    pygame.draw.circle(screen, WHITE, (x, y - size * 1.4), size * 0.7)
    pygame.draw.circle(screen, WHITE, (x, y - size * 2.4), size * 0.45)


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Garden")
clock = pygame.time.Clock()

flowers = []
for i in range(FLOWER_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(8, 20)
    flowers.append([x, y, size])

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # draw
    screen.fill(GRASS)
    for flower in flowers:
        draw_flower(flower[X], flower[Y], flower[SIZE])

    draw_snowman(150, 450, 40)
    draw_snowman(400, 480, 30)
    draw_snowman(650, 450, 50)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''.lstrip("\n")


def fill(template, fills, done):
    """The template with the blanks in done filled in, and the rest shown as __1__, __2__ and so on,
    so a question can name its blank by number.

    done is a set of blank numbers, or True for all of them.
    """
    out = template
    for n, text in fills.items():
        out = out.replace("{%d}" % n, text if done is True or n in done else "__%d__" % n)
    assert "{" not in re.sub(r"\{[a-z][^}]*\}", "", out), out
    return out


def ladder(template, fills, items, program, intro=None):
    """Code shown whole from the first question, with blanks that fill in one question at a time.

    Every blank is filled by exactly one question, in the order the questions come, and
    the finished code must be in the program it was taken from.
    """
    got = [n for it in items for n in it["fills"]]
    assert sorted(got) == sorted(fills) and len(got) == len(set(got)), template
    done = fill(template, fills, True)
    have = {l.strip() for l in program.split("\n")}
    for ln in done.split("\n"):
        assert not ln.strip() or ln.strip() in have, "ladder line not in the program: " + ln
    return dict(ladder=True, template=template, fills=fills, items=items, intro=intro)


# ------------------------------------------------------------------ part E: an example plan, a tree
ARCADE_TREES = '''
import arcade

WIDTH = 800
HEIGHT = 600


def draw_tree(x, y, size):
    arcade.draw_lrbt_rectangle_filled(x - size / 4, x + size / 4, y - size, y + size, arcade.color.BROWN)
    arcade.draw_circle_filled(x, y + size * 1.8, size, arcade.color.FOREST_GREEN)


def on_draw():
    window.clear(arcade.color.SKY_BLUE)
    draw_tree(150, 150, 40)
    draw_tree(400, 200, 60)
    draw_tree(650, 120, 25)


window = arcade.open_window(WIDTH, HEIGHT, "Trees")
window.on_draw = on_draw
arcade.run()
'''.lstrip("\n")

PYGAME_TREES = '''
import pygame

WIDTH = 800
HEIGHT = 600
SKY = (135, 206, 235)
BROWN = (139, 69, 19)
GREEN = (34, 139, 34)


def draw_tree(x, y, size):
    pygame.draw.rect(screen, BROWN, (x - size / 4, y - size, size / 2, size * 2))
    pygame.draw.circle(screen, GREEN, (x, y - size * 1.8), size)


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Trees")
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # draw
    screen.fill(SKY)
    draw_tree(150, 450, 40)
    draw_tree(400, 400, 60)
    draw_tree(650, 480, 25)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''.lstrip("\n")


def make_funcs(lib):
    a = lib == "arcade"

    def L(arcade_text, pygame_text):
        return arcade_text if a else pygame_text

    garden = ARCADE_GARDEN if a else PYGAME_GARDEN
    draw_place = L("<code>on_draw</code>", "the draw part of the frame loop, under <code># draw</code>")
    template = L(
        "def {1}({2}):\n"
        "    arcade.draw_circle_filled({3}, y, size, arcade.color.PINK)\n"
        "    arcade.draw_circle_filled({4}, y, size, arcade.color.PINK)\n"
        "    arcade.draw_circle_filled(x, {5}, size, arcade.color.PINK)\n"
        "    arcade.draw_circle_filled(x, {6}, size, arcade.color.PINK)\n"
        "    arcade.draw_circle_filled(x, y, {7}, arcade.color.YELLOW)",
        "def {1}({2}):\n"
        "    pygame.draw.circle(screen, PINK, ({3}, y), size)\n"
        "    pygame.draw.circle(screen, PINK, ({4}, y), size)\n"
        "    pygame.draw.circle(screen, PINK, (x, {5}), size)\n"
        "    pygame.draw.circle(screen, PINK, (x, {6}), size)\n"
        "    pygame.draw.circle(screen, YELLOW, (x, y), {7})")
    fills = {1: "draw_flower", 2: "x, y, size", 3: "x + size", 4: "x - size", 5: "y + size",
             6: "y - size", 7: "size / 2"}

    intro = [
        "A <b>function</b> is a name for a few lines of code. You made the function <code>distance</code> in "
        "part 4. A drawing function is just as useful: you write the lines that draw a flower one time, "
        "and then one short line draws a flower anywhere, at any size.",
        "The function has three <b>parameters</b>: <code>x</code>, <code>y</code> and <code>size</code>. They "
        "are the names the function uses for the numbers it is given. Every shape inside the function is "
        "worked out from those three names, never from fixed numbers. That is what lets one function draw "
        "a flower anywhere.",
        "Below, the flower function starts with seven blanks. Each blank shows its number, so <code>__3__</code> "
        "is blank 3. Each question fills one or two of them, and the "
        "next code box shows the function with those blanks filled in. The first questions are multiple "
        "choice. Later ones ask you to think of the blank yourself before you show the answer.",
    ]
    picture = ("The flower is five circles: four pink petals, one each side of the centre, and a yellow "
               "centre. Each petal's centre is <code>size</code> away from the flower's centre, at "
               "(x + size, y), (x - size, y), (x, y + size) and (x, y - size).")

    flower_items = [
        dict(fills=[1], kind="pick", q="The function draws a flower. What goes in blank 1, its name?",
             options=["<code>draw flower</code>", "<code>draw-flower</code>", "<code>draw_flower</code>",
                      "<code>1flower</code>"],
             answer="C",
             why="A name can have letters, numbers and underscores. It cannot have a space or a dash, and it "
                 "cannot start with a number. A name that starts with <code>draw_</code> says what the function does."),
        dict(fills=[2], kind="pick", q="What goes in blank 2, the parameters?",
             options=["<code>x, y, size</code>", "<code>x y size</code>", "<code>400, 300, 20</code>", "<code>x, y</code>"],
             answer="A",
             why="The lines inside use <code>x</code>, <code>y</code> and <code>size</code>, so all three must be "
                 "parameters, with commas between them. Numbers like 400 go in the call, not in the <code>def</code> line."),
        dict(fills=[3], kind="pick", q="Blank 3 is the x of the right-hand petal. What goes there?",
             options=["<code>x + 1</code>", "<code>size</code>", "<code>x * size</code>", "<code>x + size</code>"],
             answer="D",
             why="The right petal is <code>size</code> to the right of the centre. <code>x + 1</code> is almost on "
                 "top of the centre, and <code>size</code> alone puts the petal near the left edge of the window."),
        dict(fills=[4], kind="write", q="Blank 4 is the x of the left-hand petal. What goes there?",
             answer_text="<code>x - size</code>. The left petal is <code>size</code> to the left of the centre."),
        dict(fills=[5, 6], kind="write", q="Blanks 5 and 6 are the y of the two petals above and below the "
             "centre. What goes in each?",
             answer_text="<code>y + size</code> and <code>y - size</code>. Either order is right, because one petal is "
                         "above the centre and one is below, and the function draws both."),
        dict(fills=[7], kind="write", q="Blank 7 is the radius of the yellow centre. It should be half the size "
             "of a petal. What goes there?",
             answer_text="<code>size / 2</code>. A petal's radius is <code>size</code>, and half of it is "
                         "<code>size / 2</code>. <code>size * 0.5</code> is right too."),
    ]
    after_ladder = [
        dict(kind="pick", q="The function is done. Where does the line <code>draw_flower(200, 150, 20)</code> go?",
             options=["Above the <code>def</code> line", "Inside the function, as its last line",
                      "In " + draw_place + ", after " + L("<code>window.clear</code>", "<code>screen.fill</code>"),
                      "At the very end of the file"],
             answer="C",
             why="A call draws, so it goes where every drawing line goes. Above the <code>def</code> line the "
                 "function does not exist yet, and inside the function it would call itself again and again."),
        dict(kind="pick", q="While <code>draw_flower(200, 150, 20)</code> runs, what is <code>size</code>?",
             options=["20", "2", "150", "It has no value"],
             answer="A",
             why="The numbers in the call go to the parameters in order: <code>x</code> is 200, <code>y</code> is "
                 "150 and <code>size</code> is 20."),
        dict(kind="pick", q="You want 12 flowers, each at a random place and size. What is the shortest way?",
             options=["Write <code>draw_flower</code> twelve times, once for each flower",
                      "Make a list of small lists <code>[x, y, size]</code>, and call <code>draw_flower</code> "
                      "once inside a <code>for</code> loop",
                      "Write twelve functions, one for each flower",
                      "Make <code>size</code> 12"],
             answer="B",
             why="This is big idea 1 again. The loop calls the function once for each small list: "
                 "<code>draw_flower(flower[X], flower[Y], flower[SIZE])</code>."),
    ]

    snow_template = L(
        "def draw_snowman(x, y, size):\n"
        "    arcade.draw_circle_filled(x, y, size, arcade.color.WHITE)\n"
        "    arcade.draw_circle_filled(x, y {1}, size * 0.7, arcade.color.WHITE)\n"
        "    arcade.draw_circle_filled({2}, y {3}, {4}, arcade.color.{5})",
        "def draw_snowman(x, y, size):\n"
        "    pygame.draw.circle(screen, WHITE, (x, y), size)\n"
        "    pygame.draw.circle(screen, WHITE, (x, y {1}), size * 0.7)\n"
        "    pygame.draw.circle(screen, {5}, ({2}, y {3}), {4})")
    snow_fills = {1: L("+ size * 1.4", "- size * 1.4"), 2: "x", 3: L("+ size * 2.4", "- size * 2.4"),
                  4: "size * 0.45", 5: "WHITE"}
    snowman = [
        dict(fills=[1], kind="pick",
             q="A snowman is three white balls, each smaller than the one under it. The first line draws the "
               "bottom ball, centred on (x, y). The middle ball sits above it. What goes in blank 1?",
             options=[L("<code>+ size * 1.4</code>", "<code>- size * 1.4</code>"),
                      L("<code>- size * 1.4</code>", "<code>+ size * 1.4</code>"),
                      "<code>+ 1.4</code>", "<code>* 1.4</code>"],
             answer="A",
             why=L("In arcade, y gets bigger going up, so above is +. Moving by <code>size * 1.4</code> keeps the "
                   "snowman the right shape at any size; <code>+ 1.4</code> moves the ball only 1.4 pixels.",
                   "In pygame, y gets smaller going up, so above is -. Moving by <code>size * 1.4</code> keeps the "
                   "snowman the right shape at any size; <code>+ 1.4</code> moves the ball only 1.4 pixels.")),
        dict(fills=[2, 3], kind="write",
             q="The last line draws the head. Blanks 2 and 3 are where its centre is: straight above the bottom "
               "ball's centre, <code>size * 2.4</code> higher. What goes in them?",
             answer_text="<code>x</code> and <code>" + snow_fills[3] + "</code>. Straight above means the same x."),
        dict(fills=[4, 5], kind="write",
             q="Blanks 4 and 5: the head's radius is <code>size * 0.45</code>, and it is white like the rest. "
               "What goes in them?",
             answer_text="<code>size * 0.45</code> and <code>WHITE</code>."),
    ]
    call_snowman = [
        dict(kind="write",
             q="What call draws a snowman whose bottom ball has a radius of 40, at x 600 and y "
               + L("150", "450") + "?",
             answer_text="<code>draw_snowman(600, " + L("150", "450") + ", 40)</code>, in " + draw_place + "."),
    ]

    own = [
        "Now write a drawing function of your own. Pick a thing made of a few shapes: a tree, a house, a car, "
        "a face, a rocket, a cat. Plan it first:",
        '<ol class="plan">'
        '<li>Sketch the thing and mark its centre. That point is (x, y). The button under this list shows a '
        'sketch plan for a tree.</li>'
        '<li>Name the function <code>draw_</code> and the thing, with parameters <code>x, y, size</code>.</li>'
        '<li>For each shape, work out where it is from the centre, using <code>size</code>: <code>x + size</code>, '
        '<code>y ' + L("+", "-") + ' size * 2</code>, and so on. No fixed numbers inside the function.</li>'
        '<li>Call it three times in ' + draw_place + ' with different numbers. Three things at three places '
        'and sizes means the function works.</li>'
        '<li>Then use it in your own idea from Part D: call it in the <code>for</code> loop in place of the circle.</li>'
        '</ol>',
    ]
    own_check = dict(q="Your <code>draw_house(x, y, size)</code> draws every house in the same place and at the same "
                       "size, whatever numbers you call it with. What is the most likely reason?",
                     options=["The lines inside the function use fixed numbers, such as 400, in place of "
                              "<code>x</code>, <code>y</code> and <code>size</code>",
                              "The function's name is too long",
                              "You called it three times",
                              "The parameters have commas between them"],
                     answer="A",
                     why="If a line inside says 400 and not <code>x</code>, the number given in the call is never "
                         "used. Work every position and size out from the parameters.")
    own_example = [
        "A tree is a brown trunk with a green circle of leaves on top. Mark (x, y) in the middle of the trunk, "
        "and let <code>size</code> be the radius of the leaves.",
        '<ul><li>The trunk is half a <code>size</code> wide, so it runs from <code>x - size / 4</code> to '
        '<code>x + size / 4</code> across. It is two <code>size</code>s tall, so it runs from one <code>size</code> '
        'below the centre to one <code>size</code> above it.</li>'
        '<li>The leaves are a circle of radius <code>size</code>, straight above the centre, <code>size * 1.8</code> '
        + L("higher: <code>y + size * 1.8</code>.", "higher: <code>y - size * 1.8</code>, because up is - in pygame.")
        + '</li></ul>',
        "The function, and a program that calls it three times:",
    ]
    tree_program = ARCADE_TREES if a else PYGAME_TREES
    tree = "\n".join(tree_program.split("\n")[[i for i, l in enumerate(tree_program.split("\n")) if l.startswith("def draw_tree")][0]:][:3])
    return dict(intro=intro, picture=picture, own_example=own_example, tree=tree, tree_program=tree_program,
                tree_run=dict(frames=10, shots=[10], captions=["Three calls to draw_tree, at three places and sizes"]),
                flower=ladder(template, fills, flower_items, garden),
                after_ladder=after_ladder,
                snowman=ladder(snow_template, snow_fills, snowman, garden), call_snowman=call_snowman, own=own, own_check=own_check, garden=garden,
                garden_run=dict(frames=10, shots=[10], random=True,
                                captions=["The garden program, on one run"]))
