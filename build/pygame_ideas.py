"""The big ideas page for the pygame version: seven patterns, where each appeared, and a remix."""
from stages import stage
from style import code_block
import pygame_programs as A

IDEAS_INTRO = [
    "A <b>pattern</b> is a few lines of code that solve one small problem. Once you know a pattern, you can use "
    "it again in a program that looks nothing like the one you learned it in.",
    "Today's four programs are built from seven patterns. Each one is shown here with the lines that make it, "
    "the places it appeared today, and something new you could make with it. The names in the code will "
    "change from program to program. The shape of the lines stays the same.",
]

IDEAS_PLAN = dict(
    intro=["Before you type a program of your own, answer these five questions on paper. Each answer tells you "
           "which pattern to use. To see how the questions work, each one has a button with its answer for Fish "
           "tank: fish that swim across a tank, and a diver you move to say hello to them."],
    questions=[
        ("What things are in the window?",
         "One kind of thing that there are many of is a list of small lists (big idea 1). ",
         "Many fish, so the fish are a list of small lists called <code>school</code>. One diver, so the diver is "
         "one small list, <code>diver = [x, y]</code>."),
        ("What numbers does one thing need?",
         "Write them in order and give each position a name, such as <code>X</code>, <code>Y</code> and <code>SIZE</code>. ",
         "A fish needs an x, a y, a size and a speed: <code>[x, y, size, speed]</code>, with <code>X = 0</code>, "
         "<code>Y = 1</code>, <code>SIZE = 2</code> and <code>SPEED = 3</code>."),
        ("What changes in every frame?",
         "Those lines go in the update part of the frame loop (big ideas 2 and 5). ",
         "Each fish's x gets bigger by its own speed, which is big idea 5. The diver moves while an arrow key is "
         "held. These lines go in the update part of the frame loop."),
        ("What happens at an edge?",
         "The thing can turn round (big idea 3) or wrap (big idea 4). ",
         "A fish that swims out on the right comes back on the left. That is wrapping, big idea 4."),
        ("What does the player do, and what happens when two things touch?",
         "Keys are big idea 7 and touching is big idea 6. ",
         "The diver moves with the four arrow keys (big idea 7). When the diver touches a fish, the hello count "
         "goes up by 1 and the fish goes back to the left edge (big idea 6)."),
    ],
    outro=["Then type the program in the same order as every file today: the names at the top, the functions, the "
    "lines that open the window, the lines that make the lists, and the frame loop.",],
)

BUBBLES = '''
import pygame
import random

WIDTH = 800
HEIGHT = 600
WATER = (0, 0, 128)
WHITE = (255, 255, 255)
BUBBLE_COUNT = 40

X = 0
Y = 1
SIZE = 2

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bubbles")
clock = pygame.time.Clock()

bubbles = []
for i in range(BUBBLE_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(5, 25)
    bubbles.append([x, y, size])

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    for bubble in bubbles:
        bubble[Y] = bubble[Y] - 60 / bubble[SIZE]

        if bubble[Y] < 0:
            bubble[Y] = HEIGHT

    # draw
    screen.fill(WATER)
    for bubble in bubbles:
        pygame.draw.circle(screen, WHITE, (bubble[X], bubble[Y]), bubble[SIZE], 2)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''.lstrip("\n")

CATCH = '''
import pygame
import random

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
GOLD = (255, 215, 0)
SILVER = (192, 192, 192)
DROP_COUNT = 8
CUP_R = 30
CUP_SPEED = 6

X = 0
Y = 1
SIZE = 2


def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch")
clock = pygame.time.Clock()

drops = []
for i in range(DROP_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(3, 6)
    drops.append([x, y, size])

cup = [400, 560]
caught = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        cup[X] = cup[X] - CUP_SPEED
    if keys[pygame.K_RIGHT]:
        cup[X] = cup[X] + CUP_SPEED

    for drop in drops:
        drop[Y] = drop[Y] + drop[SIZE]
        gap = distance(drop[X], drop[Y], cup[X], cup[Y])

        if gap < CUP_R + drop[SIZE]:
            caught = caught + 1
            print(f"Caught: {caught}")
            drop[Y] = 0
            drop[X] = random.randint(0, WIDTH)
        if drop[Y] > HEIGHT:
            drop[Y] = 0
            drop[X] = random.randint(0, WIDTH)

    # draw
    screen.fill(SKY)
    for drop in drops:
        pygame.draw.circle(screen, GOLD, (drop[X], drop[Y]), drop[SIZE])
    pygame.draw.circle(screen, SILVER, (cup[X], cup[Y]), CUP_R)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''.lstrip("\n")

STARS = stage(A.STARS, 1)
SNOW = stage(A.SNOW, 3)
PIN = stage(A.PINBALL, 5)

IDEAS = [
    dict(
        title="A list of small lists",
        what=["When a program has many things of one kind, each thing is a small list of its numbers, and all the "
              "things go in one big list. One loop makes them. One loop changes them. One loop draws them. The "
              "program is the same length for 5 things as for 500.",
              "Each position in the small list gets a name, so the code says <code>star[GLOW]</code> and not <code>star[3]</code>."],
        source=STARS,
        code='''X = 0
Y = 1
SIZE = 2
GLOW = 3
CHANGE = 4

stars = []
for i in range(STAR_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(1, 3)
    glow = random.randint(DIMMEST, BRIGHTEST)
    change = random.choice([-FADE, FADE])
    stars.append([x, y, size, glow, change])
''',
        where=["Part 1: each star is <code>[x, y]</code>.",
               "Part 2: each star is <code>[x, y, size, glow, change]</code>.",
               "Part 3: each snowflake is <code>[x, y, size]</code>.",
               "Part 4: each bumper is <code>[x, y, radius]</code>. The ball is one list of four numbers."],
        remix=["Pick a thing that there could be many of: fireflies, fish, raindrops, cars, balloons. Write down "
               "the numbers one of them needs. A fish might need an x, a y, a size and a speed. Name the positions, "
               "then write the loop that makes 20 of them."],
        remix_answer=["Fish. One fish needs an x, a y, a size and a speed, so the positions are named:",
                      code_block("X = 0\nY = 1\nSIZE = 2\nSPEED = 3"),
                      "And the loop that makes 20 of them:",
                      code_block("school = []\nfor i in range(20):\n    x = random.randint(0, WIDTH)\n"
                                 "    y = random.randint(0, HEIGHT)\n    size = random.randint(10, 25)\n"
                                 "    speed = random.randint(1, 4)\n    school.append([x, y, size, speed])")],
    ),
    dict(
        title="Set up once, then update and draw",
        what=["Every moving program today has the same three places for code. The lines above the frame loop "
              "run one time and make the lists. The update part of the frame loop changes the numbers. The draw "
              "part draws the numbers as they are now.",
              "The frame loop runs 60 times a second. Each frame changes the picture a little, and 60 small "
              "changes a second look like smooth movement."],
        source=SNOW,
        code='''running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    for flake in flakes:
        flake[Y] = flake[Y] + flake[SIZE]

    # draw
    screen.fill(SKY)
    for flake in flakes:
        pygame.draw.circle(screen, WHITE, (flake[X], flake[Y]), flake[SIZE])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
''',
        where=["Part 1 has only drawing lines in its frame loop, because nothing changes.",
               "Parts 2, 3 and 4 all have an update part and a draw part, marked with the comments <code># update</code> and <code># draw</code>."],
        remix=["When you plan a program, sort every line you think of into one of the three places. Does it happen "
               "one time at the start? Does it change a number? Does it draw? If a drawing line is in "
               "the update part or a line that changes a number is in the draw part, move it."],
        remix_answer=["Three lines from a Fireflies program, sorted:",
                      "<ul><li><code>fireflies.append([x, y, size, glow, change])</code> happens one time at the start, "
                      "above the frame loop.</li>"
                      "<li><code>fly[Y] = fly[Y] - 1</code> changes a number, so it goes in the update part.</li>"
                      "<li><code>pygame.draw.circle(screen, color, (fly[X], fly[Y]), fly[SIZE])</code> draws, so it goes "
                      "in the draw part.</li></ul>"],
    ),
    dict(
        title="Back and forth between two limits",
        what=["A number goes up until it passes a top limit and then down until it passes a bottom limit, again "
              "and again. A second number, the change, is added in every frame. Two gates set the change: one "
              "at each limit."],
        source=STARS,
        code='''star[GLOW] = star[GLOW] + star[CHANGE]

if star[GLOW] > BRIGHTEST:
    star[CHANGE] = -FADE
if star[GLOW] < DIMMEST:
    star[CHANGE] = FADE
''',
        where=["Part 2: a star's glow goes between <code>DIMMEST</code> and <code>BRIGHTEST</code>.",
               "Part 4: the ball's x goes between the left wall and the right wall. The gates there use <code>abs</code> to set the direction."],
        remix=["Use the pattern on a different number. On a size, a circle grows and shrinks like a balloon being "
               "blown up and let down. On an x, a guard walks back and forth along a wall. On the red number of "
               "a colour, a light fades from red to black and back."],
        remix_answer=["A balloon that grows and shrinks. The balloon is <code>[x, y, size, change]</code>, and these "
                      "lines go in the update part:",
                      code_block("balloon[SIZE] = balloon[SIZE] + balloon[CHANGE]\n\n"
                                 "if balloon[SIZE] > 80:\n    balloon[CHANGE] = -1\n"
                                 "if balloon[SIZE] < 20:\n    balloon[CHANGE] = 1"),
                      "The shape is the same as the star's glow: add the change, then one gate at each limit."],
    ),
    dict(
        title="Wrap at an edge",
        what=["When a thing leaves the window through one edge, a gate puts it back at the opposite edge. The "
              "things never run out, and the program never has to make new ones."],
        source=SNOW,
        code='''if flake[Y] > HEIGHT:
    flake[Y] = 0
if flake[X] < 0:
    flake[X] = WIDTH
if flake[X] > WIDTH:
    flake[X] = 0
''',
        where=["Part 3: snow that leaves at the bottom comes back at the top, and snow that leaves at one side comes back at the other."],
        remix=["Turn the snow upside down. Bubbles rise, so their y gets smaller, and they wrap from the top edge "
               "back to the bottom. Or make cars that drive to the right and wrap from the right edge to the left."],
        program=BUBBLES,
        program_says=["Bubbles. The y gets smaller in every frame, and the gate checks the top edge. A small "
                      "bubble rises faster than a big one, because 60 is divided by the size. The fifth value "
                      "given to <code>pygame.draw.circle</code>, the 2, draws the circle as an outline that is 2 thick."],
        run=dict(frames=60, shots=[60], random=True, captions=["After 60 frames, on one run"]),
    ),
    dict(
        title="Speed and gravity",
        what=["A thing that moves has a speed: how far it goes in one frame. The speed is added to the position in every frame.",
              "Gravity is a small amount added to the speed up or down in every frame. The thing falls "
              "faster and faster, the way a real ball does. A thing thrown upward slows down, stops, and comes back down."],
        source=PIN,
        code='''ball[SPEED_Y] = ball[SPEED_Y] + GRAVITY
ball[X] = ball[X] + ball[SPEED_X]
ball[Y] = ball[Y] + ball[SPEED_Y]
''',
        where=["Part 4: the pinball. The bumpers and the flippers work by setting the ball's two speeds."],
        remix=["Make a fountain: a list of drops that each start at the bottom with a random speed up and a small "
               "random speed across, and are sent back to the start when they fall out. Or make a character jump: "
               "when the up arrow key is down and the character is on the ground, set its speed up or down to -10, which moves it up."],
        remix_answer=["A jump. The character is <code>hero = [x, y, speed_y]</code>, with <code>SPEED_Y = 2</code>, and <code>GROUND</code> is the y of the "
                      "ground. These lines go in the update part:",
                      code_block("if keys[pygame.K_UP] and hero[Y] == GROUND:\n    hero[SPEED_Y] = -10\n\n"
                                 "hero[SPEED_Y] = hero[SPEED_Y] + GRAVITY\nhero[Y] = hero[Y] + hero[SPEED_Y]\n\n"
                                 "if hero[Y] > GROUND:\n    hero[Y] = GROUND\n    hero[SPEED_Y] = 0"),
                      "Up is - in pygame, so the jump sets the speed to -10 and gravity adds. The last gate stops the "
                      "fall at the ground. It also puts the character exactly on <code>GROUND</code>, so the first gate "
                      "lets it jump again."],
    ),
    dict(
        title="Touching is a distance",
        what=["Two circles are touching when the distance between their centres is less than their two radii "
              "added together. The function <code>distance</code> works out the distance, and one gate does the comparison.",
              "What happens inside the gate is up to you: a bounce, a point, a sound, the end of the game."],
        source=PIN,
        code='''def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5

gap = distance(ball[X], ball[Y], bumper[X], bumper[Y])
if gap < BALL_R + bumper[RADIUS]:
''',
        where=["Part 4: the ball and each bumper."],
        remix=["Make a catching game. Gold drops fall like snow. You move a cup along the bottom with the arrow "
               "keys. When a drop touches the cup, you get a point and the drop goes back to the top."],
        program=CATCH,
        program_says=["Catch. This one program uses five of today's patterns: a list of small lists, update and "
                      "draw, wrapping, the arrow keys, and touching. The number caught is printed in the terminal."],
        run=dict(frames=240, shots=[240], random=True, keys=[["RIGHT", 1, 40], ["LEFT", 80, 150]], terminal=4,
                 captions=["After 240 frames with the arrow keys used, on one run"]),
    ),
    dict(
        title="Is the key down right now?",
        what=["<code>keys = pygame.key.get_pressed()</code> asks which keys are down in this frame. "
              "<code>keys[pygame.K_LEFT]</code> is True while the left arrow key is held down. A gate "
              "in the update part checks it in every frame, so the thing keeps moving for as long as the key is held."],
        source=SNOW,
        code='''keys = pygame.key.get_pressed()
if keys[pygame.K_LEFT]:
    flake[X] = flake[X] - WIND
if keys[pygame.K_RIGHT]:
    flake[X] = flake[X] + WIND
''',
        where=["Part 3: the wind on the snow.", "Part 4: the two flippers."],
        remix=["Move one thing with four keys. <code>pygame.K_UP</code> and <code>pygame.K_DOWN</code> are the "
               "other two arrow keys, and <code>pygame.K_SPACE</code> is the space bar. Put a circle in a list "
               "<code>[x, y]</code> and write four gates, one for each arrow key."],
        remix_answer=["The circle is <code>dot = [x, y]</code>. These lines go in the update part:",
                      code_block("keys = pygame.key.get_pressed()\n"
                                 "if keys[pygame.K_LEFT]:\n    dot[X] = dot[X] - 5\n"
                                 "if keys[pygame.K_RIGHT]:\n    dot[X] = dot[X] + 5\n"
                                 "if keys[pygame.K_UP]:\n    dot[Y] = dot[Y] - 5\n"
                                 "if keys[pygame.K_DOWN]:\n    dot[Y] = dot[Y] + 5"),
                      "In pygame, y gets smaller going up, so the up gate takes away."],
    ),
]
