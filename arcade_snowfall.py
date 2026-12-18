import arcade
import random

WIDTH = 800
HEIGHT = 600
FLAKE_COUNT = 200
WIND = 3

X = 0
Y = 1
SIZE = 2


def on_update(delta_time):
    for flake in flakes:
        flake[Y] = flake[Y] - flake[SIZE]

        if window.keyboard[arcade.key.LEFT]:
            flake[X] = flake[X] - WIND
        if window.keyboard[arcade.key.RIGHT]:
            flake[X] = flake[X] + WIND

        if flake[Y] < 0:
            flake[Y] = HEIGHT
        if flake[X] < 0:
            flake[X] = WIDTH
        if flake[X] > WIDTH:
            flake[X] = 0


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
