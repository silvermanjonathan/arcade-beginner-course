import pygame
import random

WIDTH = 500
HEIGHT = 700
SKY = (25, 25, 112)
SILVER = (192, 192, 192)
BALL_R = 10
GRAVITY = 0.2

X = 0
Y = 1
SPEED_X = 2
SPEED_Y = 3


def new_ball():
    ball[X] = random.randint(100, 400)
    ball[Y] = 50
    ball[SPEED_X] = random.choice([-3, -2, 2, 3])
    ball[SPEED_Y] = 0


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pinball")
clock = pygame.time.Clock()

ball = [0, 0, 0, 0]
new_ball()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    ball[SPEED_Y] = ball[SPEED_Y] + GRAVITY
    ball[X] = ball[X] + ball[SPEED_X]
    ball[Y] = ball[Y] + ball[SPEED_Y]

    if ball[X] < BALL_R:
        ball[SPEED_X] = abs(ball[SPEED_X])
    if ball[X] > WIDTH - BALL_R:
        ball[SPEED_X] = -abs(ball[SPEED_X])
    if ball[Y] < BALL_R:
        ball[SPEED_Y] = abs(ball[SPEED_Y])

    if ball[Y] > HEIGHT + BALL_R:
        new_ball()

    # draw
    screen.fill(SKY)

    pygame.draw.circle(screen, SILVER, (ball[X], ball[Y]), BALL_R)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
