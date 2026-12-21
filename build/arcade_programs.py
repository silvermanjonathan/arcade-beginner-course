"""Every arcade program the pages show, as staged sources (see stages.py)."""
from stages import stage

NIGHT = '''
import arcade
import random  #@4

WIDTH = 800
HEIGHT = 600
STAR_COUNT = 100  #@4
#@4
X = 0  #@4
Y = 1  #@4


def on_draw():
    window.clear(arcade.color.MIDNIGHT_BLUE)
#@4
    for star in stars:  #@4
        arcade.draw_circle_filled(star[X], star[Y], 2, arcade.color.WHITE)  #@4
#@2
    arcade.draw_circle_filled(650, 480, 50, arcade.color.LIGHT_YELLOW)  #@2
    arcade.draw_circle_filled(200, 100, 180, arcade.color.FOREST_GREEN)  #@3
    arcade.draw_lrbt_rectangle_filled(0, WIDTH, 0, 120, arcade.color.DARK_GREEN)  #@3
#@5
    arcade.draw_lrbt_rectangle_filled(480, 600, 120, 200, arcade.color.BROWN)  #@5
    arcade.draw_triangle_filled(460, 200, 620, 200, 540, 270, arcade.color.DARK_BROWN)  #@5
    arcade.draw_lrbt_rectangle_filled(520, 560, 140, 175, arcade.color.YELLOW)  #@5


stars = []  #@4
for i in range(STAR_COUNT):  #@4
    x = random.randint(0, WIDTH)  #@4
    y = random.randint(130, HEIGHT)  #@4
    stars.append([x, y])  #@4
#@4
window = arcade.open_window(WIDTH, HEIGHT, "Night scene")
window.on_draw = on_draw
arcade.run()
'''

SOLID = '''
import arcade

WIDTH = 800
HEIGHT = 600


def on_draw():
    window.clear(arcade.color.MIDNIGHT_BLUE)

    arcade.draw_circle_filled(200, 300, 60, (255, 255, 255, 255))
    arcade.draw_circle_filled(400, 300, 60, (255, 255, 255, 120))
    arcade.draw_circle_filled(600, 300, 60, (255, 255, 255, 40))


window = arcade.open_window(WIDTH, HEIGHT, "Starry night")
window.on_draw = on_draw
arcade.run()
'''

# stage 1: one star that only gets dimmer; stage 2: one star that gets dimmer and brighter
ONE_STAR = '''
import arcade

WIDTH = 800
HEIGHT = 600
FADE = 3  #@2
DIMMEST = 60  #@2
BRIGHTEST = 250  #@2

X = 0
Y = 1
SIZE = 2
GLOW = 3
CHANGE = 4  #@2


def on_update(delta_time):
    star[GLOW] = star[GLOW] - 2  #@1-1
    star[GLOW] = star[GLOW] + star[CHANGE]  #@2
#@2
    if star[GLOW] > BRIGHTEST:  #@2
        star[CHANGE] = -FADE  #@2
    if star[GLOW] < DIMMEST:  #@2
        star[CHANGE] = FADE  #@2


def on_draw():
    window.clear(arcade.color.MIDNIGHT_BLUE)

    color = (255, 255, 255, star[GLOW])
    arcade.draw_circle_filled(star[X], star[Y], star[SIZE], color)


star = [400, 300, 60, 250]  #@1-1
star = [400, 300, 60, 244, 3]  #@2

window = arcade.open_window(WIDTH, HEIGHT, "Starry night")
window.on_update = on_update
window.on_draw = on_draw
arcade.run()
'''

STARS = '''
import arcade
import random

WIDTH = 800
HEIGHT = 600
STAR_COUNT = 150
FADE = 3
DIMMEST = 60
BRIGHTEST = 250

X = 0
Y = 1
SIZE = 2
GLOW = 3
CHANGE = 4


def on_update(delta_time):
    for star in stars:
        star[GLOW] = star[GLOW] + star[CHANGE]

        if star[GLOW] > BRIGHTEST:
            star[CHANGE] = -FADE
        if star[GLOW] < DIMMEST:
            star[CHANGE] = FADE


def on_draw():
    window.clear(arcade.color.MIDNIGHT_BLUE)

    for star in stars:
        color = (255, 255, 255, star[GLOW])
        arcade.draw_circle_filled(star[X], star[Y], star[SIZE], color)


stars = []
for i in range(STAR_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(1, 3)
    glow = random.randint(DIMMEST, BRIGHTEST)
    change = random.choice([-FADE, FADE])
    stars.append([x, y, size, glow, change])

window = arcade.open_window(WIDTH, HEIGHT, "Starry night")
window.on_update = on_update
window.on_draw = on_draw
arcade.run()
'''

SNOW = '''
import arcade
import random

WIDTH = 800
HEIGHT = 600
FLAKE_COUNT = 200
WIND = 3  #@3

X = 0
Y = 1
SIZE = 2


def on_update(delta_time):
    for flake in flakes:
        flake[Y] = flake[Y] - flake[SIZE]
#@3
        if window.keyboard[arcade.key.LEFT]:  #@3
            flake[X] = flake[X] - WIND  #@3
        if window.keyboard[arcade.key.RIGHT]:  #@3
            flake[X] = flake[X] + WIND  #@3
#@2
        if flake[Y] < 0:  #@2
            flake[Y] = HEIGHT  #@2
        if flake[X] < 0:  #@3
            flake[X] = WIDTH  #@3
        if flake[X] > WIDTH:  #@3
            flake[X] = 0  #@3


def on_draw():
    window.clear(arcade.color.MIDNIGHT_BLUE)

    for flake in flakes:
        arcade.draw_circle_filled(flake[X], flake[Y], flake[SIZE], arcade.color.WHITE)


flakes = []
for i in range(FLAKE_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(1, 4)
    flakes.append([x, y, size])

window = arcade.open_window(WIDTH, HEIGHT, "Snowfall")
window.on_update = on_update
window.on_draw = on_draw
arcade.run()
'''

PINBALL = '''
import arcade
import random  #@2

WIDTH = 500
HEIGHT = 700
BALL_R = 10
GRAVITY = 0.2
KICK = 8  #@3
FLIP = 11  #@4
FLIPPER_Y = 60  #@4
GAP = 70  #@4
POINTS = 10  #@5

X = 0
Y = 1
SPEED_X = 2
SPEED_Y = 3
RADIUS = 2  #@3
SCORE = 0  #@5
BALLS = 1  #@5
#@3
#@3
def distance(ax, ay, bx, by):  #@3
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5  #@3
#@2
#@2
def new_ball():  #@2
    ball[X] = random.randint(100, 400)  #@2
    ball[Y] = HEIGHT - 50  #@2
    ball[SPEED_X] = random.choice([-3, -2, 2, 3])  #@2
    ball[SPEED_Y] = 0  #@2


def on_update(delta_time):
    if game[BALLS] == 0:  #@5
        return  #@5
#@5
    ball[SPEED_Y] = ball[SPEED_Y] - GRAVITY
    ball[X] = ball[X] + ball[SPEED_X]
    ball[Y] = ball[Y] + ball[SPEED_Y]
#@2
    if ball[X] < BALL_R:  #@2
        ball[SPEED_X] = abs(ball[SPEED_X])  #@2
    if ball[X] > WIDTH - BALL_R:  #@2
        ball[SPEED_X] = -abs(ball[SPEED_X])  #@2
    if ball[Y] > HEIGHT - BALL_R:  #@2
        ball[SPEED_Y] = -abs(ball[SPEED_Y])  #@2
#@3
    for bumper in bumpers:  #@3
        gap = distance(ball[X], ball[Y], bumper[X], bumper[Y])  #@3
        if gap < BALL_R + bumper[RADIUS]:  #@3
            ball[SPEED_X] = (ball[X] - bumper[X]) / gap * KICK  #@3
            ball[SPEED_Y] = (ball[Y] - bumper[Y]) / gap * KICK  #@3
            game[SCORE] = game[SCORE] + POINTS  #@5
#@4
    on_left = ball[X] < WIDTH / 2 - GAP / 2  #@4
    on_right = ball[X] > WIDTH / 2 + GAP / 2  #@4
    falling = ball[SPEED_Y] < 0  #@4
    at_flipper = falling and ball[Y] < FLIPPER_Y + BALL_R and ball[Y] > FLIPPER_Y - BALL_R  #@4
#@4
    if at_flipper and on_left:  #@4
        ball[SPEED_X] = 2  #@4
        ball[SPEED_Y] = 2  #@4
    if at_flipper and on_right:  #@4
        ball[SPEED_X] = -2  #@4
        ball[SPEED_Y] = 2  #@4
    if at_flipper and on_left and window.keyboard[arcade.key.LEFT]:  #@4
        ball[SPEED_X] = random.randint(1, 4)  #@4
        ball[SPEED_Y] = FLIP  #@4
    if at_flipper and on_right and window.keyboard[arcade.key.RIGHT]:  #@4
        ball[SPEED_X] = -random.randint(1, 4)  #@4
        ball[SPEED_Y] = FLIP  #@4
#@2
    if ball[Y] < -BALL_R:  #@2
        game[BALLS] = game[BALLS] - 1  #@5
        new_ball()  #@2


def on_draw():
    window.clear(arcade.color.MIDNIGHT_BLUE)
#@3
    for bumper in bumpers:  #@3
        arcade.draw_circle_filled(bumper[X], bumper[Y], bumper[RADIUS], arcade.color.ORANGE)  #@3
#@4
    left_tip = FLIPPER_Y - 15  #@4
    right_tip = FLIPPER_Y - 15  #@4
    if window.keyboard[arcade.key.LEFT]:  #@4
        left_tip = FLIPPER_Y + 15  #@4
    if window.keyboard[arcade.key.RIGHT]:  #@4
        right_tip = FLIPPER_Y + 15  #@4
    arcade.draw_line(0, FLIPPER_Y, WIDTH / 2 - GAP / 2, left_tip, arcade.color.WHITE, 10)  #@4
    arcade.draw_line(WIDTH, FLIPPER_Y, WIDTH / 2 + GAP / 2, right_tip, arcade.color.WHITE, 10)  #@4

    arcade.draw_circle_filled(ball[X], ball[Y], BALL_R, arcade.color.SILVER)
#@5
    arcade.draw_text(f"Score: {game[SCORE]}", 20, HEIGHT - 40, arcade.color.WHITE, 18)  #@5
    arcade.draw_text(f"Balls: {game[BALLS]}", 380, HEIGHT - 40, arcade.color.WHITE, 18)  #@5
    if game[BALLS] == 0:  #@5
        arcade.draw_text("Game over", 150, 350, arcade.color.WHITE, 30)  #@5


ball = [250, 650, 2, 0]  #@1-1
ball = [0, 0, 0, 0]  #@2
bumpers = [[150, 450, 30], [350, 450, 30], [250, 560, 40], [250, 300, 25]]  #@3
game = [0, 3]  #@5
new_ball()  #@2

window = arcade.open_window(WIDTH, HEIGHT, "Pinball")
window.on_update = on_update
window.on_draw = on_draw
arcade.run()
'''
