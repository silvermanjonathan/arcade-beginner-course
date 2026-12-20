import arcade
import random

WIDTH = 800
HEIGHT = 600
THING_COUNT = 20

X = 0
Y = 1
SIZE = 2


def on_update(delta_time):
    for thing in things:
        thing[X] = thing[X] + 0


def on_draw():
    window.clear(arcade.color.DARK_SLATE_GRAY)

    for thing in things:
        arcade.draw_circle_filled(thing[X], thing[Y], thing[SIZE], arcade.color.ORANGE)


things = []
for i in range(THING_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(10, 30)
    things.append([x, y, size])

window = arcade.open_window(WIDTH, HEIGHT, "My idea")
window.on_update = on_update
window.on_draw = on_draw
arcade.run()
