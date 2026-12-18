import pygame
import random

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
STAR_COUNT = 150
FADE = 3
DIMMEST = 60
BRIGHTEST = 250

X = 0
Y = 1
SIZE = 2
GLOW = 3
CHANGE = 4

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starry night")
clock = pygame.time.Clock()

stars = []
for i in range(STAR_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(1, 3)
    glow = random.randint(DIMMEST, BRIGHTEST)
    change = random.choice([-FADE, FADE])
    stars.append([x, y, size, glow, change])

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    for star in stars:
        star[GLOW] = star[GLOW] + star[CHANGE]

        if star[GLOW] > BRIGHTEST:
            star[CHANGE] = -FADE
        if star[GLOW] < DIMMEST:
            star[CHANGE] = FADE

    # draw
    screen.fill(SKY)
    for star in stars:
        color = (star[GLOW], star[GLOW], star[GLOW])
        pygame.draw.circle(screen, color, (star[X], star[Y]), star[SIZE])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
