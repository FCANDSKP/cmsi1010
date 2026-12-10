import pygame
from dataclasses import dataclass

WIDTH, HEIGHT = 800, 600
SKY_COLOR = (0, 0, 40)
SUN_COLOR = (220, 220, 220)
SUN_POSITION = (WIDTH - 50, 50)
SUN_RADIUS = 150
GRASS_COLOR = (0, 128, 0)
GRASS_HEIGHT = 100
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GRASS_RECTANGLE = (0, GRASS_TOP, WIDTH, GRASS_HEIGHT)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien Invasion")
clock = pygame.time.Clock()

@dataclass
class UFO:
    x: int
    y: int
    width: int = 100
    height: int = 30
    color: tuple = (128, 128, 128)
    speed: int = 1


    def draw(self):
        pygame.draw.ellipse(
            screen, self.color, (self.x, self.y, self.width, self.height))
        pygame.draw.ellipse(
            screen, self.color,
            (self.x + self.width//4, self.y-self.height//3, self.width//2, self.height))

    def move(self):
        self.x += self.speed
        if self.x > WIDTH:
            self.x = -self.width

@dataclass
class cloud:
    x: int = 100
    y: int = 100
    width: int = 100
    height: int = 30 
    color: tuple = (255, 255, 255)

    def draw(self):
        pygame.draw.ellipse(
            screen, self.color, (self.x, self.y, self.width, self.height))
        pygame.draw.ellipse(
            screen, self.color,
            (self.x + self.width//3, self.y-self.height//2, self.width//1, self.height))
        pygame.draw.ellipse(
            screen, self.color,
            (self.x + self.width//2, self.y-self.height//1, self.width, self.height))
        

ufos = [
    UFO(x=0, y=50),
    UFO(x=300, y=60, color=(200, 200, 200)),
    UFO(x=600, y=70), 
    UFO(x=200, y=120, speed=2, width=80, height=15),
    UFO(x=400, y=150, color=(160, 160, 160), width=120, speed=0.5),
    UFO(x=600, y=200, speed=1.5),
    UFO(color=(160, 160, 160), x=800, y=250, speed=3.5),
    UFO(color=(90, 90, 90), x=500, y=250, speed=3.5),
    UFO(x=1000, y=400, width=600, height=40, speed=0.25, color=(50, 50, 50)),
    UFO(x=1200, y=300, height=60, speed=1.5)]

clouds = [
    cloud()
]

def draw_scene():
    screen.fill(SKY_COLOR)
    pygame.draw.circle(screen, SUN_COLOR, SUN_POSITION, SUN_RADIUS)
    pygame.draw.rect(screen, GRASS_COLOR, GRASS_RECTANGLE)
    for cloud in clouds:
        cloud.draw()
    for ufo in ufos:
        ufo.draw()
        ufo.move()
    clock.tick(240)
    pygame.display.flip()


draw_scene()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit
    draw_scene()