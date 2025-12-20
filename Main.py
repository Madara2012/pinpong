import pygame
mw = pygame.display.set_mode(
    (500, 500)
)
BLUE = (100, 100, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
clock = pygame.time.Clock()
mw.fill(BLUE)

class Area():
    def __init__(self, x, y, widh, height, color):
        self.rect = pygame. Rect(x, y, widh, height)
        self.color = color
    def set_color(self, new_color):
        self.color = new_color
    def fill(self):
        pygame.draw.rect(mw, self.color, self.rect)
    def outline(self, frame_color, thickeness):
        pygame.draw.rect(mw, frame_color, self.rect, thickeness)

class Picture(Area):
    def __init__(self, filename, x, y, widht, height, color):
        Area.__init__(self, x, y, widht, height, color)
        self.image = pygame.transform.scale(pygame.image.load(filename), (widht -10, height -10))

    def draw(self):
        self.fill()
        mw.blit(self.image, (self.rect.x +5, self.rect.y +5))

ball = Picture('ball.png', 100, 300, 50, 50, BLUE)
platform = Picture('platform.jpg', 200, 400, 100, 30, BLUE)
x, y = 10,10
x_shift = 25
count = 8
lines = 3
bloks = list()
for i in range(lines):
    for i in range(count):
        blok = Picture('Enemy.webp', x, y, 50, 50, BLUE)
        x += 60

        bloks.append(blok)
    x =10
    x+= x_shift
    x_shift+= 25
    y += 60
    count -= 1
moveright = False
moveleft = False
fastx = 5
fasty = -5
while True:
    ball.draw()
    platform.draw()
    for blok in bloks:
        blok.draw()
        if ball.rect.colliderect(blok.rect):
            fasty *= -1
            bloks.remove(blok)
            blok.fill()


    event = pygame.event.wait()
    if event.type == pygame.QUIT:
        break
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RIGHT:
            moveright = True
        if event.key == pygame.K_LEFT:
            moveleft = True
    if event.type == pygame.KEYUP:
        if event.key == pygame.K_RIGHT:
            moveright = False
        if event.key == pygame.K_LEFT:
            moveleft = False
    if moveright:
        platform.rect.x += 5
    if moveleft:
        platform.rect.x -= 5
    ball.rect.x += fastx
    ball.rect.y += fasty
    if ball.rect.x <0 or ball.rect.x >500:
        fastx *= -1
    if ball.rect.y <0:
        fasty *= -1
    if ball.rect.colliderect(platform.rect):
        fasty *= -1
    pygame.display.update()
    clock.tick(40)