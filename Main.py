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
        self.image = pygame.transform.scale(pygame.image.load(filename), (widht, height))

    def draw(self):
        mw.blit(self.image, (self.rect.x, self.rect.y))

ball = Picture('ball.png', 100, 100, 50, 50, RED)
platform = Picture('platform.jpg', 200, 200, 100, 30, RED)
x, y = 10,10
x_shift = 25
count = 8
lines = 3
bloks = list()
for i in range(lines):
    for i in range(count):
        blok = Picture('Enemy.webp', x, y, 50, 50, RED)
        x += 60

        bloks.append(blok)
    x =10
    x+= x_shift
    x_shift+= 25
    y += 60
    count -= 1
while True:
    ball.draw()
    platform.draw()
    for blok in bloks:
        blok.draw()

    event = pygame.event.wait()
    if event.type == pygame.QUIT:
        break
    pygame.display.update()
    clock.tick(40)