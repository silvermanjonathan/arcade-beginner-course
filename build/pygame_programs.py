"""Every pygame program the pages show, as staged sources (see stages.py)."""
from stages import stage

NIGHT = '''
import pygame
import random  #@4

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
MOON = (255, 255, 224)  #@2
HILL = (40, 110, 60)  #@3
NEAR_HILL = (12, 62, 40)  #@3
WHITE = (255, 255, 255)  #@4
WALL = (165, 42, 42)  #@5
ROOF = (101, 67, 33)  #@5
LIT = (255, 255, 0)  #@5
STAR_COUNT = 100  #@4
#@4
X = 0  #@4
Y = 1  #@4

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Night scene")
clock = pygame.time.Clock()
#@4
stars = []  #@4
for i in range(STAR_COUNT):  #@4
    x = random.randint(0, WIDTH)  #@4
    y = random.randint(0, 470)  #@4
    stars.append([x, y])  #@4

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(SKY)
#@4
    for star in stars:  #@4
        pygame.draw.circle(screen, WHITE, (star[X], star[Y]), 2)  #@4
#@2
    pygame.draw.circle(screen, MOON, (650, 120), 50)  #@2
    pygame.draw.circle(screen, HILL, (0, 1000), 640)  #@3
    pygame.draw.circle(screen, NEAR_HILL, (600, 1300), 830)  #@3
#@5
    pygame.draw.rect(screen, WALL, (480, 400, 120, 80))  #@5
    pygame.draw.polygon(screen, ROOF, [(460, 400), (620, 400), (540, 330)])  #@5
    pygame.draw.rect(screen, LIT, (520, 425, 40, 35))  #@5

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''

SOLID = '''
import pygame

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starry night")
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(SKY)

    pygame.draw.circle(screen, (255, 255, 255), (200, 300), 60)
    pygame.draw.circle(screen, (120, 120, 120), (400, 300), 60)
    pygame.draw.circle(screen, (40, 40, 40), (600, 300), 60)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''

# stage 1: one star that only gets dimmer; stage 2: one star that gets dimmer and brighter
ONE_STAR = '''
import pygame

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
FADE = 3  #@2
DIMMEST = 60  #@2
BRIGHTEST = 250  #@2

X = 0
Y = 1
SIZE = 2
GLOW = 3
CHANGE = 4  #@2

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starry night")
clock = pygame.time.Clock()

star = [400, 300, 60, 250]  #@1-1
star = [400, 300, 60, 244, 3]  #@2

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    star[GLOW] = star[GLOW] - 2  #@1-1
    star[GLOW] = star[GLOW] + star[CHANGE]  #@2
#@2
    if star[GLOW] > BRIGHTEST:  #@2
        star[CHANGE] = -FADE  #@2
    if star[GLOW] < DIMMEST:  #@2
        star[CHANGE] = FADE  #@2

    # draw
    screen.fill(SKY)
    color = (star[GLOW], star[GLOW], star[GLOW])
    pygame.draw.circle(screen, color, (star[X], star[Y]), star[SIZE])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''

STARS = '''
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
'''

SNOW = '''
import pygame
import random

WIDTH = 800
HEIGHT = 600
SKY = (25, 25, 112)
WHITE = (255, 255, 255)
FLAKE_COUNT = 200
WIND = 3  #@3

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
    keys = pygame.key.get_pressed()  #@3
    for flake in flakes:
        flake[Y] = flake[Y] + flake[SIZE]
#@3
        if keys[pygame.K_LEFT]:  #@3
            flake[X] = flake[X] - WIND  #@3
        if keys[pygame.K_RIGHT]:  #@3
            flake[X] = flake[X] + WIND  #@3
#@2
        if flake[Y] > HEIGHT:  #@2
            flake[Y] = 0  #@2
        if flake[X] < 0:  #@3
            flake[X] = WIDTH  #@3
        if flake[X] > WIDTH:  #@3
            flake[X] = 0  #@3

    # draw
    screen.fill(SKY)
    for flake in flakes:
        pygame.draw.circle(screen, WHITE, (flake[X], flake[Y]), flake[SIZE])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''

PINBALL = '''
import pygame
import random  #@2

WIDTH = 500
HEIGHT = 700
SKY = (25, 25, 112)
SILVER = (192, 192, 192)
ORANGE = (255, 165, 0)  #@3
WHITE = (255, 255, 255)  #@4
BALL_R = 10
GRAVITY = 0.2
KICK = 8  #@3
FLIP = 11  #@4
FLIPPER_Y = 640  #@4
GAP = 70  #@4
POINTS = 10  #@5

X = 0
Y = 1
SPEED_X = 2
SPEED_Y = 3
RADIUS = 2  #@3
#@3
#@3
def distance(ax, ay, bx, by):  #@3
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5  #@3
#@2
#@2
def new_ball():  #@2
    ball[X] = random.randint(100, 400)  #@2
    ball[Y] = 50  #@2
    ball[SPEED_X] = random.choice([-3, -2, 2, 3])  #@2
    ball[SPEED_Y] = 0  #@2
#@2

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pinball")
clock = pygame.time.Clock()

ball = [250, 50, 2, 0]  #@1-1
ball = [0, 0, 0, 0]  #@2
bumpers = [[150, 250, 30], [350, 250, 30], [250, 140, 40], [250, 400, 25]]  #@3
score = 0  #@5
balls = 3  #@5
new_ball()  #@2

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    keys = pygame.key.get_pressed()  #@4
    ball[SPEED_Y] = ball[SPEED_Y] + GRAVITY
    ball[X] = ball[X] + ball[SPEED_X]
    ball[Y] = ball[Y] + ball[SPEED_Y]
#@2
    if ball[X] < BALL_R:  #@2
        ball[SPEED_X] = abs(ball[SPEED_X])  #@2
    if ball[X] > WIDTH - BALL_R:  #@2
        ball[SPEED_X] = -abs(ball[SPEED_X])  #@2
    if ball[Y] < BALL_R:  #@2
        ball[SPEED_Y] = abs(ball[SPEED_Y])  #@2
#@3
    for bumper in bumpers:  #@3
        gap = distance(ball[X], ball[Y], bumper[X], bumper[Y])  #@3
        if gap < BALL_R + bumper[RADIUS]:  #@3
            ball[SPEED_X] = (ball[X] - bumper[X]) / gap * KICK  #@3
            ball[SPEED_Y] = (ball[Y] - bumper[Y]) / gap * KICK  #@3
            score = score + POINTS  #@5
            print(f"Score: {score}")  #@5
#@4
    on_left = ball[X] < WIDTH / 2 - GAP / 2  #@4
    on_right = ball[X] > WIDTH / 2 + GAP / 2  #@4
    falling = ball[SPEED_Y] > 0  #@4
    at_flipper = falling and ball[Y] > FLIPPER_Y - BALL_R and ball[Y] < FLIPPER_Y + BALL_R  #@4
#@4
    if at_flipper and on_left:  #@4
        ball[SPEED_X] = 2  #@4
        ball[SPEED_Y] = -2  #@4
    if at_flipper and on_right:  #@4
        ball[SPEED_X] = -2  #@4
        ball[SPEED_Y] = -2  #@4
    if at_flipper and on_left and keys[pygame.K_LEFT]:  #@4
        ball[SPEED_X] = random.randint(1, 4)  #@4
        ball[SPEED_Y] = -FLIP  #@4
    if at_flipper and on_right and keys[pygame.K_RIGHT]:  #@4
        ball[SPEED_X] = -random.randint(1, 4)  #@4
        ball[SPEED_Y] = -FLIP  #@4
#@2
    if ball[Y] > HEIGHT + BALL_R:  #@2
        balls = balls - 1  #@5
        print(f"Balls left: {balls}")  #@5
        if balls == 0:  #@5
            print("Game over")  #@5
        new_ball()  #@2
    if balls == 0:  #@5
        ball[Y] = -100  #@5
        ball[SPEED_Y] = 0  #@5

    # draw
    screen.fill(SKY)
#@3
    for bumper in bumpers:  #@3
        pygame.draw.circle(screen, ORANGE, (bumper[X], bumper[Y]), bumper[RADIUS])  #@3
#@4
    left_tip = FLIPPER_Y + 15  #@4
    right_tip = FLIPPER_Y + 15  #@4
    if keys[pygame.K_LEFT]:  #@4
        left_tip = FLIPPER_Y - 15  #@4
    if keys[pygame.K_RIGHT]:  #@4
        right_tip = FLIPPER_Y - 15  #@4
    pygame.draw.line(screen, WHITE, (0, FLIPPER_Y), (WIDTH / 2 - GAP / 2, left_tip), 10)  #@4
    pygame.draw.line(screen, WHITE, (WIDTH, FLIPPER_Y), (WIDTH / 2 + GAP / 2, right_tip), 10)  #@4

    pygame.draw.circle(screen, SILVER, (ball[X], ball[Y]), BALL_R)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
'''
