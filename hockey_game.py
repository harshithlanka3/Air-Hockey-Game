import math
import random
from pathlib import Path

import pygame

ASSETS = Path(__file__).resolve().parent
pygame.init()
screen = pygame.display.set_mode((1080,630))

background = pygame.image.load(ASSETS / "field_newst.jpg")

pygame.display.set_caption("Air Hockey")
icon = pygame.image.load(ASSETS / "air-hockey.png")
pygame.display.set_icon(icon)

clock = pygame.time.Clock()
pygame.display.flip()
font = pygame.font.Font(None, 44)


class striker(object):
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius
        #self.speed = 0
        #self.angle = 0

    def draw(self, screen):
        pygame.draw.circle(screen, (237, 66, 78), (self.x, self.y), self.radius)
        pygame.draw.circle(screen, (156, 0, 26), (self.x, self.y), self.radius - (self.radius / 2))

    def move(self):
        self.x += math.sin(self.angle) * self.speed
        self.y += math.cos(self.angle) * self.speed

    def bounce(self):
        if self.x > 1004 - self.radius:
            self.x = 2 * (1004 - self.radius) - self.x
            self.angle = - self.angle
        elif self.x < 112 - self.radius :
            self.x = 2 * (112-self.radius) - self.x
            self.angle = - self.angle
        if self.y > 578 - self.radius:
            self.y = 2 * (578 - self.radius) - self.y
            self.angle = math.pi - self.angle
        elif self.y < 93 - self.radius:
            self.y = 2 * (93-self.radius) - self.y
            self.angle = math.pi - self.angle

def collide(p1, p2):
    dx = p1.x - p2.x
    dy = p1.y - p2.y
    dist = math.hypot(dx, dy)
    if dist < p1.radius + p2.radius:
        tangent = math.atan2(dy, dx)
        angle = 0.5 * math.pi + tangent
        angle1 = 2 * tangent - p1.angle
        speed1 = p1.speed
        (p1.angle, p1.speed) = (angle1, speed1)

        p1.x += math.sin(angle)
        p1.y -= math.cos(angle)



class ball(object):
    def __init__(self, x, y, radius, color):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color

    def draw(self, screen):
        pygame.draw.circle(screen, (0,0,0), (self.x,self.y), self.radius)
        pygame.draw.circle(screen, self.color, (self.x,self.y), self.radius-5)

    def move(self):
        self.x += math.sin(self.angle) * self.speed
        self.y -= math.cos(self.angle) * self.speed

    def bounce(self):
        if self.x > 1004 - self.radius:
            self.x = 2 * (1004 - self.radius) - self.x
            self.angle = - self.angle
        elif self.x < 112 - self.radius :
            self.x = 2 * (112-self.radius) - self.x
            self.angle = - self.angle
        if self.y > 578 - self.radius:
            self.y = 2 * (578 - self.radius) - self.y
            self.angle = math.pi - self.angle
        elif self.y < 93 - self.radius:
            self.y = 2 * (93-self.radius) - self.y
            self.angle = math.pi - self.angle


puck = ball(540, 308, 20, (59,61,64))

puck.speed = 2.1
puck.angle = random.choice([0,math.pi])

clicked = False

#Computer
compdraw = striker(120, 315, 36)
compdraw.speed = 2
compdraw.angle = math.atan2(compdraw.y-puck.y,puck.x-compdraw.x)
#math.atan((compdraw.x-puck.x)/(compdraw.y-puck.y))

p1_score = 0
opponent_score = 0

paused = False
pygame.mouse.set_visible(False)
running = True
while running:
    clock.tick(120)

    screen.fill((0,0,0))
    screen.blit(background,(0,0))

    mx, my = pygame.mouse.get_pos()

    mx = min(968, max(576, mx))
    my = min(542, max(93, my))
    p1draw = striker(mx, my, 36)

    score = font.render(f'{opponent_score} : {p1_score}', True, (215, 0, 64))

    if compdraw.y < 93:
        compdraw.y = 93
    if compdraw.y > 578 - compdraw.radius:
        compdraw.y = 578 - compdraw.radius
    if compdraw.x < 112:
        compdraw.x = 112
    if compdraw.x > 540 - compdraw.radius:
        compdraw.x = 540 - p1draw.radius

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                print("You quit!")
                running = False
            if event.key == pygame.K_p:
                paused = True
            if event.key == pygame.K_u:
                paused = False

    if not running:
        break
    if paused:
        continue

    if puck.x <= 93 and 270 <= puck.y <= 410 :
        p1_score += 1
        puck.x = 540
        puck.y = 308
        compdraw.x = 120
        compdraw.y = 315
        puck.angle = random.choice([0,math.pi])

    if puck.x >= 983 and 270 <= puck.y<= 410 :
        opponent_score += 1
        puck.x = 540
        puck.y = 308
        compdraw.x = 120
        compdraw.y = 315
        puck.angle = random.choice([0,math.pi])

    p1_ball = math.dist((mx, my),[puck.x,puck.y])
    cp_ball = math.dist((compdraw.x,compdraw.y),[puck.x,puck.y])

    if cp_ball <= p1_ball and puck.x < 540:
        compdraw.speed = 2.25
        compdraw.angle = math.atan2(compdraw.y-puck.y,puck.x-compdraw.x)
    if puck.x < 540:
        compdraw.speed = 1
    elif puck.x >= 540:
        compdraw.speed = 1.5
        compdraw.angle = math.atan2(compdraw.y-random.randrange(300,390),random.randrange(99,150)-compdraw.x)

    compdraw.move()
    puck.move()
    puck.bounce()
    collide(puck,compdraw)
    collide(puck,p1draw)
    puck.draw(screen)
    p1draw.draw(screen)
    compdraw.draw(screen)
    screen.blit(score,(520,4))
    pygame.display.update() # make all the changes at the end of each iteration

    if p1_score == 3 or opponent_score == 3:
        message = "Congratulations! You win." if p1_score == 3 else "Too bad. Better luck next time."
        end_text = font.render(message, True, (215, 0, 64))
        screen.blit(end_text, end_text.get_rect(center=screen.get_rect().center))
        pygame.display.flip()
        pygame.time.wait(1600)
        running = False

pygame.quit()
