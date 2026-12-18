import arcade
import random

WIDTH = 800
HEIGHT = 600
STAR_COUNT = 100

X = 0
Y = 1


def on_draw():
    window.clear(arcade.color.MIDNIGHT_BLUE)

    for star in stars:
        arcade.draw_circle_filled(star[X], star[Y], 2, arcade.color.WHITE)

    arcade.draw_circle_filled(650, 480, 50, arcade.color.LIGHT_YELLOW)
    arcade.draw_circle_filled(200, 100, 180, arcade.color.FOREST_GREEN)
    arcade.draw_lrbt_rectangle_filled(0, WIDTH, 0, 120, arcade.color.DARK_GREEN)

    arcade.draw_lrbt_rectangle_filled(480, 600, 120, 200, arcade.color.BROWN)
    arcade.draw_triangle_filled(460, 200, 620, 200, 540, 270, arcade.color.DARK_BROWN)
    arcade.draw_lrbt_rectangle_filled(520, 560, 140, 175, arcade.color.YELLOW)


stars = []
for i in range(STAR_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(130, HEIGHT)
    stars.append([x, y])

window = arcade.open_window(WIDTH, HEIGHT, "Night scene")
window.on_draw = on_draw
arcade.run()
