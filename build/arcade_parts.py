"""The arcade course: the hub text and the four parts. Edit here, then run render.py."""
from stages import stage
from style import link
import arcade_programs as A
import figures
from arcade_parts_b import PART3, PART4
from arcade_ideas import IDEAS, IDEAS_INTRO, IDEAS_PLAN

N = "Jonathan"

# ------------------------------------------------------------------------------ part 1
SETUP = (
    '<section class="opener"><p class="chunk-no">Setup check &middot; 8 minutes</p>'
    '<h2>Check that arcade is installed</h2>'
    '<p><b>arcade</b> is a Python library for drawing shapes in a window and making them move. '
    'A library is code that someone else wrote and that your program can use after an '
    '<code>import</code> line. arcade does not come with Python, so it has to be installed once on each computer.</p>'
    '<p>In VS Code, open the terminal (the Terminal menu, then New Terminal) and type this line:</p>'
    '<pre class="out">python3 -m pip install arcade</pre>'
    '<p>Then type the program in chunk 1 and run it. If a dark blue window opens, arcade works on your computer.</p>'
    '<table><tr><th>What you see</th><th>What to do</th></tr>'
    '<tr><td><code>ModuleNotFoundError: No module named \'arcade\'</code></td>'
    '<td>arcade is not installed for the Python that VS Code is using. Run the install line again in the VS Code terminal.</td></tr>'
    '<tr><td><code>AttributeError: module \'arcade\' has no attribute \'open_window\'</code></td>'
    '<td>Your own file is named <code>arcade.py</code>, so Python imported your file in place of the library. '
    'Rename your file to <code>' + N + '_night.py</code>.</td></tr>'
    '<tr><td>The install line says arcade needs a newer Python</td>'
    '<td>arcade 3.3.3 needs Python 3.10 or newer. Type <code>python3 --version</code> to see which Python you have, and tell your teacher.</td></tr>'
    '<tr><td>The program runs with no error but you see no window</td>'
    '<td>The window may be behind VS Code. Look for a new Python icon in the Dock and click it.</td></tr>'
    '</table></section>'
)

P1C1 = dict(
    named=[('Callback', 'A function you hand to a library for the library to call later, like <code>on_draw</code>, is called a callback.'), ('Named constant', 'Writing <code>WIDTH</code> in place of a bare 800 is called using a named constant; a bare number with no name is called a magic number, and programmers try to avoid them.')],
    title="Open a window",
    teach=[
        "This program opens an empty window. Read it from the bottom up, because the last three lines do the work.",
        "<code>arcade.open_window(WIDTH, HEIGHT, \"Night scene\")</code> makes a window that is <code>WIDTH</code> "
        "wide and <code>HEIGHT</code> tall, with a title. The window is saved in the variable <code>window</code>.",
        "<code>on_draw</code> is a function that we write. It holds every line that draws. Its first line, "
        "<code>window.clear(arcade.color.MIDNIGHT_BLUE)</code>, fills the whole window with one colour.",
        "<code>window.on_draw = on_draw</code> tells arcade which function draws the window. arcade calls that "
        "function every time it draws the window, about 60 times a second.",
        "<code>arcade.run()</code> keeps the window open until you close it. It is always the last line of the file. "
        "There is no <code>while</code> loop in this file: the loop that calls <code>on_draw</code> again and again "
        "is inside <code>arcade.run()</code>. Part 2 shows how it works.",
    ],
    code=stage(A.NIGHT, 1),
    run=dict(frames=30, shots=[30], caption="What the window shows"),
    predict=dict(
        q="<code>WIDTH</code> is 800 and <code>HEIGHT</code> is 600. What shape will the window be?",
        right="Wider than it is tall",
        why="The window is 800 wide and 600 tall, so it is wider than it is tall. Nothing is drawn on the dark "
            "blue background yet, because <code>on_draw</code> has only the <code>clear</code> line.",
        wrong=[("Taller than it is wide", "WIDTH is the first value given to open_window and it is the bigger number, so the window is wider."),
               ("A square", "A square window would need WIDTH and HEIGHT to be the same number.")],
    ),
)

P1C2 = dict(
    title="Where a shape goes: x and y",
    teach=[
        "Every point in the window has two numbers. <b>x</b> is how far the point is from the left edge. "
        "<b>y</b> is how far the point is from the bottom edge. The point (0, 0) is the bottom left corner.",
        "<code>arcade.draw_circle_filled(650, 480, 50, arcade.color.LIGHT_YELLOW)</code> draws a filled circle. "
        "The four values are the x of the centre, the y of the centre, the radius, and the colour.",
    ],
    figure=figures.coords(True),
    code=stage(A.NIGHT, 2),
    run=dict(frames=30, shots=[30], caption="What the window shows"),
    predict=dict(
        q="The window is 800 wide and 600 tall. The circle's centre is at x = 650 and y = 480. "
          "In which corner of the window will the circle be?",
        right="Near the top right corner",
        why="650 is most of the way across from the left edge, so the circle is on the right. 480 is most of "
            "the way up from the bottom edge, so the circle is near the top.",
        wrong=[("Near the bottom right corner", "y is counted from the bottom edge, and 480 out of 600 is high up, not low down."),
               ("Near the top left corner", "x is counted from the left edge, and 650 out of 800 is far from the left edge.")],
    ),
)

P1C3 = dict(
    title="Two hills: what is drawn last is on top",
    teach=[
        "A hill can be the top of a very big circle. <code>arcade.draw_circle_filled(0, -400, 640, arcade.color.FOREST_GREEN)</code> "
        "has its centre at y = -400. The bottom edge of the window is at y = 0, so the centre is below the window. "
        "The radius is 640, so the top of the circle is at -400 + 640 = 240. You see only that top part, and it "
        "looks like the side of a hill.",
        "The second circle is even bigger, and its colour is a darker green. The top of it is at -700 + 830 = 130.",
        "arcade draws the shapes in the order of the lines in <code>on_draw</code>. A shape drawn later "
        "covers any part of an earlier shape that is in the same place.",
    ],
    code=stage(A.NIGHT, 3),
    run=dict(frames=30, shots=[30], caption="What the window shows"),
    predict=dict(
        q="The dark hill's line comes after the first hill's line. In the place where the two hills overlap, which hill will you see?",
        right="The dark hill",
        why="The dark hill is drawn after the first hill, so it covers a part of the first hill. That makes the "
            "dark hill look closer to you.",
        wrong=[("The first hill", "The first hill is drawn first, and then the dark hill is drawn over a part of it."),
               ("A mix of the two greens", "arcade does not mix the two colours. The shape drawn later covers the shape under it.")],
    ),
)

P1C4 = dict(
    named=[('List of records', 'One small list for each thing, all in one big list, is called a list of records. Each small list is one record.'), ('Counted loop', '<code>for i in range(STAR_COUNT):</code> runs its lines a set number of times, so it is called a counted loop.'), ('For-each loop', '<code>for star in stars:</code> visits every item of a list in turn, so it is called a for-each loop.')],
    named_after=[('Building a list', 'Starting with an empty list and adding one item each time round a loop with <code>append</code> is called building a list.'), ('Indexing', 'Getting one number out of a list by its position, as <code>star[X]</code> does, is called indexing. A name like <code>X</code> for a position makes it easy to read.')],
    title="A hundred stars: a list of small lists",
    teach=[
        "One star needs two numbers, its x and its y. We keep them together in a small list, such as "
        "<code>[312, 540]</code>. All the stars go in one big list called <code>stars</code>. So <code>stars</code> "
        "is a <b>list of lists</b>: each item in it is one star.",
        "In a star, the x is at position 0 and the y is at position 1. The lines <code>X = 0</code> and "
        "<code>Y = 1</code> give those positions names, so we can write <code>star[X]</code> and <code>star[Y]</code>.",
        "The loop near the bottom of the file makes the stars. It runs one time, before the window opens. "
        "<code>random.randint(0, WIDTH)</code> picks a whole number from 0 to <code>WIDTH</code>.",
        "The loop inside <code>on_draw</code> draws every star in the list. It runs each time arcade draws the window.",
    ],
    code=stage(A.NIGHT, 4),
    run=dict(frames=30, shots=[30], random=True, caption="What the window shows"),
    predict=dict(
        q="arcade calls <code>on_draw</code> about 60 times a second. Will the stars move while the program runs?",
        right="No. The stars stay where they are.",
        why="The list <code>stars</code> is made one time, by the loop near the bottom of the file. "
            "<code>on_draw</code> only reads the list, so it draws the same stars in the same places every time. "
            "Run the program again and the stars are in new places, because the list is made again.",
        wrong=[("Yes. Each star jumps to a new random place 60 times a second.",
                "The lines that call random.randint are not inside on_draw, so they do not run again while the window is open."),
               ("The stars appear one at a time.", "The loop in on_draw draws all 100 stars every time on_draw is called.")],
    ),
    after=["Your stars will be in different places, because <code>random</code> picks different numbers on each run."],
)

P1_HINGE = dict(
    q="You want a second moon near the bottom left corner of the window. Which line draws it there?",
    right="arcade.draw_circle_filled(100, 80, 30, arcade.color.LIGHT_YELLOW)",
    why="x = 100 is close to the left edge and y = 80 is close to the bottom edge.",
    wrong=[("arcade.draw_circle_filled(100, 520, 30, arcade.color.LIGHT_YELLOW)",
            "y is counted from the bottom edge, so y = 520 is near the top. This circle is near the top left corner."),
           ("arcade.draw_circle_filled(700, 80, 30, arcade.color.LIGHT_YELLOW)",
            "x is counted from the left edge, so x = 700 is near the right edge. This circle is near the bottom right corner.")],
)

NIGHT_FINAL = stage(A.NIGHT, 5)

P1_BUILD = dict(
    minutes=15, title="Your night scene",
    intro=[
        "You are drawing what you would see from a window at night: a dark sky, stars, a moon, two hills, "
        "and a small house with one lit window.",
        "The house is new. Its wall is a rectangle. "
        "<code>arcade.draw_lrbt_rectangle_filled(480, 600, 120, 200, arcade.color.BROWN)</code> draws it. The letters "
        "<code>lrbt</code> give the order of the first four values: left, right, bottom, top.",
        "The roof is a triangle, drawn with "
        "<code>arcade.draw_triangle_filled</code>, which takes the x and y of three corners and then a colour. "
        "The lit window is a small yellow rectangle drawn after the wall, so it is on top of the wall.",
    ],
    passes=[dict(program=NIGHT_FINAL, steps=[
        dict(line="    window.clear(arcade.color.MIDNIGHT_BLUE)",
             q="The first line of <code>on_draw</code> fills the whole window with the sky colour.",
             blank="    window.____(arcade.color.MIDNIGHT_BLUE)", right="clear",
             why="<code>window.clear</code> fills the whole window with one colour. It goes first, so every shape is drawn on top of the sky.",
             wrong=[("paint", "A window has no function called paint. The function that fills the window with one colour is clear."),
                    ("fill", "A window has no function called fill. The function that fills the window with one colour is clear.")]),
        dict(line="        arcade.draw_circle_filled(star[X], star[Y], 2, arcade.color.WHITE)",
             q="This line draws one star. The first two values are the x and the y of the circle's centre.",
             blank="        arcade.draw_circle_filled(star[____], star[____], 2, arcade.color.WHITE)", right=("X", "Y"),
             why="<code>draw_circle_filled</code> takes the x first and the y second. <code>star[X]</code> is this star's x and <code>star[Y]</code> is its y.",
             wrong=[(("Y", "X"), "This gives the star's y where the x belongs and its x where the y belongs, so every star is drawn in the wrong place."),
                    (("X", "X"), "This uses the star's x for both values, so every star is drawn on one slanted line.")]),
        dict(line="    arcade.draw_lrbt_rectangle_filled(480, 600, 120, 200, arcade.color.BROWN)",
             q="The left side of the wall is at x = 480, and the wall is 120 wide. The second value is its right side.",
             blank="    arcade.draw_lrbt_rectangle_filled(480, ____, 120, 200, arcade.color.BROWN)", right="600",
             why="The values go left, right, bottom, top. The left side is at 480 and the wall is 120 wide, so its right side is at 480 + 120 = 600.",
             wrong=[("120", "120 is how wide the wall is. The right side has to be a bigger number than the left side, which is 480."),
                    ("WIDTH", "WIDTH is 800, so the wall would go all the way to the right edge of the window.")]),
        dict(line="    arcade.draw_triangle_filled(460, 200, 620, 200, 540, 270, arcade.color.DARK_BROWN)",
             q="The roof is a triangle. Its first two corners are at (460, 200) and (620, 200), along the top of the wall. The third corner is the point of the roof.",
             blank="    arcade.draw_triangle_filled(460, 200, 620, 200, 540, ____, arcade.color.DARK_BROWN)", right="270",
             why="The point of the roof is above the top of the wall, so its y is bigger than 200.",
             wrong=[("200", "All three corners would have y = 200, so they would be on one flat line and there would be no triangle to see."),
                    ("120", "y = 120 is the bottom of the wall, so the triangle would point down over the wall.")]),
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
        dict(line="window.on_draw = on_draw",
             q="This line tells arcade which function draws the window.",
             blank="window.on_draw = ____", right="on_draw",
             why="The name with no brackets is the function itself. arcade keeps it and calls it each time it draws the window.",
             wrong=[("on_draw()", "The brackets call the function one time, right now, and save what it returns, which is None. When arcade goes to draw the window, it tries to call None, and the program stops with a TypeError."),
                    ("draw", "There is no function called draw in this file, so Python would stop with a NameError.")]),
    ])],
    run=dict(frames=30, shots=[30], random=True, captions=["The finished window, on one run"]),
    sheet=[("The moon", "Near the top right corner"),
           ("The hills", "A dark green hill in front of a lighter one"),
           ("The stars", "Small white dots all over the sky. The hills cover a few of them"),
           ("The house", "A wall, a roof with its point at the top, one yellow window")],
)

PART1 = dict(
    num=1, slug="arcade_part1_window_and_shapes", title="The arcade window", minutes=45,
    subtitle="Open a window, place shapes with x and y, and draw a night scene.",
    file=N + "_night.py",
    new=["the arcade library", "<code>arcade.open_window</code>", "<code>on_draw</code> and <code>window.clear</code>",
         "x and y", "<code>draw_circle_filled</code>", "<code>draw_lrbt_rectangle_filled</code>",
         "<code>draw_triangle_filled</code>", "a list of lists"],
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
            "The lines near the bottom of the file run one time. <code>on_draw</code> runs about 60 times a second.")],
    teacher=dict(
        timing=[("Setup check and the first window (chunk 1)", 12), ("Chunk 2, x and y", 5),
                ("Chunk 3, drawing order", 5), ("Chunk 4, the list of stars", 6),
                ("Hinge question", 2), ("Build", 15)],
        pacing="Most of this part is the setup check. If arcade is not working on a machine after five minutes, "
               "pair that student with a neighbour and fix the machine during the build.",
        see=[("A circle appears lower or higher than the student meant.",
              "Ask where y is counted from. In arcade it is the bottom edge. Point at the figure in chunk 2."),
             ("<code>NameError: name 'window' is not defined</code>",
              "The line <code>window = arcade.open_window(...)</code> is missing or is below <code>arcade.run()</code>. "
              "<code>arcade.run()</code> is the last line."),
             ("The window opens and closes at once, or nothing is drawn in it.",
              "Check for <code>window.on_draw = on_draw</code> with no brackets, and that <code>arcade.run()</code> is there."),
             ("The house hides the stars near it, or a shape is missing.",
              "Ask which line is drawn later. The later shape is on top.")],
        short="Stop the build at the floor exit. The house is not used again today.",
        files='Finished program: <a href="arcade_night_scene.py">arcade_night_scene.py</a>. The error messages in the '
              'setup table were captured from real runs: Python with no arcade installed, and the chunk 1 program saved as <code>arcade.py</code>.',
    ),
)

# ------------------------------------------------------------------------------ part 2
P2C1 = dict(
    title="A colour is four numbers",
    teach=[
        "A colour can be written as numbers in round brackets. The first three numbers are how much red, green "
        "and blue light the colour has, each from 0 to 255. <code>(255, 255, 255)</code> is white.",
        "A fourth number says how solid the colour is, also from 0 to 255. At 255 the shape is solid. At a small "
        "number the shape is nearly see-through, so the dark sky shows through it and the shape looks dim. At 0 you cannot see the shape.",
    ],
    code=stage(A.SOLID, 1),
    run=dict(frames=10, shots=[10], caption="What the window shows"),
    predict=dict(
        q="The three circles are the same white. Their fourth numbers are 255, 120 and 40, from left to right. "
          "Which circle will be the hardest to see?",
        right="The right circle, with 40",
        why="40 is the smallest fourth number, so the right circle is the most see-through. The dark sky shows "
            "through it and it looks dim.",
        wrong=[("The left circle, with 255", "255 is the largest value the fourth number can have, so the left circle is solid white."),
               ("They will look the same", "The first three numbers are the same, but the fourth number is different for each circle.")],
    ),
)

P2C2 = dict(
    named=[('Game loop', 'The loop that updates and draws again and again until the window closes is called the game loop. Almost every game ever written has one.'), ('State', "The numbers a program keeps from one update to the next, like the star's glow, are called its state."), ('Updating a variable', 'A line that sets a variable to a new value worked out from its old value, like <code>star[GLOW] = star[GLOW] - 2</code>, is called updating a variable; repeated in a loop, it is how state changes a step at a time.'), ('Update, then draw', 'Changing every number first and drawing the picture after, once per update, is called update-then-draw.')],
    title="on_update changes a number, on_draw shows it",
    teach=[
        "This program has one big star, kept in a list: <code>[400, 300, 60, 250]</code>. Those are its x, its y, "
        "its size and its glow. The <b>glow</b> is the fourth number of its colour. The names <code>X</code>, "
        "<code>Y</code>, <code>SIZE</code> and <code>GLOW</code> are the four positions in the list.",
        "<code>on_update</code> is a second function that arcade calls about 60 times a second. arcade calls "
        "<code>on_update</code> first and <code>on_draw</code> after it, over and over. The numbers are changed in "
        "<code>on_update</code>, and <code>on_draw</code> draws whatever the numbers are now.",
        "arcade gives <code>on_update</code> one value, the time since the last call. This program does not use "
        "it, but the function still has to accept it, so it has one parameter, <code>delta_time</code>.",
    ],
    code=stage(A.ONE_STAR, 1),
    run=dict(frames=60, shots=[60], probe="star[GLOW]", probe_at=[60], expect=["frame 60 130"],
             probe_label="star[GLOW] after 60 updates",
             caption="The window after 60 updates"),
    extra=[dict(run=dict(frames=200, error="ByteRangeError"),
                says="Leave the program running and it stops with an error. After 125 updates the glow is 0. "
                     "The next update makes it -2, and a colour number cannot be less than 0. In the error, "
                     "<code>a</code> is arcade's name for the fourth number of a colour.")],
    predict=dict(
        q="<code>star[GLOW]</code> starts at 250. Each call of <code>on_update</code> subtracts 2 from it. "
          "What is <code>star[GLOW]</code> after 60 calls?",
        right="130",
        why="60 calls subtract 2 each, which is 120 in all, and 250 - 120 = 130. The star gets dimmer for as long as the program runs.",
        wrong=[("248", "That is the glow after one call. on_update is called again and again, about 60 times a second."),
               ("190", "That would be right if each call subtracted 1. Each call subtracts 2.")],
    ),
    loop=dict(
        teach=[
            "You may know <code>while</code> loops: a loop is how a program does something again and again. "
            "So where is the loop here? <code>on_update</code> runs about 60 times a second, but no line in this "
            "file says <code>while</code>.",
            "The loop is inside <code>arcade.run()</code>. arcade wrote it for you. It works roughly like the lines "
            "below. You never type these; they are only here to show what <code>arcade.run()</code> does.",
        ],
        code="while the_window_is_open:\n    on_update(1 / 60)\n    on_draw()\n    wait_until_a_60th_of_a_second_has_passed()",
        teach2=[
            "That is why the last lines of the file hand arcade your two functions: "
            "<code>window.on_update = on_update</code> and <code>window.on_draw = on_draw</code>. arcade's loop "
            "calls them on every trip round. One trip round is one <b>update</b>.",
            "The pygame version of this course has no hidden loop. Its file has the loop in it, "
            "<code>while running:</code>, with an update part and a draw part, which is the same idea written out.",
        ],
        questions=[
            dict(q="The star keeps getting dimmer, but there is no <code>while</code> loop around <code>on_update</code>. What makes it run again and again?",
                 right="The loop inside arcade.run()",
                 why="<code>arcade.run()</code> has a loop that calls <code>on_update</code> and then <code>on_draw</code> about 60 times a second, until you close the window.",
                 wrong=[("Python runs every function again and again on its own", "A function runs only when something calls it. Here the caller is arcade's loop."),
                        ("The line window.on_update = on_update", "That line runs once. It tells arcade which function to call; it does not call it.")]),
            dict(q="You delete the line <code>window.on_update = on_update</code> and run the program. What happens?",
                 right="The star is drawn but never changes",
                 why="arcade's loop still calls <code>on_draw</code>, so the star shows. It no longer knows about your <code>on_update</code>, so nothing changes the glow.",
                 wrong=[("The program stops with an error", "Nothing goes wrong: arcade simply has no update function to call."),
                        ("The star changes once and then stops", "Without that line, arcade never calls on_update at all, not even once.")]),
        ],
    ),
)

P2C3 = dict(
    title="Dimmer, then brighter, then dimmer again",
    teach=[
        "The star now has a fifth number, its <b>change</b>: how much its glow changes on each update. "
        "A change of 3 makes the star brighter. A change of -3 makes it dimmer.",
        "Two gates in <code>on_update</code> keep the glow between two limits. When the glow is more than "
        "<code>BRIGHTEST</code>, the change is set to <code>-FADE</code>, so the star starts to get dimmer. When "
        "the glow is less than <code>DIMMEST</code>, the change is set to <code>FADE</code>, so the star starts to get brighter.",
        "The star twinkles for ever because arcade's loop calls <code>on_update</code> 60 times a second. Each "
        "call moves the glow one step, and the gates turn it round at the limits.",
    ],
    code=stage(A.ONE_STAR, 2),
    run=dict(frames=60, shots=[60], probe="star[GLOW], star[CHANGE]", probe_at=[1, 2, 3, 4, 5, 6, 7],
             expect=["frame 3 (253, -3)"],
             probe_label="star[GLOW] and star[CHANGE] after each of the first 7 updates",
             caption="The window after 60 updates"),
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
    why="<code>FADE</code> is how much the glow changes on each update. With 1, a star takes three times as "
        "many updates to go from dim to bright.",
    wrong=[("Change STAR_COUNT from 150 to 50", "That makes fewer stars. Each star still changes by 3 on every update."),
           ("Change BRIGHTEST from 250 to 100", "The stars would be dimmer, and each one would reach its limit sooner, so they would twinkle faster.")],
)

STARS_FINAL = stage(A.STARS, 1)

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
        dict(line="        star[GLOW] = star[GLOW] + star[CHANGE]",
             q="On every update, the star's glow changes by the star's own change.",
             blank="        star[GLOW] = star[GLOW] + star[____]", right="CHANGE",
             why="<code>star[CHANGE]</code> is 3 or -3, so this line makes the star a little brighter or a little dimmer.",
             wrong=[("SIZE", "That adds the star's size on every update, so the star could only get brighter."),
                    ("GLOW", "That adds the glow to itself, which doubles it. It would pass 255 within three updates and arcade would stop with an error.")]),
        dict(line="        if star[GLOW] > BRIGHTEST:",
             q="This gate is True when the star has become too bright.",
             blank="        if star[GLOW] ____ BRIGHTEST:", right=">",
             why="When the glow is more than <code>BRIGHTEST</code>, the star has to start getting dimmer.",
             wrong=[("<", "That is True for nearly every star all the time, so nearly every star would be told to get dimmer on every update."),
                    ("==", "The glow changes 3 at a time, so it can go from 248 to 251 and never be equal to 250.")]),
        dict(line="            star[CHANGE] = -FADE",
             q="The star is too bright. Set its change so that it starts to get dimmer.",
             blank="            star[CHANGE] = ____", right="-FADE",
             why="<code>FADE</code> is 3, so <code>-FADE</code> is -3. From the next update the glow goes down by 3 each time.",
             wrong=[("FADE", "That keeps the change at 3, so the glow keeps going up, passes 255, and arcade stops with an error."),
                    ("0", "With a change of 0 the star would stay at the same glow and stop twinkling.")]),
        dict(line="        color = (255, 255, 255, star[GLOW])",
             q="The star's colour is white, and its fourth number is this star's glow.",
             blank="        color = (255, 255, 255, ____)", right="star[GLOW]",
             why="<code>star[GLOW]</code> is the glow of the star the loop is on now, so each star is drawn with its own glow.",
             wrong=[("GLOW", "GLOW is the number 3, a position in the list. Every star would be drawn with a fourth number of 3, which is too dim to see."),
                    ("stars[GLOW]", "stars is the whole list of stars, so stars[GLOW] is one whole star, a list, and not a number.")]),
        dict(line="    glow = random.randint(DIMMEST, BRIGHTEST)",
             q="Each star starts with a random glow between the two limits.",
             blank="    glow = random.randint(____, ____)", right=("DIMMEST", "BRIGHTEST"),
             why="<code>random.randint</code> takes the smallest value first and the largest second.",
             wrong=[(("BRIGHTEST", "DIMMEST"), "random.randint needs the smaller number first. With 250 and then 60, Python stops with an error."),
                    (("0", "255"), "A star could start at 254 with a change of 3. Its glow would be 257 on the first update, and arcade would stop with an error.")]),
        dict(line="    stars.append([x, y, size, glow, change])",
             q="The five numbers go into the star in the order of their positions: <code>X</code>, <code>Y</code>, <code>SIZE</code>, <code>GLOW</code>, <code>CHANGE</code>.",
             blank="    stars.append([x, y, ____, ____, change])", right=("size", "glow"),
             why="<code>SIZE</code> is position 2 and <code>GLOW</code> is position 3, so <code>size</code> comes before <code>glow</code>.",
             wrong=[(("glow", "size"), "The glow, a number from 60 to 250, would be used as the radius, so the window would fill with huge circles."),
                    (("SIZE", "GLOW"), "Those are the position numbers 2 and 3, not this star's own values. Every star would have size 2 and glow 3.")]),
        dict(line="window.on_update = on_update",
             q="This line tells arcade which function changes the numbers.",
             blank="window.on_update = ____", right="on_update",
             why="The name with no brackets is the function itself. arcade calls it about 60 times a second.",
             wrong=[("on_update()", "The brackets call the function at once, with no value for delta_time, so Python stops with an error."),
                    ("on_draw", "Then arcade would call on_draw as the update and give it a value it does not accept, and Python would stop with an error.")]),
    ])],
    run=dict(frames=60, shots=[30, 60], random=True,
             captions=["After 30 updates, on one run", "After 60 updates, on the same run"]),
    sheet=[("How many stars", "150"),
           ("What each star does", "Gets dimmer and brighter, again and again"),
           ("Do all the stars change together?", "No. Each star has its own glow and its own change"),
           ("Errors", "None, however long it runs")],
)

PART2 = dict(
    num=2, slug="arcade_part2_starry_night", title="Starry night", minutes=40,
    subtitle="Make 150 stars twinkle by changing a number a little, 60 times a second.",
    file=N + "_stars.py",
    new=["a colour as four numbers", "<code>on_update</code>", "a number that goes up and down between two limits",
         "<code>random.choice</code>"],
    reuse="a list of lists, <code>on_draw</code>, <code>draw_circle_filled</code>, <code>random.randint</code>",
    check=dict(minutes=3, title="Two questions about part 1", body="Answer with a neighbour before you pick.",
               questions=[
                   dict(q="In an arcade window, where is the point (0, 0)?",
                        right="The bottom left corner",
                        why="x is counted from the left edge and y is counted from the bottom edge.",
                        wrong=[("The top left corner", "y is counted from the bottom edge, so y = 0 is at the bottom."),
                               ("The centre of the window", "The centre of an 800 by 600 window is (400, 300).")]),
                   dict(q="<code>on_draw</code> draws a red circle and then a blue rectangle in the same place. What do you see there?",
                        right="The blue rectangle, with the red circle hidden where they overlap",
                        why="A shape drawn later covers an earlier shape in the same place.",
                        wrong=[("The red circle, because it was first", "The first shape drawn is underneath. The later shape covers it."),
                               ("Purple, because the colours mix", "A solid shape covers what is under it. The colours do not mix.")]),
               ]),
    chunks=[P2C1, P2C2, P2C3], hinge=P2_HINGE, build=P2_BUILD,
    exits=dict(
        floor="Your file runs with no error and 150 stars twinkle.",
        middle="Change <code>STAR_COUNT</code>, <code>FADE</code>, <code>DIMMEST</code> and <code>BRIGHTEST</code>, one "
               "at a time, and run after each change. Say what each one did.",
        stretch="Make the sky yours. Give the stars a colour other than white by changing the first three numbers "
                "of <code>color</code>. Or bring the two hills from your night scene into <code>on_draw</code>, after the loop that draws the stars."),
    ideas=[("Update, then draw",
            "<code>on_update</code> changes the numbers and <code>on_draw</code> draws them. arcade calls the two, "
            "one after the other, about 60 times a second. Small changes that fast look like smooth movement."),
           ("A number that goes back and forth between two limits",
            "The glow goes up until it passes one limit and down until it passes the other. Two gates set the direction.")],
    teacher=dict(
        timing=[("Quick check", 3), ("Chunk 1, four numbers", 5), ("Chunk 2, on_update", 6),
                ("Chunk 3, two limits", 7), ("Hinge question", 2), ("Build", 17)],
        pacing="The build is %d lines. A student who types slowly can stop once the stars show and twinkle." % len(STARS_FINAL.rstrip("\n").split("\n")),
        see=[("<code>ByteRangeError: a must be between 0 and 255</code>",
              "A glow has gone past a limit. Check the two gates and that the first sets <code>-FADE</code> and the second <code>FADE</code>."),
             ("The stars show but do not twinkle.",
              "<code>window.on_update = on_update</code> is missing, or the glow line is not inside the <code>for</code> loop."),
             ("<code>IndexError: list index out of range</code>",
              "A star was appended with fewer than five numbers. Compare the <code>append</code> line with the five position names."),
             ("All the stars get dim together.",
              "<code>glow</code> or <code>change</code> was set above the loop, so every star got the same value. Both lines belong inside the loop.")],
        short="Skip chunk 1 and say in one sentence that the fourth number is how solid the colour is. Keep chunks 2 and 3: part 4 depends on them.",
        files='Finished program: <a href="arcade_starry_night.py">arcade_starry_night.py</a>. The error in chunk 2 is real: the chunk 2 program was left to run for 200 updates.',
    ),
)

# ------------------------------------------------------------------------------ the course
FILES = [
    ("arcade_night_scene.py", NIGHT_FINAL, None),
    ("arcade_starry_night.py", STARS_FINAL, None),
    ("arcade_snowfall.py", stage(A.SNOW, 3), None),
    ("arcade_pinball_starter.py", stage(A.PINBALL, 2), None),
    ("arcade_pinball_bumpers.py", stage(A.PINBALL, 3), None),
    ("arcade_pinball_flippers.py", stage(A.PINBALL, 4), None),
    ("arcade_pinball.py", stage(A.PINBALL, 5), None),
]

COURSE = dict(
    lib="arcade", name="Python arcade", version_line="arcade 3.3.3", tick="update",
    hub="arcade_course_hub", ideas="arcade_big_ideas", own="arcade_your_own_idea", break_after=2,
    hub_title="Make things move with arcade",
    hub_sub="Three hours, four programs: a night scene, a starry night, snowfall, and a pinball table.",
    hub_intro=[
        "<b>arcade</b> is a Python library for drawing shapes in a window and making them move. In three hours "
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
    other=('<section><h2>If arcade will not install</h2><p>The same four programs are also written with the '
           'pygame library, with the same parts and the same timing. Use those pages if arcade does not work on '
           'the computers in the room.</p><p><a class="btn quiet" href="' + link("pygame_course_hub") + '">The pygame version of this course</a></p></section>'),
    ideas_intro=IDEAS_INTRO, ideas_plan=IDEAS_PLAN,
    parts=[PART1, PART2, PART3, PART4],
    files=FILES,
)
