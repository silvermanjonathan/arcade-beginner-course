import arcade
import random

WIDTH = 500
HEIGHT = 700
BALL_R = 10
GRAVITY = 0.2

X = 0
Y = 1
SPEED_X = 2
SPEED_Y = 3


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

    if ball[Y] < -BALL_R:
        new_ball()


def on_draw():
    window.clear(arcade.color.MIDNIGHT_BLUE)

    arcade.draw_circle_filled(ball[X], ball[Y], BALL_R, arcade.color.SILVER)


ball = [0, 0, 0, 0]
new_ball()

window = arcade.open_window(WIDTH, HEIGHT, "Pinball")
window.on_update = on_update
window.on_draw = on_draw
arcade.run()
