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
