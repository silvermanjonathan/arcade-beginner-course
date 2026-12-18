import pygame
import random

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
WHITE = (255, 255, 255)
FLAKE_COUNT = 200
WIND = 3

X = 0
Y = 1
SIZE = 2

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snowfall")
clock = pygame.time.Clock()

flakes = []
for i in range(FLAKE_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(1, 4)
    flakes.append([x, y, size])

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    keys = pygame.key.get_pressed()
    for flake in flakes:
        flake[Y] = flake[Y] + flake[SIZE]

        if keys[pygame.K_LEFT]:
            flake[X] = flake[X] - WIND
        if keys[pygame.K_RIGHT]:
            flake[X] = flake[X] + WIND

        if flake[Y] > HEIGHT:
            flake[Y] = 0
        if flake[X] < 0:
            flake[X] = WIDTH
        if flake[X] > WIDTH:
            flake[X] = 0

    # draw
    screen.fill(SKY)
    for flake in flakes:
        pygame.draw.circle(screen, WHITE, (flake[X], flake[Y]), flake[SIZE])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
