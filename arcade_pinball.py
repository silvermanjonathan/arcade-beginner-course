import arcade
import random

WIDTH = 500
HEIGHT = 700
BALL_R = 10
GRAVITY = 0.2
KICK = 8
FLIP = 11
FLIPPER_Y = 60
GAP = 70
POINTS = 10

X = 0
Y = 1
SPEED_X = 2
SPEED_Y = 3
RADIUS = 2
SCORE = 0
BALLS = 1


def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


def new_ball():
    ball[X] = random.randint(100, 400)
    ball[Y] = HEIGHT - 50
    ball[SPEED_X] = random.choice([-3, -2, 2, 3])
    ball[SPEED_Y] = 0


def on_update(delta_time):
    if game[BALLS] == 0:
        return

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
            game[SCORE] = game[SCORE] + POINTS

    on_left = ball[X] < WIDTH / 2 - GAP / 2
    on_right = ball[X] > WIDTH / 2 + GAP / 2
    falling = ball[SPEED_Y] < 0
    at_flipper = falling and ball[Y] < FLIPPER_Y + BALL_R and ball[Y] > FLIPPER_Y - BALL_R

    if at_flipper and on_left:
        ball[SPEED_X] = 2
        ball[SPEED_Y] = 2
    if at_flipper and on_right:
        ball[SPEED_X] = -2
        ball[SPEED_Y] = 2
    if at_flipper and on_left and window.keyboard[arcade.key.LEFT]:
        ball[SPEED_X] = random.randint(1, 4)
        ball[SPEED_Y] = FLIP
    if at_flipper and on_right and window.keyboard[arcade.key.RIGHT]:
        ball[SPEED_X] = -random.randint(1, 4)
        ball[SPEED_Y] = FLIP

    if ball[Y] < -BALL_R:
        game[BALLS] = game[BALLS] - 1
        new_ball()


def on_draw():
    window.clear(arcade.color.MIDNIGHT_BLUE)

    for bumper in bumpers:
        arcade.draw_circle_filled(bumper[X], bumper[Y], bumper[RADIUS], arcade.color.ORANGE)

    left_tip = FLIPPER_Y - 15
    right_tip = FLIPPER_Y - 15
    if window.keyboard[arcade.key.LEFT]:
        left_tip = FLIPPER_Y + 15
    if window.keyboard[arcade.key.RIGHT]:
        right_tip = FLIPPER_Y + 15
    arcade.draw_line(0, FLIPPER_Y, WIDTH / 2 - GAP / 2, left_tip, arcade.color.WHITE, 10)
    arcade.draw_line(WIDTH, FLIPPER_Y, WIDTH / 2 + GAP / 2, right_tip, arcade.color.WHITE, 10)

    arcade.draw_circle_filled(ball[X], ball[Y], BALL_R, arcade.color.SILVER)

    arcade.draw_text(f"Score: {game[SCORE]}", 20, HEIGHT - 40, arcade.color.WHITE, 18)
    arcade.draw_text(f"Balls: {game[BALLS]}", 380, HEIGHT - 40, arcade.color.WHITE, 18)
    if game[BALLS] == 0:
        arcade.draw_text("Game over", 150, 350, arcade.color.WHITE, 30)


ball = [0, 0, 0, 0]
bumpers = [[150, 450, 30], [350, 450, 30], [250, 560, 40], [250, 300, 25]]
game = [0, 3]
new_ball()

window = arcade.open_window(WIDTH, HEIGHT, "Pinball")
window.on_update = on_update
window.on_draw = on_draw
arcade.run()
