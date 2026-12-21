import pygame
import random

WIDTH = 500
HEIGHT = 700
SKY = (25, 25, 112)
SILVER = (192, 192, 192)
ORANGE = (255, 165, 0)
WHITE = (255, 255, 255)
BALL_R = 10
GRAVITY = 0.2
KICK = 8
FLIP = 11
FLIPPER_Y = 640
GAP = 70
POINTS = 10

X = 0
Y = 1
SPEED_X = 2
SPEED_Y = 3
RADIUS = 2


def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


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
bumpers = [[150, 250, 30], [350, 250, 30], [250, 140, 40], [250, 400, 25]]
score = 0
balls = 3
new_ball()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    keys = pygame.key.get_pressed()
    ball[SPEED_Y] = ball[SPEED_Y] + GRAVITY
    ball[X] = ball[X] + ball[SPEED_X]
    ball[Y] = ball[Y] + ball[SPEED_Y]

    if ball[X] < BALL_R:
        ball[SPEED_X] = abs(ball[SPEED_X])
    if ball[X] > WIDTH - BALL_R:
        ball[SPEED_X] = -abs(ball[SPEED_X])
    if ball[Y] < BALL_R:
        ball[SPEED_Y] = abs(ball[SPEED_Y])

    for bumper in bumpers:
        gap = distance(ball[X], ball[Y], bumper[X], bumper[Y])
        if gap < BALL_R + bumper[RADIUS]:
            ball[SPEED_X] = (ball[X] - bumper[X]) / gap * KICK
            ball[SPEED_Y] = (ball[Y] - bumper[Y]) / gap * KICK
            score = score + POINTS
            print(f"Score: {score}")

    on_left = ball[X] < WIDTH / 2 - GAP / 2
    on_right = ball[X] > WIDTH / 2 + GAP / 2
    falling = ball[SPEED_Y] > 0
    at_flipper = falling and ball[Y] > FLIPPER_Y - BALL_R and ball[Y] < FLIPPER_Y + BALL_R

    if at_flipper and on_left:
        ball[SPEED_X] = 2
        ball[SPEED_Y] = -2
    if at_flipper and on_right:
        ball[SPEED_X] = -2
        ball[SPEED_Y] = -2
    if at_flipper and on_left and keys[pygame.K_LEFT]:
        ball[SPEED_X] = random.randint(1, 4)
        ball[SPEED_Y] = -FLIP
    if at_flipper and on_right and keys[pygame.K_RIGHT]:
        ball[SPEED_X] = -random.randint(1, 4)
        ball[SPEED_Y] = -FLIP

    if ball[Y] > HEIGHT + BALL_R:
        balls = balls - 1
        print(f"Balls left: {balls}")
        if balls == 0:
            print("Game over")
        new_ball()
    if balls == 0:
        ball[Y] = -100
        ball[SPEED_Y] = 0

    # draw
    screen.fill(SKY)

    for bumper in bumpers:
        pygame.draw.circle(screen, ORANGE, (bumper[X], bumper[Y]), bumper[RADIUS])

    left_tip = FLIPPER_Y + 15
    right_tip = FLIPPER_Y + 15
    if keys[pygame.K_LEFT]:
        left_tip = FLIPPER_Y - 15
    if keys[pygame.K_RIGHT]:
        right_tip = FLIPPER_Y - 15
    pygame.draw.line(screen, WHITE, (0, FLIPPER_Y), (WIDTH / 2 - GAP / 2, left_tip), 10)
    pygame.draw.line(screen, WHITE, (WIDTH, FLIPPER_Y), (WIDTH / 2 + GAP / 2, right_tip), 10)

    pygame.draw.circle(screen, SILVER, (ball[X], ball[Y]), BALL_R)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
