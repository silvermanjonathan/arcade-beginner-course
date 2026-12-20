import pygame
import random

WIDTH = 800
HEIGHT = 600
BACKGROUND = (47, 79, 79)
ORANGE = (255, 165, 0)
THING_COUNT = 20

X = 0
Y = 1
SIZE = 2


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My idea")
clock = pygame.time.Clock()

things = []
for i in range(THING_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(10, 30)
    things.append([x, y, size])

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    for thing in things:
        thing[X] = thing[X] + 0

    # draw
    screen.fill(BACKGROUND)
    for thing in things:
        pygame.draw.circle(screen, ORANGE, (thing[X], thing[Y]), thing[SIZE])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
