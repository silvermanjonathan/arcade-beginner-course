"""The pygame version of the course, parts 3 and 4: snowfall and pinball."""
from stages import stage
import pygame_programs as G
import figures

N = "Jonathan"

# ------------------------------------------------------------------------------ part 3
P3C1 = dict(
    title="Moving is changing y a little in every frame",
    teach=[
        "A snowflake is a list of three numbers: its x, its y and its size. To make a flake fall, the update "
        "part adds to its y. y is counted from the top edge, so a bigger y is lower in the window.",
        "The amount added is the flake's own size, <code>flake[SIZE]</code>. A flake of size 4 moves down "
        "4 in every frame and a flake of size 1 moves down 1, so the big flakes fall faster than the small ones.",
        "Each frame draws a whole new picture, from the background up. That is why the draw part starts with "
        "<code>screen.fill(SKY)</code>: it paints over the last picture. Without it, every old snowflake would "
        "stay where it was drawn, and the flakes would leave white streaks down the window.",
    ],
    code=stage(G.SNOW, 1),
    run=dict(frames=700, shots=[60, 700], random=True),
    predict=dict(
        q="Every flake moves down in every frame, and nothing in the program moves a flake back up. "
          "What will the window show after 700 frames, which is about 12 seconds?",
        right="An empty dark blue sky",
        why="The window is 600 tall and even the slowest flake moves down 1 in every frame, so after 700 frames "
            "every flake has a y of more than 600. The flakes are still in the list, but they are below the bottom edge where you cannot see them.",
        wrong=[("Snow piled up along the bottom edge", "Nothing in the program stops a flake at the bottom edge. Its y keeps getting bigger and it leaves the window."),
               ("Snow still falling, the same as at the start", "No line makes new flakes or moves a flake back to the top, so the 200 flakes fall out of the window one by one.")],
    ),
)

P3C2 = dict(
    named=[('Wrap-around', 'Sending a thing that leaves one edge back in at the opposite edge is called wrap-around, the same idea as a clock going from 12 back to 1.')],
    title="Wrap: leave at the bottom, come back at the top",
    teach=[
        "One gate keeps the snow falling for as long as the program runs. When a flake's y is more than "
        "<code>HEIGHT</code>, the flake has left through the bottom edge, and the gate sets its y to 0, the top edge. "
        "The flake then falls through the window again.",
        "Sending something that leaves at one edge back in at the opposite edge is called <b>wrapping</b>.",
    ],
    code=stage(G.SNOW, 2),
    run=dict(frames=700, shots=[700], random=True,
             probe="min(f[Y] for f in flakes), max(f[Y] for f in flakes)", probe_at=[700],
             probe_label="The smallest and the largest flake y after 700 frames"),
    predict=dict(
        q="A flake has y = 598 and size 4. What is its y at the end of the next frame?",
        right="0",
        why="The first line makes y = 598 + 4 = 602. Then the gate <code>if flake[Y] &gt; HEIGHT:</code> is True, "
            "because 602 is more than 600, so y is set to 0. Both lines run in the same frame.",
        wrong=[("602", "That is the y after the first line. The gate comes next in the same frame, and 602 is more than 600."),
               ("600", "The gate sets y to 0, the top edge, not to HEIGHT.")],
    ),
)

P3C3 = dict(
    named=[('Polling', 'Asking "is the key down right now?" in every frame is called polling.')],
    title="Arrow keys: is the key down right now?",
    teach=[
        "<code>keys = pygame.key.get_pressed()</code> asks pygame which keys are down in this frame. Then "
        "<code>keys[pygame.K_LEFT]</code> is True while the left arrow key is held down and False when it is not. "
        "<code>pygame.K_RIGHT</code> is the right arrow key. A gate can use this value like any other True or False.",
        "While an arrow key is down, every flake's x changes by <code>WIND</code> in every frame, so the snow "
        "blows sideways. Two more gates wrap the flakes at the left edge and the right edge.",
    ],
    code=stage(G.SNOW, 3),
    run=dict(frames=60, shots=[60], random=True, keys=[["RIGHT", 1, 60]],
             probe="flakes[0][X]", probe_at=[1, 2, 3, 4, 5],
             probe_label="The x of the first flake after each of the first 5 frames, with the right arrow key held",
             caption="The window after 60 frames with the right arrow key held"),
    predict=dict(
        q="You hold the right arrow key down. What do the flakes do?",
        right="They move right as they fall, and a flake that passes the right edge comes back at the left edge",
        why="While the key is down, <code>flake[X] = flake[X] + WIND</code> runs in every frame, so x grows by 3 "
            "each time. When x is more than <code>WIDTH</code>, the last gate sets x to 0, the left edge.",
        wrong=[("They move right and pile up at the right edge", "The gate if flake[X] > WIDTH: sends a flake that passes the right edge back to x = 0."),
               ("They move left as they fall", "The gate for pygame.K_RIGHT adds WIND to x, and a bigger x is further right.")],
    ),
)

P3_HINGE = dict(
    q="You want every flake to fall twice as fast. Which one change does that?",
    right="Change the first line of the loop to flake[Y] = flake[Y] + flake[SIZE] * 2",
    why="That line is the one that moves a flake down. Adding twice as much in every frame makes every flake fall twice as fast.",
    wrong=[("Change FLAKE_COUNT from 200 to 400", "That makes twice as many flakes. Each flake still moves down by its size in every frame."),
           ("Change clock.tick(60) to clock.tick(30)", "That runs half as many frames in a second, so everything would move at half the speed.")],
)

SNOW_FINAL = stage(G.SNOW, 3)

P3_BUILD = dict(
    minutes=12, title="Snowfall",
    intro=[
        "You are making snow that falls past a window for as long as the program runs. The big flakes look "
        "close and fall fast. The small flakes look far away and fall slowly. The left and right arrow keys are the wind.",
        "This file has the same shape as your starry night: names at the top, the lines that open the window, "
        "a loop that makes a list of small lists, and a frame loop with an update part and a draw part.",
    ],
    passes=[dict(program=SNOW_FINAL, steps=[
        dict(line="    flakes.append([x, y, size])",
             q="This line puts the new flake, a small list of three numbers, at the end of <code>flakes</code>.",
             blank="    flakes.append(____)", right="[x, y, size]",
             why="The square brackets make one small list, and <code>append</code> adds that one item to <code>flakes</code>.",
             wrong=[("x, y, size", "append takes one item. With three values Python stops with an error."),
                    ("(x, y, size)", "Round brackets make a group of values that cannot be changed, so the line flake[Y] = ... would stop with an error.")]),
        dict(line="        flake[Y] = flake[Y] + flake[SIZE]",
             q="This line moves the flake down by its own size.",
             blank="        flake[Y] = flake[Y] ____ flake[SIZE]", right="+",
             why="y is counted from the top edge, so adding to y moves the flake down.",
             wrong=[("-", "Subtracting from y moves the flake up, because y is counted from the top edge."),
                    ("*", "A flake of size 1 would never move, and the other flakes would jump off the bottom of the window.")]),
        dict(line="        if keys[pygame.K_LEFT]:",
             q="This gate is True while the left arrow key is held down. The line under it moves the flake left.",
             blank="        if keys[pygame.____]:", right="K_LEFT",
             why="The line under this gate subtracts <code>WIND</code> from x, which moves the flake left, so it belongs to the left arrow key.",
             wrong=[("K_RIGHT", "The line under this gate moves the flake left, so the right arrow key would blow the snow the wrong way."),
                    ("K_DOWN", "That is the down arrow key. The wind is on the left and right arrow keys.")]),
        dict(line="        if flake[Y] > HEIGHT:",
             q="This gate is True when the flake has left through the bottom edge.",
             blank="        if flake[Y] > ____:", right="HEIGHT",
             why="The bottom edge is y = <code>HEIGHT</code>, so a y of more than <code>HEIGHT</code> is out of the window.",
             wrong=[("0", "Every flake in the window has a y of more than 0, so every flake would be sent to the top in every frame and no snow would fall."),
                    ("1200", "The flake would fall a whole window's height out of sight before it came back.")]),
        dict(line="            flake[Y] = 0",
             q="The flake has left through the bottom edge. Send it back to the top edge.",
             blank="            flake[Y] = ____", right="0",
             why="y = 0 is the top edge.",
             wrong=[("HEIGHT", "y = HEIGHT is the bottom edge. In the next frame the flake would be past it again, so it would stay at the bottom."),
                    ("-200", "The flake would start 200 above the window, so it would be out of sight for a while.")]),
        dict(line="        if flake[X] > WIDTH:",
             q="This gate is True when the flake has left through the right edge.",
             blank="        if flake[X] ____ WIDTH:", right=">",
             why="The right edge is x = <code>WIDTH</code>, so an x more than <code>WIDTH</code> is out of the window.",
             wrong=[("<", "That is True for every flake in the window, so every flake would be sent to x = 0 in every frame."),
                    ("==", "x changes 3 at a time, so it can go from 799 to 802 and never be equal to 800.")]),
    ])],
    run=dict(frames=120, shots=[120], random=True, keys=[["LEFT", 60, 120]],
             captions=["After 120 frames, with the left arrow key held for the last 60, on one run"]),
    sheet=[("No keys held", "Snow falls straight down and never runs out"),
           ("Big flakes and small flakes", "The big flakes fall faster"),
           ("Left arrow key held", "The snow moves left as it falls"),
           ("A flake at the left edge", "Comes back at the right edge")],
)

PART3 = dict(
    num=3, slug="pygame_part3_snowfall", title="Snowfall", minutes=30,
    subtitle="Make 200 snowflakes fall, wrap them at the edges, and blow them with the arrow keys.",
    file=N + "_snow.py",
    new=["moving a shape", "wrapping at an edge", "<code>pygame.key.get_pressed</code> and the arrow keys"],
    reuse="a list of lists, the update part and the draw part of the frame loop, gates",
    check=dict(minutes=3, title="Two questions about part 2", body="Answer with a neighbour before you pick.",
               questions=[
                   dict(q="The frame loop has an update part and a draw part. What does each one do?",
                        right="The update part changes the numbers and the draw part draws them",
                        why="Every frame changes the numbers first and then draws whatever the numbers are now.",
                        wrong=[("The draw part changes the numbers and the update part draws them", "It is the other way round. The draw part is the one that holds the drawing lines."),
                               ("The update part runs one time, before the loop", "Both parts are inside the frame loop, so both run in every frame.")]),
                   dict(q="A circle is drawn with the colour <code>(40, 40, 40)</code>. What does it look like?",
                        right="A dark grey, close to black",
                        why="Three equal numbers make a grey, and 40 is close to 0, which is black.",
                        wrong=[("Bright white", "White is (255, 255, 255). 40 is close to 0."),
                               ("A circle 40 wide", "The size of a circle is its radius, which is a separate value given to pygame.draw.circle.")]),
               ]),
    chunks=[P3C1, P3C2, P3C3], hinge=P3_HINGE, build=P3_BUILD,
    exits=dict(
        floor="Your file runs with no error, and the snow falls and never runs out.",
        middle="The left and right arrow keys blow the snow sideways, and it wraps at both side edges.",
        stretch="Make a flake come back at a new place: in the gate for the bottom edge, also set "
                "<code>flake[X]</code> to <code>random.randint(0, WIDTH)</code>. Then make the up arrow key "
                "slow the snow down, by subtracting 1 from every flake's y while <code>pygame.K_UP</code> is held."),
    ideas=[("Moving is a small change in every frame",
            "A shape moves when the update part adds to or subtracts from its x or its y. The amount is its speed."),
           ("Wrap at an edge",
            "When a thing leaves through one edge, a gate puts it back at the opposite edge."),
           ("Is the key down right now?",
            "<code>keys[pygame.K_LEFT]</code> is True or False, so a gate can use it.")],
    teacher=dict(
        timing=[("Quick check", 3), ("Chunk 1, falling", 4), ("Chunk 2, wrapping", 4),
                ("Chunk 3, arrow keys", 5), ("Hinge question", 2), ("Build", 12)],
        pacing="This is the shortest part and the one to cut if the block is running late.",
        see=[("The snow falls once and the sky empties.",
              "The gate for the bottom edge is missing, or it is outside the <code>for</code> loop."),
             ("The arrow keys do nothing.",
              "The window has to be the front window. Click on it once, then hold the key. Then check that the <code>keys = ...</code> line is inside the frame loop."),
             ("All the flakes sit on the left edge.",
              "The last gate has <code>&lt;</code> where it needs <code>&gt;</code>."),
             ("<code>TypeError: 'tuple' object does not support item assignment</code>",
              "The <code>append</code> line has round brackets inside it. A flake is a list, in square brackets.")],
        short="Do chunks 1 and 2 on the projector, skip the build, and move to part 4. Part 4 teaches the arrow keys again when it reaches the flippers.",
        files='Finished program: <a href="pygame_snowfall.py">pygame_snowfall.py</a>.',
    ),
)

# ------------------------------------------------------------------------------ part 4
P4C1 = dict(
    named=[('Physics step', 'Adding gravity to the speed, then the speed to the position, once per frame is called a physics step; real game engines do the same thing, many times a second.')],
    title="Speed and gravity",
    teach=[
        "The ball is a list of four numbers: its x, its y, its <b>speed</b> across and its speed up or down. "
        "A speed is how far the ball moves in one frame. <code>ball[SPEED_X]</code> is 2, so the ball moves 2 to the right in every frame.",
        "<b>Gravity</b> is a change to the speed. In every frame, <code>GRAVITY</code> is added to "
        "<code>ball[SPEED_Y]</code>. Then the speed is added to the position. A positive <code>ball[SPEED_Y]</code> "
        "moves the ball down, because y is counted from the top edge.",
    ],
    code=stage(G.PINBALL, 1),
    run=dict(frames=60, shots=[20, 60], wide=360,
             probe="round(ball[SPEED_Y], 1), round(ball[Y], 1)", probe_at=[1, 2, 3, 10],
             expect=["frame 10 (2.0, 61.0)"],
             probe_label="ball[SPEED_Y] and ball[Y] after frames 1, 2, 3 and 10, rounded to one decimal place"),
    predict=dict(
        q="<code>ball[SPEED_Y]</code> starts at 0 and <code>GRAVITY</code> is 0.2. What is <code>ball[SPEED_Y]</code> after 10 frames?",
        right="2.0",
        why="Each frame adds 0.2, and 10 times 0.2 is 2. The speed keeps growing, so the ball falls a "
            "little further in each frame than in the one before. That is why a falling ball speeds up.",
        wrong=[("0.2", "That is the speed after one frame. GRAVITY is added again in every frame."),
               ("-2.0", "GRAVITY is added, so the speed goes above 0. A positive speed moves the ball down.")],
    ),
    after=["Nothing stops this ball. It falls out through the bottom edge and does not come back."],
)

P4C2 = dict(
    title="Walls, and a new ball",
    teach=[
        "<code>abs</code> gives a number with any minus sign removed: <code>abs(-3)</code> is 3 and <code>abs(3)</code> is 3.",
        "When the ball reaches the left wall it has to move right, so its speed across is set to "
        "<code>abs(ball[SPEED_X])</code>, which is never negative. At the right wall it has to move left, so the "
        "speed is set to <code>-abs(ball[SPEED_X])</code>. At the top wall the ball has to move down, so "
        "<code>ball[SPEED_Y]</code> is set to <code>abs(ball[SPEED_Y])</code>. "
        "The ball's centre stays one radius, <code>BALL_R</code>, away from each wall.",
        "There is no wall at the bottom. When the ball has fallen out, the function <code>new_ball</code> puts it "
        "back near the top with a random speed across. <code>new_ball</code> changes the numbers inside the list <code>ball</code>.",
    ],
    code=stage(G.PINBALL, 2),
    run=dict(frames=300, shots=[100, 300], wide=360, random=True),
    predict=dict(
        q="The ball is at the right wall and <code>ball[SPEED_X]</code> is 3. The gate runs "
          "<code>ball[SPEED_X] = -abs(ball[SPEED_X])</code>. What is <code>ball[SPEED_X]</code> now?",
        right="-3",
        why="<code>abs(3)</code> is 3, and the minus sign in front makes it -3, so the ball now moves left. If the "
            "gate runs again in the next frame, <code>-abs(-3)</code> is still -3. The ball cannot be turned back toward the wall.",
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
        "<code>ball[Y] - bumper[Y]</code> is how far it is below.",
        "Here is one kick, worked out. The ball is 6 to the right of the centre and 8 below it, so "
        "<code>gap</code> is 10. Across: 6 / 10 * 8 is 4.8. Down: 8 / 10 * 8 is 6.4. The ball leaves going "
        "right and down, straight away from the bumper.",
        "Dividing by <code>gap</code> and multiplying by <code>KICK</code> means the ball always leaves at the same "
        "speed, 8, whether it hit the bumper near the middle or near the edge.",
    ],
    code=stage(G.PINBALL, 3),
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
        "The two flippers are near the bottom of the table, at the height <code>FLIPPER_Y</code>, with a gap "
        "between them that is <code>GAP</code> wide. A ball that falls through the gap is lost.",
        "A comparison gives True or False, and that value can be saved in a variable. <code>on_left</code> is "
        "True when the ball is over the left flipper, <code>on_right</code> when it is over the right flipper, "
        "<code>falling</code> when it is moving down, and <code>at_flipper</code> when it is falling and is at the height of the flippers.",
        "The first two gates are for a flipper that is down. The ball gets a small speed up, which is a negative "
        "<code>ball[SPEED_Y]</code>, and a speed across toward the gap. The last two gates are for a flipper whose "
        "arrow key is held: the ball's speed is set to <code>-FLIP</code>, a much bigger speed up.",
        "A held flipper also gives the ball a random speed across, from 1 to 4, toward the middle. Without it, a "
        "ball sent up from one flipper would always land in the same place on the other flipper. With both keys "
        "held, it could bounce from flipper to flipper for ever and never reach a bumper.",
    ],
    code=stage(G.PINBALL, 4),
    run=dict(frames=400, shots=[400], wide=360, random=True, keys=[["LEFT", 1, 400], ["RIGHT", 1, 400]],
             caption="The window after 400 frames with both arrow keys held"),
    predict=dict(
        q="The ball lands on the left flipper while the left arrow key is held. The gate "
          "<code>if at_flipper and on_left:</code> sets <code>ball[SPEED_Y]</code> to -2. Further down, the gate "
          "that also checks the left arrow key sets it to <code>-FLIP</code>, and <code>FLIP</code> is 11. What is <code>ball[SPEED_Y]</code> after both gates?",
        right="-11",
        why="Both gates are True, and they run in order. The later line replaces the value the earlier line set, so the ball leaves with a speed of 11 upward.",
        wrong=[("-2", "The gate that checks the arrow key runs after the first gate and sets the speed again."),
               ("-13", "Each line sets the speed with =. Neither line adds to it.")],
    ),
)

P4_HINGE = dict(
    q="Which line makes the ball fall faster and faster, and not at one steady speed?",
    right="ball[SPEED_Y] = ball[SPEED_Y] + GRAVITY",
    why="This line changes the speed itself in every frame, so each frame moves the ball further than the one before.",
    wrong=[("ball[Y] = ball[Y] + ball[SPEED_Y]", "This line moves the ball by its speed. If the speed never changed, the ball would fall at one steady speed."),
           ("ball[X] = ball[X] + ball[SPEED_X]", "This line moves the ball across the window. It has nothing to do with falling.")],
)

PIN2, PIN3, PIN4, PIN5 = (stage(G.PINBALL, n) for n in (2, 3, 4, 5))

P4_BUILD = dict(
    minutes=23, title="Your pinball table",
    intro=[
        "You are building a pinball table in three steps. Step 1 adds the bumpers. Step 2 adds the flippers. "
        "Step 3 adds a score and gives you three balls. Run your file at the end of each step.",
        "You start from a file that already has the ball, gravity and the walls: the program from chunk 2. "
        "Download it, save it as <code>FILE</code>, and run it once before you change anything.",
    ],
    before='<div class="toolbar"><a class="btn" href="pygame_pinball_starter.py" download>Download the starter file</a></div>',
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
                      wrong=[(">", "That is True whenever the ball is away from the bumper, so the ball would be kicked in nearly every frame."),
                             ("==", "gap is a number with decimals. It is almost never exactly equal to the two radii added together.")]),
                 dict(line="            ball[SPEED_Y] = (ball[Y] - bumper[Y]) / gap * KICK",
                      q="The new speed up or down comes from how far the ball is below the bumper's centre.",
                      blank="            ball[SPEED_Y] = (ball[Y] - bumper[____]) / gap * KICK", right="Y",
                      why="<code>ball[Y] - bumper[Y]</code> is how far the ball is below the centre of the bumper. Both are y values.",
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
                 dict(line="    falling = ball[SPEED_Y] > 0",
                      q="<code>falling</code> is True when the ball is moving down.",
                      blank="    falling = ball[SPEED_Y] ____ 0", right=">",
                      why="y is counted from the top edge, so a speed of more than 0 moves the ball down.",
                      wrong=[("<", "A speed less than 0 moves the ball up, so this would be True when the ball is rising."),
                             ("==", "The speed is exactly 0 only for a moment at the top of a bounce.")]),
                 dict(line="    if at_flipper and on_left and keys[pygame.K_LEFT]:",
                      q="This gate is True when the ball is on the left flipper and the left arrow key is held.",
                      blank="    if at_flipper and on_left ____ keys[pygame.K_LEFT]:", right="and",
                      why="All three things have to be True together, so they are joined with <code>and</code>.",
                      wrong=[("or", "Then holding the left arrow key would be enough, wherever the ball was, and the ball would be sent up in every frame."),
                             ("not", "not goes in front of one value. It cannot join two values, so Python would stop with a SyntaxError.")]),
                 dict(line="        ball[SPEED_Y] = -FLIP",
                      q="The flipper hits the ball hard, up the table.",
                      blank="        ball[SPEED_Y] = ____", right="-FLIP",
                      why="<code>FLIP</code> is 11. A speed of -11 moves the ball up fast, about halfway up the table, about 300 pixels.",
                      wrong=[("FLIP", "A positive speed moves the ball down, so the flipper would throw the ball out of the bottom."),
                             ("-2", "That is the same small speed as a flipper that is down, so holding the arrow key would make no difference.")]),
             ]),
        dict(name="Step 3 of 3: a score and three balls", start=PIN4, program=PIN5,
             says=["This is the stretch exit. Two new variables are made above the frame loop: <code>score</code> and "
                   "<code>balls</code>, the number of balls you have left. The score is printed in the terminal "
                   "each time it changes, so keep the terminal where you can see it.",
                   "When the last ball is lost, the terminal says <code>Game over</code>. From then on, the last gate "
                   "holds the ball above the window, out of sight.",
                   "Plain variables work here because the frame loop is not inside a function. The arcade version keeps "
                   "the score in a list, because its update code is a function, and a function cannot change a plain "
                   "variable made outside it without extra work.",
                   "Two names programmers use:",
                   "<ul><li>A number that keeps adding up, like the score, is an <b>accumulator</b>.</li>"
                   "<li>A number that goes up or down by 1 each time, like <code>balls</code>, is a <b>counter</b>.</li></ul>"],
             steps=[
                 dict(line="            score = score + POINTS",
                      q="Each time the ball touches a bumper, the score goes up by <code>POINTS</code>.",
                      blank="            score = score ____ POINTS", right="+",
                      why="The line reads the score, adds <code>POINTS</code> to it, and saves the result as the new score.",
                      wrong=[("-", "The score would go down by 10 each time the ball touched a bumper."),
                             ("*", "The score starts at 0, and 0 times 10 is 0, so the score would stay at 0.")]),
                 dict(line='            print(f"Score: {score}")',
                      q="This line prints the new score in the terminal. The curly brackets hold the value to show.",
                      blank='            print(f"Score: {____}")', right="score",
                      why="<code>score</code> is the variable that holds the score now.",
                      wrong=[("POINTS", "POINTS is 10 all the time, so the terminal would say Score: 10 after every bumper."),
                             ("balls", "That would print the number of balls you have left after the word Score.")]),
                 dict(line="        balls = balls - 1",
                      q="The ball has fallen out through the bottom. You have one ball fewer.",
                      blank="        balls = balls ____ 1", right="-",
                      why="Each lost ball takes 1 away, so after three lost balls <code>balls</code> is 0 and the game is over.",
                      wrong=[("+", "The number of balls would go up each time you lost one, so the game would never end."),
                             ("*", "Multiplying by 1 leaves the number as it is, so you would have 3 balls for ever.")]),
             ]),
    ],
    run=dict(frames=500, shots=[500], wide=360, random=True, keys=[["LEFT", 1, 500], ["RIGHT", 1, 500]],
             terminal=6, captions=["After 500 frames with both arrow keys held, on one run"]),
    sheet=[("Step 1", "The ball bounces off the four bumpers"),
           ("Step 2, no key held", "The ball bounces weakly off a flipper, toward the gap"),
           ("Step 2, arrow key held", "The flipper tips up and sends the ball up the table"),
           ("Step 3", "The terminal shows the score going up by 10 at each bumper, and says Game over after three balls")],
)

PART4 = dict(
    num=4, slug="pygame_part4_pinball", title="Pinball", minutes=55,
    subtitle="A ball with gravity, walls, bumpers, two flippers and a score.",
    file=N + "_pinball.py",
    new=["speed", "gravity", "<code>abs</code>", "touching circles and <code>distance</code>",
         "True or False saved in a variable", "<code>pygame.draw.line</code>"],
    reuse="a list of lists, the update part and the draw part, the arrow keys, a function you write",
    check=dict(minutes=3, title="Two questions about part 3", body="Answer with a neighbour before you pick.",
               questions=[
                   dict(q="The line <code>flake[Y] = flake[Y] + flake[SIZE]</code> runs in every frame. What does the flake do?",
                        right="It moves down",
                        why="y is counted from the top edge, so a bigger y is lower in the window.",
                        wrong=[("It moves up", "Adding makes y bigger, and a bigger y is lower in the window."),
                               ("It gets bigger", "The line changes the flake's y. Its size stays the same.")]),
                   dict(q="What is the value of <code>keys[pygame.K_LEFT]</code>?",
                        right="True while the left arrow key is held down, and False when it is not",
                        why="It says whether the key is down in this frame, so a gate can check it in every frame.",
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
            "A position changes by a speed in every frame. Gravity changes the speed in every frame."),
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
              "The line that makes the list <code>bumpers</code> goes above the frame loop, under the line that makes <code>ball</code>."),
             ("<code>NameError: name 'keys' is not defined</code>",
              "The line <code>keys = pygame.key.get_pressed()</code> goes first in the update part."),
             ("Holding both arrow keys keeps the ball in play for a long time.",
              "That is how this simple flipper works: it is up for as long as the key is held. The random speed across sends the ball somewhere new each time, so it still reaches the bumpers, and it is still lost when it falls through the gap."),
             ("A student asks how <code>distance</code> works.",
              "It is the Pythagorean theorem: the two differences are the short sides of a right triangle and the distance is the long side.")],
        short="Run chunks 1 to 4 on the projector and have every student do step 1 only. Play the finished table from the projector to end the block.",
        files='Starter: <a href="pygame_pinball_starter.py">pygame_pinball_starter.py</a>. After step 1: '
              '<a href="pygame_pinball_bumpers.py">pygame_pinball_bumpers.py</a>. After step 2: '
              '<a href="pygame_pinball_flippers.py">pygame_pinball_flippers.py</a>. Finished: '
              '<a href="pygame_pinball.py">pygame_pinball.py</a>.',
    ),
)
