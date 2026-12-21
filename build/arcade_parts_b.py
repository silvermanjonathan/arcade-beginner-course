"""The arcade course, parts 3 and 4: snowfall and pinball."""
from stages import stage
import arcade_programs as A
import figures

N = "Jonathan"

# ------------------------------------------------------------------------------ part 3
P3C1 = dict(
    title="Moving is changing y a little on every update",
    teach=[
        "A snowflake is a list of three numbers: its x, its y and its size. To make a flake fall, "
        "<code>on_update</code> subtracts from its y. y is counted from the bottom edge, so a smaller y is lower in the window.",
        "The amount subtracted is the flake's own size, <code>flake[SIZE]</code>. A flake of size 4 moves down "
        "4 on every update and a flake of size 1 moves down 1, so the big flakes fall faster than the small ones.",
        "Each call of <code>on_draw</code> draws a whole new picture, from the background up. That is why its first "
        "line is <code>window.clear(...)</code>: it paints over the last picture. Without it, the old snowflakes "
        "would not be wiped away before the new ones are drawn.",
    ],
    code=stage(A.SNOW, 1),
    run=dict(frames=700, shots=[60, 700], random=True),
    predict=dict(
        q="Every flake moves down on every update, and nothing in the program moves a flake back up. "
          "What will the window show after 700 updates, which is about 12 seconds?",
        right="An empty dark blue sky",
        why="The window is 600 tall and even the slowest flake moves down 1 on every update, so after 700 updates "
            "every flake has a y below 0. The flakes are still in the list, but they are below the bottom edge where you cannot see them.",
        wrong=[("Snow piled up along the bottom edge", "Nothing in the program stops a flake at y = 0. Its y keeps getting smaller and it leaves the window."),
               ("Snow still falling, the same as at the start", "No line makes new flakes or moves a flake back to the top, so the 200 flakes fall out of the window one by one.")],
    ),
)

P3C2 = dict(
    named=[('Wrap-around', 'Sending a thing that leaves one edge back in at the opposite edge is called wrap-around, the same idea as a clock going from 12 back to 1.')],
    title="Wrap: leave at the bottom, come back at the top",
    teach=[
        "One gate keeps the snow falling for as long as the program runs. When a flake's y is less than 0, the "
        "flake has left through the bottom edge, and the gate sets its y to <code>HEIGHT</code>, the top edge. "
        "The flake then falls through the window again.",
        "Sending something that leaves at one edge back in at the opposite edge is called <b>wrapping</b>.",
    ],
    code=stage(A.SNOW, 2),
    run=dict(frames=700, shots=[700], random=True,
             probe="min(f[Y] for f in flakes), max(f[Y] for f in flakes)", probe_at=[700],
             probe_label="The smallest and the largest flake y after 700 updates"),
    predict=dict(
        q="A flake has y = 2 and size 4. What is its y after the next call of <code>on_update</code>?",
        right="600",
        why="The first line makes y = 2 - 4 = -2. Then the gate <code>if flake[Y] &lt; 0:</code> is True, so y is "
            "set to <code>HEIGHT</code>, which is 600. Both lines run in the same call.",
        wrong=[("-2", "That is the y after the first line. The gate comes next in the same call, and -2 is less than 0."),
               ("0", "The gate sets y to HEIGHT, the top edge, not to 0.")],
    ),
)

P3C3 = dict(
    named=[('Polling', 'Asking "is the key down right now?" on every update is called polling.')],
    title="Arrow keys: is the key down right now?",
    teach=[
        "<code>window.keyboard[arcade.key.LEFT]</code> is True while the left arrow key is held down and False "
        "when it is not. <code>arcade.key.RIGHT</code> is the right arrow key. A gate can use this value like any other True or False.",
        "While an arrow key is down, every flake's x changes by <code>WIND</code> on every update, so the snow "
        "blows sideways. Two more gates wrap the flakes at the left edge and the right edge.",
    ],
    code=stage(A.SNOW, 3),
    run=dict(frames=60, shots=[60], random=True, keys=[["RIGHT", 1, 60]],
             probe="flakes[0][X]", probe_at=[1, 2, 3, 4, 5],
             probe_label="The x of the first flake after each of the first 5 updates, with the right arrow key held",
             caption="The window after 60 updates with the right arrow key held"),
    predict=dict(
        q="You hold the right arrow key down. What do the flakes do?",
        right="They move right as they fall, and a flake that passes the right edge comes back at the left edge",
        why="While the key is down, <code>flake[X] = flake[X] + WIND</code> runs on every update, so x grows by 3 "
            "each time. When x is more than <code>WIDTH</code>, the last gate sets x to 0, the left edge.",
        wrong=[("They move right and pile up at the right edge", "The gate if flake[X] > WIDTH: sends a flake that passes the right edge back to x = 0."),
               ("They move left as they fall", "The gate for arcade.key.RIGHT adds WIND to x, and a bigger x is further right.")],
    ),
)

P3_HINGE = dict(
    q="You want every flake to fall twice as fast. Which one change does that?",
    right="Change the first line of the loop to flake[Y] = flake[Y] - flake[SIZE] * 2",
    why="That line is the one that moves a flake down. Subtracting twice as much on every update makes every flake fall twice as fast.",
    wrong=[("Change FLAKE_COUNT from 200 to 400", "That makes twice as many flakes. Each flake still moves down by its size on every update."),
           ("Change the gate to if flake[Y] < 0: flake[Y] = HEIGHT * 2", "That sends each flake back higher up, above the window. It still falls at the same speed.")],
)

SNOW_FINAL = stage(A.SNOW, 3)

P3_BUILD = dict(
    minutes=12, title="Snowfall",
    intro=[
        "You are making snow that falls past a window for as long as the program runs. The big flakes look "
        "close and fall fast. The small flakes look far away and fall slowly. The left and right arrow keys are the wind.",
        "This file has the same shape as your starry night: names at the top, <code>on_update</code>, "
        "<code>on_draw</code>, a loop that makes a list of small lists, and the last four lines.",
    ],
    passes=[dict(program=SNOW_FINAL, steps=[
        dict(line="        flake[Y] = flake[Y] - flake[SIZE]",
             q="This line moves the flake down by its own size.",
             blank="        flake[Y] = flake[Y] ____ flake[SIZE]", right="-",
             why="y is counted from the bottom edge, so subtracting from y moves the flake down.",
             wrong=[("+", "Adding to y moves the flake up, because y is counted from the bottom edge."),
                    ("*", "A flake of size 1 would never move, and the other flakes would jump off the top of the window.")]),
        dict(line="        if window.keyboard[arcade.key.LEFT]:",
             q="This gate is True while the left arrow key is held down. The line under it moves the flake left.",
             blank="        if window.keyboard[arcade.key.____]:", right="LEFT",
             why="The line under this gate subtracts <code>WIND</code> from x, which moves the flake left, so it belongs to the left arrow key.",
             wrong=[("RIGHT", "The line under this gate moves the flake left, so the right arrow key would blow the snow the wrong way."),
                    ("DOWN", "That is the down arrow key. The wind is on the left and right arrow keys.")]),
        dict(line="        if flake[Y] < 0:",
             q="This gate is True when the flake has left through the bottom edge.",
             blank="        if flake[Y] < ____:", right="0",
             why="The bottom edge is y = 0, so a y below 0 is out of the window.",
             wrong=[("HEIGHT", "Every flake in the window has a y less than HEIGHT, so every flake would be sent to the top on every update and no snow would fall."),
                    ("-600", "The flake would fall a whole window's height out of sight before it came back.")]),
        dict(line="            flake[Y] = HEIGHT",
             q="The flake has left through the bottom edge. Send it back to the top edge.",
             blank="            flake[Y] = ____", right="HEIGHT",
             why="<code>HEIGHT</code> is 600, the y of the top edge.",
             wrong=[("0", "y = 0 is the bottom edge. On the next update the flake would be below 0 again, so it would stay at the bottom."),
                    ("WIDTH", "WIDTH is 800 and the top edge is at 600, so the flake would start 200 above the window.")]),
        dict(line="        if flake[X] > WIDTH:",
             q="This gate is True when the flake has left through the right edge.",
             blank="        if flake[X] ____ WIDTH:", right=">",
             why="The right edge is x = <code>WIDTH</code>, so an x more than <code>WIDTH</code> is out of the window.",
             wrong=[("<", "That is True for every flake in the window, so every flake would be sent to x = 0 on every update."),
                    ("==", "x changes 3 at a time, so it can go from 799 to 802 and never be equal to 800.")]),
        dict(line="    flakes.append([x, y, size])",
             q="This line puts the new flake, a small list of three numbers, at the end of <code>flakes</code>.",
             blank="    flakes.append(____)", right="[x, y, size]",
             why="The square brackets make one small list, and <code>append</code> adds that one item to <code>flakes</code>.",
             wrong=[("x, y, size", "append takes one item. With three values Python stops with an error."),
                    ("(x, y, size)", "Round brackets make a group of values that cannot be changed, so the line flake[Y] = ... would stop with an error.")]),
    ])],
    run=dict(frames=120, shots=[120], random=True, keys=[["LEFT", 60, 120]],
             captions=["After 120 updates, with the left arrow key held for the last 60, on one run"]),
    sheet=[("No keys held", "Snow falls straight down and never runs out"),
           ("Big flakes and small flakes", "The big flakes fall faster"),
           ("Left arrow key held", "The snow moves left as it falls"),
           ("A flake at the left edge", "Comes back at the right edge")],
)

PART3 = dict(
    num=3, slug="arcade_part3_snowfall", title="Snowfall", minutes=30,
    subtitle="Make 200 snowflakes fall, wrap them at the edges, and blow them with the arrow keys.",
    file=N + "_snow.py",
    new=["moving a shape", "wrapping at an edge", "<code>window.keyboard</code> and the arrow keys"],
    reuse="a list of lists, <code>on_update</code> and <code>on_draw</code>, gates",
    check=dict(minutes=3, title="Two questions about part 2", body="Answer with a neighbour before you pick.",
               questions=[
                   dict(q="Which function changes the numbers, and which function draws?",
                        right="on_update changes the numbers and on_draw draws",
                        why="arcade calls <code>on_update</code> and then <code>on_draw</code>, about 60 times a second.",
                        wrong=[("on_draw changes the numbers and on_update draws", "It is the other way round. on_draw is the one that holds the drawing lines."),
                               ("on_draw does both", "The numbers are changed in on_update. on_draw only reads them.")]),
                   dict(q="A circle is drawn with the colour <code>(255, 255, 255, 40)</code>. What does the 40 do?",
                        right="It makes the circle nearly see-through, so it looks dim",
                        why="The fourth number is how solid the colour is, from 0 to 255. 40 is close to 0.",
                        wrong=[("It makes the circle 40 wide", "The size of a circle is its radius, which is a separate value given to draw_circle_filled."),
                               ("It makes the circle bright white", "A solid white circle has 255 as its fourth number.")]),
               ]),
    chunks=[P3C1, P3C2, P3C3], hinge=P3_HINGE, build=P3_BUILD,
    exits=dict(
        floor="Your file runs with no error, and the snow falls and never runs out.",
        middle="The left and right arrow keys blow the snow sideways, and it wraps at both side edges.",
        stretch="Make a flake come back at a new place: in the gate for the bottom edge, also set "
                "<code>flake[X]</code> to <code>random.randint(0, WIDTH)</code>. Then make the up arrow key "
                "slow the snow down, by adding 1 to every flake's y while <code>arcade.key.UP</code> is held."),
    ideas=[("Moving is a small change on every update",
            "A shape moves when <code>on_update</code> adds to or subtracts from its x or its y. The amount is its speed."),
           ("Wrap at an edge",
            "When a thing leaves through one edge, a gate puts it back at the opposite edge."),
           ("Is the key down right now?",
            "<code>window.keyboard[arcade.key.LEFT]</code> is True or False, so a gate can use it.")],
    teacher=dict(
        timing=[("Quick check", 3), ("Chunk 1, falling", 4), ("Chunk 2, wrapping", 4),
                ("Chunk 3, arrow keys", 5), ("Hinge question", 2), ("Build", 12)],
        pacing="This is the shortest part and the one to cut if the block is running late.",
        see=[("The snow falls once and the sky empties.",
              "The gate for the bottom edge is missing, or it is outside the <code>for</code> loop."),
             ("The arrow keys do nothing.",
              "The window has to be the front window. Click on it once, then hold the key."),
             ("All the flakes sit on the left edge.",
              "The last gate has <code>&lt;</code> where it needs <code>&gt;</code>."),
             ("<code>TypeError: 'tuple' object does not support item assignment</code>",
              "The <code>append</code> line has round brackets inside it. A flake is a list, in square brackets.")],
        short="Do chunks 1 and 2 on the projector, skip the build, and move to part 4. Part 4 teaches the arrow keys again when it reaches the flippers.",
        files='Finished program: <a href="arcade_snowfall.py">arcade_snowfall.py</a>.',
    ),
)

# ------------------------------------------------------------------------------ part 4
P4C1 = dict(
    named=[('Physics step', 'Adding gravity to the speed, then the speed to the position, once per update is called a physics step; real game engines do the same thing, many times a second.')],
    title="Speed and gravity",
    teach=[
        "The ball is a list of four numbers: its x, its y, its <b>speed</b> across and its speed up or down. "
        "A speed is how far the ball moves on one update. <code>ball[SPEED_X]</code> is 2, so the ball moves 2 to the right on every update.",
        "<b>Gravity</b> is a change to the speed. On every update, <code>GRAVITY</code> is subtracted from "
        "<code>ball[SPEED_Y]</code>. Then the speed is added to the position. A negative <code>ball[SPEED_Y]</code> "
        "moves the ball down, because y is counted from the bottom edge.",
    ],
    code=stage(A.PINBALL, 1),
    run=dict(frames=60, shots=[20, 60], wide=360,
             probe="round(ball[SPEED_Y], 1), round(ball[Y], 1)", probe_at=[1, 2, 3, 10],
             expect=["frame 10 (-2.0, 639.0)"],
             probe_label="ball[SPEED_Y] and ball[Y] after updates 1, 2, 3 and 10, rounded to one decimal place"),
    predict=dict(
        q="<code>ball[SPEED_Y]</code> starts at 0 and <code>GRAVITY</code> is 0.2. What is <code>ball[SPEED_Y]</code> after 10 updates?",
        right="-2.0",
        why="Each update subtracts 0.2, and 10 times 0.2 is 2. The speed keeps growing, so the ball falls a "
            "little further on each update than on the one before. That is why a falling ball speeds up.",
        wrong=[("-0.2", "That is the speed after one update. GRAVITY is subtracted again on every update."),
               ("2.0", "GRAVITY is subtracted, so the speed goes below 0. A negative speed moves the ball down.")],
    ),
    after=["Nothing stops this ball. It falls out through the bottom edge and does not come back."],
)

P4C2 = dict(
    title="Walls, and a new ball",
    teach=[
        "<code>abs</code> gives a number with any minus sign removed: <code>abs(-3)</code> is 3 and <code>abs(3)</code> is 3.",
        "When the ball reaches the left wall it has to move right, so its speed across is set to "
        "<code>abs(ball[SPEED_X])</code>, which is never negative. At the right wall it has to move left, so the "
        "speed is set to <code>-abs(ball[SPEED_X])</code>. The top wall does the same to <code>ball[SPEED_Y]</code>. "
        "The ball's centre stays one radius, <code>BALL_R</code>, away from each wall.",
        "There is no wall at the bottom. When the ball has fallen out, the function <code>new_ball</code> puts it "
        "back near the top with a random speed across. <code>new_ball</code> changes the numbers inside the list <code>ball</code>.",
    ],
    code=stage(A.PINBALL, 2),
    run=dict(frames=300, shots=[100, 300], wide=360, random=True),
    predict=dict(
        q="The ball is at the right wall and <code>ball[SPEED_X]</code> is 3. The gate runs "
          "<code>ball[SPEED_X] = -abs(ball[SPEED_X])</code>. What is <code>ball[SPEED_X]</code> now?",
        right="-3",
        why="<code>abs(3)</code> is 3, and the minus sign in front makes it -3, so the ball now moves left. If the "
            "gate runs again on the next update, <code>-abs(-3)</code> is still -3. The ball cannot be turned back toward the wall.",
        wrong=[("3", "abs(3) is 3, but the line has a minus sign in front of abs, so the result is -3."),
               ("0", "The speed keeps its size, 3. Only its direction changes.")],
    ),
)

P4C3 = dict(
    named=[('Collision detection', 'Checking whether two things touch is called collision detection, and comparing a distance with two radii is the simplest kind.')],
    title="Bumpers: are two circles touching?",
    teach=[
        "A bumper is a list of three numbers: its x, its y and its radius. All the bumpers are in the list <code>bumpers</code>. "
        "<code>RADIUS = 2</code> names the radius's position in a bumper's list.",
        "<code>SPEED_X</code> is 2 as well, and that is fine. <code>ball[SPEED_X]</code> is position 2 of the list "
        "<code>ball</code>, and <code>bumper[RADIUS]</code> is position 2 of a bumper's list. Two different lists, so "
        "the two names never get mixed up.",
        "The function <code>distance</code> takes two points and returns how far apart they are. Use it as it is. "
        "The loop calls it with the ball's centre and one bumper's centre, and saves the result in <code>gap</code>.",
        "Two circles are touching when the distance between their centres is less than their two radii added together.",
    ],
    figure=figures.touching(),
    teach2=[
        "When the ball touches a bumper, the bumper kicks it away from the bumper's centre. "
        "<code>ball[X] - bumper[X]</code> is how far the ball is to the right of the bumper's centre, and "
        "<code>ball[Y] - bumper[Y]</code> is how far it is above.",
        "Here is one kick, worked out. The ball is 6 to the right of the centre and 8 above it, so "
        "<code>gap</code> is 10. Across: 6 / 10 * 8 is 4.8. Up: 8 / 10 * 8 is 6.4. The ball leaves going "
        "right and up, straight away from the bumper.",
        "Dividing by <code>gap</code> and multiplying by <code>KICK</code> means the ball always leaves at the same "
        "speed, 8, whether it hit the bumper near the middle or near the edge.",
    ],
    code=stage(A.PINBALL, 3),
    run=dict(frames=200, shots=[200], wide=360, random=True,
             probe="distance(0, 0, 3, 4)", probe_at=[1], expect=["frame 1 5.0"],
             probe_label="distance(0, 0, 3, 4), worked out by the program"),
    predict=dict(
        q="The ball's centre is 35 away from a bumper's centre. <code>BALL_R</code> is 10 and the bumper's radius is 30. Is the ball touching the bumper?",
        right="Yes, because 35 is less than 10 + 30",
        why="The two radii add up to 40. The centres are 35 apart, which is less than 40, so the two circles overlap a little and the gate is True.",
        wrong=[("No, because 35 is more than 30", "The ball has a radius too. The gap is compared with both radii added together, which is 40."),
               ("No, they only touch when the distance is 0", "A distance of 0 would mean the two centres are in the same place. The edges meet when the distance equals the two radii added together.")],
    ),
)

P4C4 = dict(
    title="Flippers",
    teach=[
        "The two flippers are at the bottom of the table, at the height <code>FLIPPER_Y</code>, with a gap "
        "between them that is <code>GAP</code> wide. A ball that falls through the gap is lost.",
        "A comparison gives True or False, and that value can be saved in a variable. <code>on_left</code> is "
        "True when the ball is over the left flipper, <code>on_right</code> when it is over the right flipper, "
        "<code>falling</code> when it is moving down, and <code>at_flipper</code> when it is falling and is at the height of the flippers.",
        "The first two gates are for a flipper that is down. The ball gets a small speed up and a speed across "
        "toward the gap. The last two gates are for a flipper whose arrow key is held: the ball's speed up is set to <code>FLIP</code>, which is much bigger.",
        "A held flipper also gives the ball a random speed across, from 1 to 4, toward the middle. Without it, a "
        "ball sent up from one flipper would always land in the same place on the other flipper. With both keys "
        "held, it could bounce from flipper to flipper for ever and never reach a bumper.",
    ],
    code=stage(A.PINBALL, 4),
    run=dict(frames=400, shots=[400], wide=360, random=True, keys=[["LEFT", 1, 400], ["RIGHT", 1, 400]],
             caption="The window after 400 updates with both arrow keys held"),
    predict=dict(
        q="The ball lands on the left flipper while the left arrow key is held. The gate "
          "<code>if at_flipper and on_left:</code> sets <code>ball[SPEED_Y]</code> to 2. Further down, the gate "
          "that also checks the left arrow key sets it to <code>FLIP</code>, which is 11. What is <code>ball[SPEED_Y]</code> after both gates?",
        right="11",
        why="Both gates are True, and they run in order. The later line replaces the value the earlier line set, so the ball leaves with a speed of 11.",
        wrong=[("2", "The gate that checks the arrow key runs after the first gate and sets the speed again."),
               ("13", "Each line sets the speed with =. Neither line adds to it.")],
    ),
)

P4_HINGE = dict(
    q="Which line makes the ball fall faster and faster, and not at one steady speed?",
    right="ball[SPEED_Y] = ball[SPEED_Y] - GRAVITY",
    why="This line changes the speed itself on every update, so each update moves the ball further than the one before.",
    wrong=[("ball[Y] = ball[Y] + ball[SPEED_Y]", "This line moves the ball by its speed. If the speed never changed, the ball would fall at one steady speed."),
           ("ball[X] = ball[X] + ball[SPEED_X]", "This line moves the ball across the window. It has nothing to do with falling.")],
)

PIN2, PIN3, PIN4, PIN5 = (stage(A.PINBALL, n) for n in (2, 3, 4, 5))

P4_BUILD = dict(
    minutes=23, title="Your pinball table",
    intro=[
        "You are building a pinball table in three steps. Step 1 adds the bumpers. Step 2 adds the flippers. "
        "Step 3 adds a score and gives you three balls. Run your file at the end of each step.",
        "You start from a file that already has the ball, gravity and the walls: the program from chunk 2. "
        "Download it, save it as <code>FILE</code>, and run it once before you change anything.",
    ],
    before='<div class="toolbar"><a class="btn" href="arcade_pinball_starter.py" download>Download the starter file</a></div>',
    how="In each step, go through the file from the top line to the last line. Most lines are already in "
        "your file. The new lines are shown in the place where they go. Some new lines are questions: pick what goes in the blank, then type the line.",
    passes=[
        dict(name="Step 1 of 3: bumpers", start=PIN2, program=PIN3,
             says="This is the floor exit. When it runs, the ball bounces off four orange bumpers.",
             steps=[
                 dict(line="    for bumper in bumpers:",
                      q="This loop looks at each bumper in turn, to see if the ball is touching it.",
                      blank="    for bumper in ____:", right="bumpers",
                      why="<code>bumpers</code> is the list of all the bumpers, so <code>bumper</code> is one bumper each time round the loop.",
                      wrong=[("ball", "ball is a list of four numbers, so bumper would be a number each time, and bumper[X] would stop with an error."),
                             ("range(4)", "bumper would be the numbers 0, 1, 2 and 3, not the bumpers, and bumper[X] would stop with an error.")]),
                 dict(line="        if gap < BALL_R + bumper[RADIUS]:",
                      q="This gate is True when the ball is touching the bumper.",
                      blank="        if gap ____ BALL_R + bumper[RADIUS]:", right="<",
                      why="The two circles touch when the distance between their centres is less than the two radii added together.",
                      wrong=[(">", "That is True whenever the ball is away from the bumper, so the ball would be kicked on nearly every update."),
                             ("==", "gap is a number with decimals. It is almost never exactly equal to the two radii added together.")]),
                 dict(line="            ball[SPEED_Y] = (ball[Y] - bumper[Y]) / gap * KICK",
                      q="The new speed up or down comes from how far the ball is above the bumper's centre.",
                      blank="            ball[SPEED_Y] = (ball[Y] - bumper[____]) / gap * KICK", right="Y",
                      why="<code>ball[Y] - bumper[Y]</code> is how far the ball is above the centre of the bumper. Both are y values.",
                      wrong=[("X", "That subtracts an x from a y. The two numbers measure different directions, so the ball would leave in a wrong direction."),
                             ("RADIUS", "That subtracts the bumper's radius, which is a size and not a position.")]),
             ]),
        dict(name="Step 2 of 3: flippers", start=PIN3, program=PIN4,
             says="This is the middle exit. When it runs, the left and right arrow keys work the flippers.",
             steps=[
                 dict(line="    on_left = ball[X] < WIDTH / 2 - GAP / 2",
                      q="<code>WIDTH / 2</code> is the middle of the table. The left flipper ends half a gap to the left of the middle.",
                      blank="    on_left = ball[X] < WIDTH / 2 ____ GAP / 2", right="-",
                      why="Subtracting half the gap from the middle gives the x where the left flipper ends. The ball is over the left flipper when its x is less than that.",
                      wrong=[("+", "That is the x where the right flipper starts, so the left flipper would cover the gap."),
                             ("*", "That multiplies 250 by 35, which is far bigger than any x in the window, so on_left would be True all the time.")]),
                 dict(line="    falling = ball[SPEED_Y] < 0",
                      q="<code>falling</code> is True when the ball is moving down.",
                      blank="    falling = ball[SPEED_Y] ____ 0", right="<",
                      why="A speed up or down that is less than 0 moves the ball down.",
                      wrong=[(">", "A speed more than 0 moves the ball up, so this would be True when the ball is rising."),
                             ("==", "The speed is exactly 0 only for a moment at the top of a bounce.")]),
                 dict(line="    if at_flipper and on_left and window.keyboard[arcade.key.LEFT]:",
                      q="This gate is True when the ball is on the left flipper and the left arrow key is held.",
                      blank="    if at_flipper and on_left ____ window.keyboard[arcade.key.LEFT]:", right="and",
                      why="All three things have to be True together, so they are joined with <code>and</code>.",
                      wrong=[("or", "Then holding the left arrow key would be enough, wherever the ball was, and the ball would be sent up on every update."),
                             ("not", "not goes in front of one value. It cannot join two values, so Python would stop with a SyntaxError.")]),
                 dict(line="        ball[SPEED_Y] = FLIP",
                      q="The flipper hits the ball hard, up the table.",
                      blank="        ball[SPEED_Y] = ____", right="FLIP",
                      why="<code>FLIP</code> is 11. A speed up of 11 sends the ball about halfway up the table, about 300 pixels.",
                      wrong=[("-FLIP", "A negative speed moves the ball down, so the flipper would throw the ball out of the bottom."),
                             ("2", "That is the same small speed as a flipper that is down, so holding the arrow key would make no difference.")]),
             ]),
        dict(name="Step 3 of 3: a score and three balls", start=PIN4, program=PIN5,
             says=["This is the stretch exit. The list <code>game</code> holds two numbers: the score at position "
                   "<code>SCORE</code> and the balls you have left at position <code>BALLS</code>.",
                   "<code>arcade.draw_text</code> writes words in the window. Its values are the words, the x, the y, "
                   "the colour and the size of the letters. When you run it, the terminal may show a PerformanceWarning "
                   "about <code>draw_text</code>. That is a warning, not an error. The game still runs.",
                   "When no balls are left, the line <code>return</code> at the top of <code>on_update</code> ends the "
                   "function straight away. Nothing moves any more, and the game is over.",
                   "<b>Why a list, and not a plain variable called <code>score</code>?</b> <code>on_update</code> is a "
                   "function. Inside a function, the line <code>score = score + 10</code> cannot change a variable made "
                   "outside the function. Python stops with an error called UnboundLocalError.",
                   "Changing a number inside a list works: <code>game[SCORE] = game[SCORE] + POINTS</code>. That is why "
                   "every number that changes in today's arcade programs is kept in a list.",
                   "Three names programmers use:",
                   "<ul><li>The gate with <code>return</code> at the top of <code>on_update</code> is a <b>guard clause</b>.</li>"
                   "<li>A number that keeps adding up, like the score, is an <b>accumulator</b>.</li>"
                   "<li>A number that goes up or down by 1 each time, like the balls left, is a <b>counter</b>.</li></ul>"],
             steps=[
                 dict(line="            game[SCORE] = game[SCORE] + POINTS",
                      q="Each time the ball touches a bumper, the score goes up by <code>POINTS</code>.",
                      blank="            game[____] = game[____] + POINTS", right=("SCORE", "SCORE"),
                      why="The line reads the score, adds <code>POINTS</code> to it, and saves the result as the new score.",
                      wrong=[(("BALLS", "BALLS"), "That would give you 10 more balls every time the ball touched a bumper."),
                             (("SCORE", "BALLS"), "That would set the score to the number of balls plus 10, so the score could never be more than 13.")]),
                 dict(line="        game[BALLS] = game[BALLS] - 1",
                      q="The ball has fallen out through the bottom. You have one ball fewer.",
                      blank="        game[BALLS] = game[BALLS] ____ 1", right="-",
                      why="Each lost ball takes 1 away, so after three lost balls <code>game[BALLS]</code> is 0 and the game is over.",
                      wrong=[("+", "The number of balls would go up each time you lost one, so the game would never end."),
                             ("*", "Multiplying by 1 leaves the number as it is, so you would have 3 balls for ever.")]),
                 dict(line='    arcade.draw_text(f"Score: {game[SCORE]}", 20, HEIGHT - 40, arcade.color.WHITE, 18)',
                      q="The words to write are an f-string. The curly brackets hold the value to show.",
                      blank='    arcade.draw_text(f"Score: {____}", 20, HEIGHT - 40, arcade.color.WHITE, 18)', right="game[SCORE]",
                      why="<code>game[SCORE]</code> is the score itself, the number at position 0 of <code>game</code>.",
                      wrong=[("SCORE", "SCORE is the position number 0, so the window would say Score: 0 all the time."),
                             ("game", "That would show the whole list, such as [20, 3], and not only the score.")]),
             ]),
    ],
    run=dict(frames=500, shots=[500], wide=360, random=True, keys=[["LEFT", 1, 500], ["RIGHT", 1, 500]],
             captions=["After 500 updates with both arrow keys held, on one run"]),
    sheet=[("Step 1", "The ball bounces off the four bumpers"),
           ("Step 2, no key held", "The ball bounces weakly off a flipper, toward the gap"),
           ("Step 2, arrow key held", "The flipper tips up and sends the ball up the table"),
           ("Step 3", "The score goes up by 10 at each bumper, and the game ends after three balls")],
)

PART4 = dict(
    num=4, slug="arcade_part4_pinball", title="Pinball", minutes=55,
    subtitle="A ball with gravity, walls, bumpers, two flippers and a score.",
    file=N + "_pinball.py",
    new=["speed", "gravity", "<code>abs</code>", "touching circles and <code>distance</code>",
         "True or False saved in a variable", "<code>draw_text</code>"],
    reuse="a list of lists, <code>on_update</code> and <code>on_draw</code>, the arrow keys, a function you write",
    check=dict(minutes=3, title="Two questions about part 3", body="Answer with a neighbour before you pick.",
               questions=[
                   dict(q="The line <code>flake[Y] = flake[Y] - flake[SIZE]</code> runs on every update. What does the flake do?",
                        right="It moves down",
                        why="y is counted from the bottom edge, so a smaller y is lower in the window.",
                        wrong=[("It moves up", "Subtracting makes y smaller, and a smaller y is lower in the window."),
                               ("It gets smaller", "The line changes the flake's y. Its size stays the same.")]),
                   dict(q="What is the value of <code>window.keyboard[arcade.key.LEFT]</code>?",
                        right="True while the left arrow key is held down, and False when it is not",
                        why="It says whether the key is down right now, so a gate can check it on every update.",
                        wrong=[("True one time, at the moment the key is pressed", "It stays True for as long as the key is held down."),
                               ("The number of times the key has been pressed", "It is True or False, not a count.")]),
               ]),
    chunks=[P4C1, P4C2, P4C3, P4C4], hinge=P4_HINGE, build=P4_BUILD,
    exits=dict(
        floor="Step 1: your table has four bumpers and the ball bounces off them.",
        middle="Step 2: your table has two flippers that work with the left and right arrow keys.",
        stretch="Step 3: your table keeps a score and ends the game after three balls. Then make the table yours: "
                "move the bumpers, add a fifth bumper to the list, or change <code>GRAVITY</code>, <code>KICK</code> and <code>FLIP</code> one at a time."),
    ideas=[("Speed and gravity",
            "A position changes by a speed on every update. Gravity changes the speed on every update."),
           ("Bounce by setting the direction",
            "At a wall, <code>abs</code> sets which way the ball goes. The ball cannot be turned back into the wall."),
           ("Touching is a distance",
            "Two circles touch when the distance between their centres is less than their two radii added together.")],
    teacher=dict(
        timing=[("Quick check", 3), ("Chunk 1, speed and gravity", 5), ("Chunk 2, walls", 6),
                ("Chunk 3, bumpers", 8), ("Chunk 4, flippers", 8), ("Hinge question", 2), ("Build", 23)],
        pacing="Most students will finish step 1 and some will finish step 2. A student who has lost their place can "
               "download the file for the start of the next step from the links under Files.",
        see=[("The ball passes through a bumper.",
              "Check the gate: <code>gap &lt; BALL_R + bumper[RADIUS]</code>. Then check that the two speed lines are inside the gate."),
             ("<code>NameError: name 'bumpers' is not defined</code>",
              "The line that makes the list <code>bumpers</code> goes near the bottom of the file, above <code>new_ball()</code>."),
             ("The flippers do not move.",
              "Click on the window first. Then check that the two <code>draw_line</code> lines use <code>left_tip</code> and <code>right_tip</code>."),
             ("Holding both arrow keys keeps the ball in play for a long time.",
              "That is how this simple flipper works: it is up for as long as the key is held. The random speed across sends the ball somewhere new each time, so it still reaches the bumpers, and it is still lost when it falls through the gap."),
             ("After step 3 the terminal shows <code>PerformanceWarning: draw_text is an extremely slow function</code>.",
              "It is a warning, not an error, and the game runs as it should. arcade suggests Text objects for programs "
              "that write a lot of words; for two or three lines of text, <code>draw_text</code> is fine. The Catch, Fish tank "
              "and Make your own idea programs show the same warning."),
             ("A student asks how <code>distance</code> works.",
              "It is the Pythagorean theorem: the two differences are the short sides of a right triangle and the distance is the long side.")],
        short="Run chunks 1 to 4 on the projector and have every student do step 1 only. Play the finished table from the projector to end the block.",
        files='Starter: <a href="arcade_pinball_starter.py">arcade_pinball_starter.py</a>. After step 1: '
              '<a href="arcade_pinball_bumpers.py">arcade_pinball_bumpers.py</a>. After step 2: '
              '<a href="arcade_pinball_flippers.py">arcade_pinball_flippers.py</a>. Finished: '
              '<a href="arcade_pinball.py">arcade_pinball.py</a>.',
    ),
)
