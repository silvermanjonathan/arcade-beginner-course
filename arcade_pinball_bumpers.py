import arcade
import random

WIDTH = 500
HEIGHT = 700
BALL_R = 10
GRAVITY = 0.2
KICK = 8

X = 0
Y = 1
SPEED_X = 2
SPEED_Y = 3
RADIUS = 2


def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


def new_ball():
    ball[X] = random.randint(100, 400)
    ball[Y] = HEIGHT - 50
    ball[SPEED_X] = random.choice([-3, -2, 2, 3])
    ball[SPEED_Y] = 0


def on_update(delta_time):
    ball[SPEED_Y] = ball[SPEED_Y] - GRAVITY
    ball[X] = ball[X] + ball[SPEED_X]
    ball[Y] = ball[Y] + ball[SPEED_Y]

    if ball[X] < BALL_R:
        ball[SPEED_X] = abs(ball[SPEED_X])
    if ball[X] > WIDTH - BALL_R:
        ball[SPEED_X] = -abs(ball[SPEED_X])
    if ball[Y] > HEIGHT - BALL_R:
        ball[SPEED_Y] = -abs(ball[SPEED_Y])

    for bumper in bumpers:
        gap = distance(ball[X], ball[Y], bumper[X], bumper[Y])
        if gap < BALL_R + bumper[RADIUS]:
            ball[SPEED_X] = (ball[X] - bumper[X]) / gap * KICK
            ball[SPEED_Y] = (ball[Y] - bumper[Y]) / gap * KICK

    if ball[Y] < -BALL_R:
        new_ball()


def on_draw():
    window.clear(arcade.color.MIDNIGHT_BLUE)

    for bumper in bumpers:
        arcade.draw_circle_filled(bumper[X], bumper[Y], bumper[RADIUS], arcade.color.ORANGE)

    arcade.draw_circle_filled(ball[X], ball[Y], BALL_R, arcade.color.SILVER)


ball = [0, 0, 0, 0]
bumpers = [[150, 450, 30], [350, 450, 30], [250, 560, 40], [250, 300, 25]]
new_ball()

window = arcade.open_window(WIDTH, HEIGHT, "Pinball")
window.on_update = on_update
window.on_draw = on_draw
arcade.run()
