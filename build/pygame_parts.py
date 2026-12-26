"""The pygame version of the course: the hub text and parts 1 and 2. Same parts, same
timing and same four programs as the arcade version, for a room where arcade will not
install. Edit here, then run render.py."""
from stages import stage
from style import link
import pygame_programs as G
import figures
from pygame_parts_b import PART3, PART4
from pygame_ideas import IDEAS, IDEAS_INTRO, IDEAS_PLAN

N = "Jonathan"

# ------------------------------------------------------------------------------ part 1
SETUP = (
    '<section class="opener"><p class="chunk-no">Setup check &middot; 8 minutes</p>'
    '<h2>Check that pygame is installed</h2>'
    '<p><b>pygame</b> is a Python library for drawing shapes in a window and making them move. '
    'A library is code that someone else wrote and that your program can use after an '
    '<code>import</code> line. pygame does not come with Python, so it has to be installed once on each computer.</p>'
    '<p>In VS Code, open the terminal (the Terminal menu, then New Terminal) and type this line:</p>'
    '<pre class="out">python3 -m pip install pygame</pre>'
    '<p>Then type the program in chunk 1 and run it. If a dark blue window opens, pygame works on your computer.</p>'
    '<table><tr><th>What you see</th><th>What to do</th></tr>'
    '<tr><td><code>ModuleNotFoundError: No module named \'pygame\'</code></td>'
    '<td>pygame is not installed for the Python that VS Code is using. Run the install line again in the VS Code terminal.</td></tr>'
    '<tr><td><code>AttributeError: module \'pygame\' has no attribute \'init\'</code></td>'
    '<td>Your own file is named <code>pygame.py</code>, so Python imported your file in place of the library. '
    'Rename your file to <code>' + N + '_night.py</code>.</td></tr>'
    '<tr><td>The program runs with no error but you see no window</td>'
    '<td>The window may be behind VS Code. Look for a new Python icon in the Dock and click it.</td></tr>'
    '</table></section>'
)

P1C1 = dict(
    named=[('Game loop', 'The frame loop is what programmers call the game loop. Almost every game ever written has one.'), ("Flag", "<code>running</code> is a flag: a variable that only says yes (1) or no (0). The loop keeps going while it is 1, and closing the window sets it to 0."), ('Event loop', 'The <code>for</code> loop over <code>pygame.event.get()</code> handles events, things that happen such as a click on the close button, so it is called the event loop.'), ('Named constant', 'Writing <code>WIDTH</code> in place of a bare 800 is called using a named constant; a bare number with no name is called a magic number, and programmers try to avoid them.')],
    title="Open a window",
    teach=[
        "This program opens an empty window. A colour is three numbers in round brackets: how much red, green "
        "and blue light it has, each from 0 to 255. <code>SKY</code> is a dark blue.",
        "<code>pygame.init()</code> starts pygame. <code>pygame.display.set_mode((WIDTH, HEIGHT))</code> makes a "
        "window that is <code>WIDTH</code> wide and <code>HEIGHT</code> tall, and the window is saved in the "
        "variable <code>screen</code>. The size has its own pair of round brackets, so there are two opening brackets together.",
        "The <code>while running:</code> loop is the <b>frame loop</b>. One trip round the loop is called one "
        "<b>frame</b>. In each frame, the <code>for</code> loop checks if you have closed the window, "
        "<code>screen.fill(SKY)</code> fills the whole window with one colour, and "
        "<code>pygame.display.flip()</code> shows the finished frame. <code>clock.tick(60)</code> makes the loop run 60 frames a second.",
        "Every program today has these lines. Type them as they are.",
    ],
    code=stage(G.NIGHT, 1),
    run=dict(frames=30, shots=[30], caption="What the window shows"),
    predict=dict(
        q="<code>WIDTH</code> is 800 and <code>HEIGHT</code> is 600. What shape will the window be?",
        right="Wider than it is tall",
        why="The window is 800 wide and 600 tall, so it is wider than it is tall. Nothing is drawn on the dark "
            "blue background yet, because the frame loop has only the <code>fill</code> line.",
        wrong=[("Taller than it is wide", "WIDTH is the first number given to set_mode and it is the bigger number, so the window is wider."),
               ("A square", "A square window would need WIDTH and HEIGHT to be the same number.")],
    ),
)

P1C2 = dict(
    title="Where a shape goes: x and y",
    teach=[
        "Every point in the window has two numbers. <b>x</b> is how far the point is from the left edge. "
        "<b>y</b> is how far the point is from the top edge. The point (0, 0) is the top left corner, and y gets bigger as you go down.",
        "<code>pygame.draw.circle(screen, MOON, (650, 120), 50)</code> draws a filled circle. The four values are "
        "the window to draw on, the colour, the centre as an (x, y) pair, and the radius.",
    ],
    figure=figures.coords(False, py=120),
    code=stage(G.NIGHT, 2),
    run=dict(frames=30, shots=[30], caption="What the window shows"),
    predict=dict(
        q="The window is 800 wide and 600 tall. The circle's centre is at x = 650 and y = 120. "
          "In which corner of the window will the circle be?",
        right="Near the top right corner",
        why="650 is most of the way across from the left edge, so the circle is on the right. 120 is a short "
            "way down from the top edge, so the circle is near the top.",
        wrong=[("Near the bottom right corner", "y is counted from the top edge, and 120 out of 600 is close to the top."),
               ("Near the top left corner", "x is counted from the left edge, and 650 out of 800 is far from the left edge.")],
    ),
)

P1C3 = dict(
    title="Two hills: what is drawn last is on top",
    teach=[
        "A hill can be the top of a very big circle. <code>pygame.draw.circle(screen, HILL, (0, 1000), 640)</code> "
        "has its centre at y = 1000, and the window stops at y = 600, so the centre is below the window. The "
        "radius is 640, so the top of the circle is at 1000 - 640 = 360. You see only that top part, and it "
        "looks like the side of a hill.",
        "The second circle is even bigger, and its colour is a darker green. The top of it is at 1300 - 830 = 470.",
        "pygame draws the shapes in the order of the lines. A shape drawn later "
        "covers any part of an earlier shape that is in the same place.",
    ],
    code=stage(G.NIGHT, 3),
    run=dict(frames=30, shots=[30], caption="What the window shows"),
    predict=dict(
        q="The dark hill's line comes after the first hill's line. In the place where the two hills overlap, which hill will you see?",
        right="The dark hill",
        why="The dark hill is drawn after the first hill, so it covers a part of the first hill. That makes the "
            "dark hill look closer to you.",
        wrong=[("The first hill", "The first hill is drawn first, and then the dark hill is drawn over a part of it."),
               ("A mix of the two greens", "pygame does not mix the two colours. The shape drawn later covers the shape under it.")],
    ),
)

P1C4 = dict(
    named=[('List of records', 'One small list for each thing, all in one big list, is called a list of records. Each small list is one record.'), ('Counted loop', '<code>for i in range(STAR_COUNT):</code> runs its lines a set number of times, so it is called a counted loop.'), ('For-each loop', '<code>for star in stars:</code> visits every item of a list in turn, so it is called a for-each loop.')],
    named_after=[('Building a list', 'Starting with an empty list and adding one item each time round a loop with <code>append</code> is called building a list.'), ('Indexing', 'Getting one number out of a list by its position, as <code>star[X]</code> does, is called indexing. A name like <code>X</code> for a position makes it easy to read.')],
    title="A hundred stars: a list of small lists",
    teach=[
        "One star needs two numbers, its x and its y. We keep them together in a small list, such as "
        "<code>[312, 60]</code>. All the stars go in one big list called <code>stars</code>. So <code>stars</code> "
        "is a <b>list of lists</b>: each item in it is one star.",
        "In a star, the x is at position 0 and the y is at position 1. The lines <code>X = 0</code> and "
        "<code>Y = 1</code> give those positions names, so we can write <code>star[X]</code> and <code>star[Y]</code>.",
        "The loop above the frame loop makes the stars. It runs one time. "
        "<code>random.randint(0, WIDTH)</code> picks a whole number from 0 to <code>WIDTH</code>.",
        "The loop inside the frame loop draws every star in the list. It runs in every frame.",
    ],
    code=stage(G.NIGHT, 4),
    run=dict(frames=30, shots=[30], random=True, caption="What the window shows"),
    predict=dict(
        q="The frame loop runs 60 times a second. Will the stars move while the program runs?",
        right="No. The stars stay where they are.",
        why="The list <code>stars</code> is made one time, by the loop above the frame loop. The frame loop only "
            "reads the list, so it draws the same stars in the same places in every frame. "
            "Run the program again and the stars are in new places, because the list is made again.",
        wrong=[("Yes. Each star jumps to a new random place 60 times a second.",
                "The lines that call random.randint are above the frame loop, so they do not run again while the window is open."),
               ("The stars appear one at a time.", "The for loop inside the frame loop draws all 100 stars in every frame.")],
    ),
    after=["Your stars will be in different places, because <code>random</code> picks different numbers on each run."],
)

P1_HINGE = dict(
    q="You want a second moon near the bottom left corner of the window. Which line draws it there?",
    right="pygame.draw.circle(screen, MOON, (100, 520), 30)",
    why="x = 100 is close to the left edge. y = 520 is far down from the top edge, so it is close to the bottom.",
    wrong=[("pygame.draw.circle(screen, MOON, (100, 80), 30)",
            "y is counted from the top edge, so y = 80 is near the top. This circle is near the top left corner."),
           ("pygame.draw.circle(screen, MOON, (700, 520), 30)",
            "x is counted from the left edge, so x = 700 is near the right edge. This circle is near the bottom right corner.")],
)

NIGHT_FINAL = stage(G.NIGHT, 5)

P1_BUILD = dict(
    minutes=15, title="Your night scene",
    intro=[
        "You are drawing what you would see from a window at night: a dark sky, stars, a moon, two hills, "
        "and a small house with one lit window.",
        "The house is new. Its wall is a rectangle. <code>pygame.draw.rect(screen, WALL, (480, 400, 120, 80))</code> "
        "draws it. The four numbers in the inner brackets are its left side, its top, its width and its height.",
        "The roof is a triangle, drawn with "
        "<code>pygame.draw.polygon</code>, which takes a list of corners, each one an (x, y) pair. "
        "The lit window is a small yellow rectangle drawn after the wall, so it is on top of the wall.",
    ],
    passes=[dict(program=NIGHT_FINAL, steps=[
        dict(line="screen = pygame.display.set_mode((WIDTH, HEIGHT))",
             q="This line makes the window. Its size is a pair: how wide, then how tall.",
             blank="screen = pygame.display.set_mode((____, ____))", right=("WIDTH", "HEIGHT"),
             why="The size is written as (how wide, how tall), so <code>WIDTH</code> comes first.",
             wrong=[(("HEIGHT", "WIDTH"), "That makes a window 600 wide and 800 tall, and the shapes on the right side of the scene would be cut off."),
                    (("WIDTH", "WIDTH"), "That makes a square window, 800 wide and 800 tall.")]),
        dict(line="    x = random.randint(0, WIDTH)",
             q="Each star gets a random x somewhere between the left edge and the right edge.",
             blank="    x = random.randint(0, ____)", right="WIDTH",
             why="x goes from 0 at the left edge to <code>WIDTH</code> at the right edge.",
             wrong=[("HEIGHT", "HEIGHT is 600, so no star would have an x past 600 and the right side of the sky would be empty."),
                    ("STAR_COUNT", "STAR_COUNT is 100, so every star would be in a strip 100 wide at the left edge.")]),
        dict(line="    stars.append([x, y])",
             q="This line puts the new star at the end of the list <code>stars</code>.",
             blank="    stars.____([x, y])", right="append",
             why="<code>append</code> adds one item to the end of a list. The item here is the small list <code>[x, y]</code>.",
             wrong=[("add", "A list has no function called add. Python would stop with an error."),
                    ("insert", "insert needs two values, a position and the item. With one value Python would stop with an error.")]),
        dict(line="    screen.fill(SKY)",
             q="The first drawing line of every frame covers the whole window with the sky colour.",
             blank="    screen.____(SKY)", right="fill",
             why="<code>screen.fill</code> covers the whole window with one colour. It goes first, so every shape is drawn on top of the sky.",
             wrong=[("clear", "A pygame window has no function called clear. Python would stop with an error."),
                    ("flip", "flip belongs to pygame.display, and it shows the finished frame. It does not take a colour.")]),
        dict(line="        pygame.draw.circle(screen, WHITE, (star[X], star[Y]), 2)",
             q="This line draws one star. The centre is an (x, y) pair.",
             blank="        pygame.draw.circle(screen, WHITE, (star[____], star[____]), 2)", right=("X", "Y"),
             why="The centre is written as (x, y). <code>star[X]</code> is this star's x and <code>star[Y]</code> is its y.",
             wrong=[(("Y", "X"), "This gives the star's y where the x belongs and its x where the y belongs, so every star is drawn in the wrong place."),
                    (("X", "X"), "This uses the star's x for both numbers, so every star is drawn on one slanted line.")]),
        dict(line="    pygame.draw.rect(screen, WALL, (480, 400, 120, 80))",
             q="The wall is 80 tall and its bottom is at y = 480, so that it stands on the dark hill. The second number is the y of its top.",
             blank="    pygame.draw.rect(screen, WALL, (480, ____, 120, 80))", right="400",
             why="The bottom of the wall is at y = 480 and the wall is 80 tall, so its top is at 480 - 80 = 400.",
             wrong=[("0", "y = 0 is the top edge, so the wall would hang from the top of the window."),
                    ("480", "y = 480 is where the bottom of the wall should be. With its top there, the wall would be on the hill and not above it.")]),
        dict(line="    pygame.draw.polygon(screen, ROOF, [(460, 400), (620, 400), (540, 330)])",
             q="The roof is a triangle. Its first two corners are at (460, 400) and (620, 400), along the top of the wall. The third corner is the point of the roof.",
             blank="    pygame.draw.polygon(screen, ROOF, [(460, 400), (620, 400), (540, ____)])", right="330",
             why="The point of the roof is above the top of the wall. y is counted from the top edge, so a point higher up has a smaller y.",
             wrong=[("400", "All three corners would have y = 400, so they would be on one flat line and there would be no triangle to see."),
                    ("480", "y = 480 is the bottom of the wall, so the triangle would point down over the wall.")]),
        dict(line="    pygame.display.flip()",
             q="When every shape of the frame is drawn, this line shows the finished frame in the window.",
             blank="    pygame.display.____()", right="flip",
             why="<code>pygame.display.flip()</code> shows everything drawn since the last flip. With no flip, the window never shows the drawing.",
             wrong=[("show", "pygame.display has no function called show. Python would stop with an error."),
                    ("tick", "tick belongs to the clock. It sets how many frames run in a second.")]),
    ])],
    run=dict(frames=30, shots=[30], random=True, captions=["The finished window, on one run"]),
    sheet=[("The moon", "Near the top right corner"),
           ("The hills", "A dark green hill in front of a lighter one"),
           ("The stars", "Small white dots all over the sky. The hills cover a few of them"),
           ("The house", "A wall, a roof with its point at the top, one yellow window")],
)

PART1 = dict(
    num=1, slug="pygame_part1_window_and_shapes", title="The pygame window", minutes=45,
    subtitle="Open a window, place shapes with x and y, and draw a night scene.",
    file=N + "_night.py",
    new=["the pygame library", "the frame loop", "a colour as three numbers", "x and y",
         "<code>pygame.draw.circle</code>", "<code>pygame.draw.rect</code>", "<code>pygame.draw.polygon</code>",
         "a list of lists"],
    setup=SETUP,
    chunks=[P1C1, P1C2, P1C3, P1C4], hinge=P1_HINGE, build=P1_BUILD,
    exits=dict(
        floor="Your file runs with no error and shows the sky, the stars, the moon and the two hills.",
        middle="Your scene also has the house, with its roof and its lit window.",
        stretch="Change the scene so it is yours. Add a third hill, or a door on the house. For a crescent moon, "
                "draw a second circle in the sky colour a little to one side of the moon, after the moon's line."),
    ideas=[("A list of small lists",
            "Each star is a small list, <code>[x, y]</code>, and all the stars are in one big list. One loop makes "
            "them and one loop draws them, however many there are."),
           ("Set up once, draw many times",
            "The lines above the frame loop run one time. The lines inside the frame loop run 60 times a second.")],
    teacher=dict(
        timing=[("Setup check and the first window (chunk 1)", 12), ("Chunk 2, x and y", 5),
                ("Chunk 3, drawing order", 5), ("Chunk 4, the list of stars", 6),
                ("Hinge question", 2), ("Build", 15)],
        pacing="Most of this part is the setup check. If pygame is not working on a machine after five minutes, "
               "pair that student with a neighbour and fix the machine during the build.",
        see=[("A circle appears lower or higher than the student meant.",
              "Ask where y is counted from. In pygame it is the top edge. Point at the figure in chunk 2."),
             ("The window opens and nothing is drawn in it.",
              "<code>pygame.display.flip()</code> is missing, or the drawing lines are not inside the frame loop, one indentation level in."),
             ("<code>TypeError</code> on the <code>set_mode</code> line.",
              "The size needs its own brackets: <code>set_mode((WIDTH, HEIGHT))</code>."),
             ("The house hides the stars near it, or a shape is missing.",
              "Ask which line is drawn later. The later shape is on top.")],
        short="Stop the build at the floor exit. The house is not used again today.",
        files='Finished program: <a href="pygame_night_scene.py">pygame_night_scene.py</a>. The error messages in the '
              'setup table were captured from real runs: Python with no pygame installed, and a file saved as <code>pygame.py</code>.',
    ),
)

# ------------------------------------------------------------------------------ part 2
P2C1 = dict(
    title="Grey: three numbers the same",
    teach=[
        "A colour is three numbers: red, green and blue, each from 0 to 255. When the three numbers are the "
        "same, the colour is a grey. <code>(255, 255, 255)</code> is white, the brightest grey. "
        "<code>(0, 0, 0)</code> is black. The bigger the number, the brighter the grey.",
    ],
    code=stage(G.SOLID, 1),
    run=dict(frames=10, shots=[10], caption="What the window shows"),
    predict=dict(
        q="The three circles are greys. Their numbers are 255, 120 and 40, from left to right. "
          "Which circle will be the hardest to see on the dark sky?",
        right="The right circle, with 40",
        why="40 is close to 0, so the right circle is nearly black, and the sky behind it is dark too.",
        wrong=[("The left circle, with 255", "255 is the largest value a colour number can have, so the left circle is white."),
               ("They will look the same", "Each circle has a different number, so each one is a different grey.")],
    ),
)

P2C2 = dict(
    named=[('State', "The numbers a program keeps from one update to the next, like the star's glow, are called its state."), ('Updating a variable', 'A line that sets a variable to a new value worked out from its old value, like <code>star[GLOW] = star[GLOW] - 2</code>, is called updating a variable; repeated in a loop, it is how state changes a step at a time.'), ('Update, then draw', 'Changing every number first and drawing the picture after, once per frame, is called update-then-draw.')],
    title="Update, then draw",
    teach=[
        "This program has one big star, kept in a list: <code>[400, 300, 60, 250]</code>. Those are its x, its y, "
        "its size and its glow. The <b>glow</b> is the number used for all three numbers of its colour. The names "
        "<code>X</code>, <code>Y</code>, <code>SIZE</code> and <code>GLOW</code> are the four positions in the list.",
        "The frame loop now has two parts, each marked with a comment. Under <code># update</code> are the lines "
        "that change the numbers. Under <code># draw</code> are the lines that draw whatever the numbers are now. "
        "Every frame does the update part first and the draw part after it.",
    ],
    code=stage(G.ONE_STAR, 1),
    run=dict(frames=60, shots=[60], probe="star[GLOW]", probe_at=[60], expect=["frame 60 130"],
             probe_label="star[GLOW] after 60 frames"),
    extra=[dict(run=dict(frames=200, error="ValueError"),
                says="Leave the program running and it stops with an error. After 125 frames the glow is 0. "
                     "The next frame makes it -2, and a colour number cannot be less than 0.")],
    predict=dict(
        q="<code>star[GLOW]</code> starts at 250. Each frame subtracts 2 from it. "
          "What is <code>star[GLOW]</code> after 60 frames?",
        right="130",
        why="60 frames subtract 2 each, which is 120 in all, and 250 - 120 = 130. The star gets dimmer for as long as the program runs.",
        wrong=[("248", "That is the glow after one frame. The frame loop runs again and again, 60 times a second."),
               ("190", "That would be right if each frame subtracted 1. Each frame subtracts 2.")],
    ),
    loop=dict(
        teach=[
            "Where is the loop that makes the star change again and again? Here it is in your file: "
            "<code>while running:</code>. Each trip round the loop is one <b>frame</b>, and "
            "<code>clock.tick(60)</code> makes it go round 60 times a second.",
            "The arcade version of this course looks different, because the loop is hidden. arcade has a loop just "
            "like this one inside <code>arcade.run()</code>, and you give it two functions to call on each trip "
            "round. It works roughly like this:",
        ],
        code="while the_window_is_open:\n    on_update(1 / 60)\n    on_draw()\n    wait_until_a_60th_of_a_second_has_passed()",
        teach2=[
            "So the two libraries do the same thing. In pygame you write the loop yourself. In arcade the loop is "
            "written for you, and you fill in what happens on each trip round.",
        ],
        questions=[
            dict(q="Which line makes the glow change again and again?",
                 right="while running:",
                 why="Everything indented under <code>while running:</code> runs once per frame, 60 times a second, until you close the window.",
                 wrong=[("for event in pygame.event.get():", "That loop goes through the things that happened in one frame, such as a click on the close button."),
                        ("clock.tick(60)", "That line sets how fast the loop goes round. Without the while loop there would be nothing to go round.")]),
            dict(q="You move the line <code>star[GLOW] = star[GLOW] - 2</code> up, above <code>while running:</code>, with no indent. What happens?",
                 right="The glow goes down by 2 once, and then the star never changes",
                 why="A line above the loop runs one time, before the loop starts. Only lines inside the loop run on every frame.",
                 wrong=[("The star gets dimmer faster", "The line now runs one time, not 60 times a second."),
                        ("The program stops with an error", "The line is still fine Python. It just runs once, before the loop.")]),
        ],
    ),
)

P2C3 = dict(
    title="Dimmer, then brighter, then dimmer again",
    teach=[
        "The star now has a fifth number, its <b>change</b>: how much its glow changes in each frame. "
        "A change of 3 makes the star brighter. A change of -3 makes it dimmer.",
        "Two gates in the update part keep the glow between two limits. When the glow is more than "
        "<code>BRIGHTEST</code>, the change is set to <code>-FADE</code>, so the star starts to get dimmer. When "
        "the glow is less than <code>DIMMEST</code>, the change is set to <code>FADE</code>, so the star starts to get brighter.",
        "The star twinkles for ever because the <code>while running:</code> loop goes round 60 times a second. "
        "Each frame moves the glow one step, and the gates turn it round at the limits.",
    ],
    code=stage(G.ONE_STAR, 2),
    run=dict(frames=60, shots=[60], probe="star[GLOW], star[CHANGE]", probe_at=[1, 2, 3, 4, 5, 6, 7],
             expect=["frame 3 (253, -3)"],
             probe_label="star[GLOW] and star[CHANGE] after each of the first 7 frames"),
    predict=dict(
        q="<code>star[GLOW]</code> starts at 244 and <code>star[CHANGE]</code> starts at 3. <code>BRIGHTEST</code> "
          "is 250. What is the largest value <code>star[GLOW]</code> reaches?",
        right="253",
        why="The glow goes 247, 250, 253. At 250 the gate <code>if star[GLOW] &gt; BRIGHTEST:</code> is still "
            "False, because 250 is not more than 250. At 253 the gate is True and the change becomes -3, so the "
            "next values are 250, 247, 244.",
        wrong=[("250", "At 250 the gate is False, because 250 is not more than 250. The glow goes up one more time."),
               ("255", "The glow goes up 3 at a time from 244, so it is 247, 250, 253. It turns round before 255.")],
    ),
)

P2_HINGE = dict(
    q="You want the stars to twinkle more slowly. Which one change does that?",
    right="Change FADE from 3 to 1",
    why="<code>FADE</code> is how much the glow changes in each frame. With 1, a star takes three times as "
        "many frames to go from dim to bright.",
    wrong=[("Change STAR_COUNT from 150 to 50", "That makes fewer stars. Each star still changes by 3 in every frame."),
           ("Change BRIGHTEST from 250 to 100", "The stars would be dimmer, and each one would reach its limit sooner, so they would twinkle faster.")],
)

STARS_FINAL = stage(G.STARS, 1)

P2_BUILD = dict(
    minutes=17, title="Starry night",
    intro=[
        "You are making a sky of 150 stars that twinkle. Each star gets dimmer and brighter by itself, so the "
        "sky is never the same from one moment to the next.",
        "Each star is a list of five numbers: its x, its y, its size, its glow, and its change. The stars start "
        "with different glows, and some start out getting brighter and some start out getting dimmer. "
        "<code>random.choice([-FADE, FADE])</code> picks one of the two values in the list.",
    ],
    passes=[dict(program=STARS_FINAL, steps=[
        dict(line="    glow = random.randint(DIMMEST, BRIGHTEST)",
             q="Each star starts with a random glow between the two limits.",
             blank="    glow = random.randint(____, ____)", right=("DIMMEST", "BRIGHTEST"),
             why="<code>random.randint</code> takes the smallest value first and the largest second.",
             wrong=[(("BRIGHTEST", "DIMMEST"), "random.randint needs the smaller number first. With 250 and then 60, Python stops with an error."),
                    (("0", "255"), "A star could start at 254 with a change of 3. Its glow would be 257 in the first frame, and pygame would stop with an error.")]),
        dict(line="    stars.append([x, y, size, glow, change])",
             q="The five numbers go into the star in the order of their positions: <code>X</code>, <code>Y</code>, <code>SIZE</code>, <code>GLOW</code>, <code>CHANGE</code>.",
             blank="    stars.append([x, y, ____, ____, change])", right=("size", "glow"),
             why="<code>SIZE</code> is position 2 and <code>GLOW</code> is position 3, so <code>size</code> comes before <code>glow</code>.",
             wrong=[(("glow", "size"), "The glow, a number from 60 to 250, would be used as the radius, so the window would fill with huge circles."),
                    (("SIZE", "GLOW"), "Those are the position numbers 2 and 3, not this star's own values. Every star would have size 2 and glow 3.")]),
        dict(line="        star[GLOW] = star[GLOW] + star[CHANGE]",
             q="In every frame, the star's glow changes by the star's own change.",
             blank="        star[GLOW] = star[GLOW] + star[____]", right="CHANGE",
             why="<code>star[CHANGE]</code> is 3 or -3, so this line makes the star a little brighter or a little dimmer.",
             wrong=[("SIZE", "That adds the star's size in every frame, so the star could only get brighter."),
                    ("GLOW", "That adds the glow to itself, which doubles it. It would pass 255 within three frames and pygame would stop with an error.")]),
        dict(line="        if star[GLOW] > BRIGHTEST:",
             q="This gate is True when the star has become too bright.",
             blank="        if star[GLOW] ____ BRIGHTEST:", right=">",
             why="When the glow is more than <code>BRIGHTEST</code>, the star has to start getting dimmer.",
             wrong=[("<", "That is True for nearly every star all the time, so nearly every star would be told to get dimmer in every frame."),
                    ("==", "The glow changes 3 at a time, so it can go from 248 to 251 and never be equal to 250.")]),
        dict(line="            star[CHANGE] = -FADE",
             q="The star is too bright. Set its change so that it starts to get dimmer.",
             blank="            star[CHANGE] = ____", right="-FADE",
             why="<code>FADE</code> is 3, so <code>-FADE</code> is -3. From the next frame the glow goes down by 3 each time.",
             wrong=[("FADE", "That keeps the change at 3, so the glow keeps going up, passes 255, and pygame stops with an error."),
                    ("0", "With a change of 0 the star would stay at the same glow and stop twinkling.")]),
        dict(line="        color = (star[GLOW], star[GLOW], star[GLOW])",
             q="The star's colour is a grey, so its three numbers are the same: this star's glow.",
             blank="        color = (star[GLOW], star[GLOW], ____)", right="star[GLOW]",
             why="With all three numbers equal to <code>star[GLOW]</code>, the star is a grey that is as bright as its glow.",
             wrong=[("GLOW", "GLOW is the number 3, a position in the list. The blue number would be 3 for every star, so the stars would be yellow and not grey."),
                    ("255", "The blue number would be 255 all the time, so every star would be blue and could never get dim.")]),
    ])],
    run=dict(frames=60, shots=[30, 60], random=True,
             captions=["After 30 frames, on one run", "After 60 frames, on the same run"]),
    sheet=[("How many stars", "150"),
           ("What each star does", "Gets dimmer and brighter, again and again"),
           ("Do all the stars change together?", "No. Each star has its own glow and its own change"),
           ("Errors", "None, however long it runs")],
)

PART2 = dict(
    num=2, slug="pygame_part2_starry_night", title="Starry night", minutes=40,
    subtitle="Make 150 stars twinkle by changing a number a little, 60 times a second.",
    file=N + "_stars.py",
    new=["grey as three equal numbers", "the update part and the draw part of the frame loop",
         "a number that goes up and down between two limits", "<code>random.choice</code>"],
    reuse="a list of lists, the frame loop, <code>pygame.draw.circle</code>, <code>random.randint</code>",
    check=dict(minutes=3, title="Two questions about part 1", body="Answer with a neighbour before you pick.",
               questions=[
                   dict(q="In a pygame window, where is the point (0, 0)?",
                        right="The top left corner",
                        why="x is counted from the left edge and y is counted from the top edge.",
                        wrong=[("The bottom left corner", "y is counted from the top edge, so y = 0 is at the top."),
                               ("The centre of the window", "The centre of an 800 by 600 window is (400, 300).")]),
                   dict(q="One frame draws a red circle and then a blue rectangle in the same place. What do you see there?",
                        right="The blue rectangle, with the red circle hidden where they overlap",
                        why="A shape drawn later covers an earlier shape in the same place.",
                        wrong=[("The red circle, because it was first", "The first shape drawn is underneath. The later shape covers it."),
                               ("Purple, because the colours mix", "A shape covers what is under it. The colours do not mix.")]),
               ]),
    chunks=[P2C1, P2C2, P2C3], hinge=P2_HINGE, build=P2_BUILD,
    exits=dict(
        floor="Your file runs with no error and 150 stars twinkle.",
        middle="Change <code>STAR_COUNT</code>, <code>FADE</code>, <code>DIMMEST</code> and <code>BRIGHTEST</code>, one "
               "at a time, and run after each change. Say what each one did.",
        stretch="Make the sky yours. Give the stars a colour other than grey by using a fixed number for one of the "
                "three numbers of <code>color</code>. Or bring the two hills from your night scene into the draw part, after the loop that draws the stars."),
    ideas=[("Update, then draw",
            "Every frame changes the numbers and then draws them. The frame loop does this 60 times a second. "
            "Small changes that fast look like smooth movement."),
           ("A number that goes back and forth between two limits",
            "The glow goes up until it passes one limit and down until it passes the other. Two gates set the direction.")],
    teacher=dict(
        timing=[("Quick check", 3), ("Chunk 1, greys", 5), ("Chunk 2, update then draw", 6),
                ("Chunk 3, two limits", 7), ("Hinge question", 2), ("Build", 17)],
        pacing="The build is %d lines. A student who types slowly can stop once the stars show and twinkle." % len(STARS_FINAL.rstrip("\n").split("\n")),
        see=[("<code>ValueError: invalid color argument</code>",
              "A glow has gone past 255 or below 0. Check the two gates and that the first sets <code>-FADE</code> and the second <code>FADE</code>."),
             ("The stars show but do not twinkle.",
              "The glow line is not inside the <code>for</code> loop of the update part, or the update part is missing."),
             ("<code>IndexError: list index out of range</code>",
              "A star was appended with fewer than five numbers. Compare the <code>append</code> line with the five position names."),
             ("All the stars get dim together.",
              "<code>glow</code> or <code>change</code> was set above the loop, so every star got the same value. Both lines belong inside the loop.")],
        short="Skip chunk 1 and say in one sentence that three equal numbers make a grey. Keep chunks 2 and 3: part 4 depends on them.",
        files='Finished program: <a href="pygame_starry_night.py">pygame_starry_night.py</a>. The error in chunk 2 is real: the chunk 2 program was left to run for 200 frames.',
    ),
)

# ------------------------------------------------------------------------------ the course
FILES = [
    ("pygame_night_scene.py", NIGHT_FINAL, None),
    ("pygame_starry_night.py", STARS_FINAL, None),
    ("pygame_snowfall.py", stage(G.SNOW, 3), None),
    ("pygame_pinball_starter.py", stage(G.PINBALL, 2), None),
    ("pygame_pinball_bumpers.py", stage(G.PINBALL, 3), None),
    ("pygame_pinball_flippers.py", stage(G.PINBALL, 4), None),
    ("pygame_pinball.py", stage(G.PINBALL, 5), None),
]

COURSE = dict(
    lib="pygame", name="Python pygame", version_line="pygame 2.6.1", tick="frame",
    hub="pygame_course_hub", ideas="pygame_big_ideas", own="pygame_your_own_idea", break_after=2,
    hub_title="Make things move with pygame",
    hub_sub="Three hours, four programs: a night scene, a starry night, snowfall, and a pinball table.",
    hub_intro=[
        "<b>pygame</b> is a Python library for drawing shapes in a window and making them move. In three hours "
        "you will write four programs with it. The first draws a still picture. In the second, stars twinkle. "
        "In the third, snow falls and the arrow keys blow it sideways. The fourth is a pinball table with "
        "bumpers, two flippers and a score.",
        "Each program uses the ideas of the one before it and adds a few new ones.",
    ],
    how=[
        "A part has short <b>chunks</b>. Each chunk teaches one idea and shows a program. Before anyone runs the "
        "program, you answer a question about what it will do. Then we run it and compare.",
        "After the chunks you <b>build</b>: you type a whole program, from its top line to its last line, into "
        "your own file. Some lines are shown for you to type. Other lines are questions, where you pick what "
        "goes in a blank before you type the line.",
        "Each part ends with three places to stop, called the floor, the middle and the stretch. All three are real places to stop.",
    ],
    prereq=[
        "You can already use variables, <code>if</code>, loops, lists, and functions made with <code>def</code>. "
        "Everything else is taught on these pages when it is first needed.",
    ],
    other=('<section><h2>The arcade version</h2><p>The same four programs are also written with the arcade '
           'library, with the same parts and the same timing. These pygame pages are for a room where arcade will not install.</p>'
           '<p><a class="btn quiet" href="' + link("arcade_course_hub") + '">The arcade version of this course</a></p></section>'),
    ideas_intro=IDEAS_INTRO, ideas_plan=IDEAS_PLAN,
    parts=[PART1, PART2, PART3, PART4],
    files=FILES,
)
