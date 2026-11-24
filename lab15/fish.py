# If you find the time add to this code so that many fish follow the player, and they change color depending on their position. 

import pygame
from dataclasses import dataclass
import math

pygame.init()
WIDTH, HEIGHT = 1024, 768
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("fish")
clock = pygame.time.Clock()

@dataclass
class Agent:
    x: int
    y: int
    radius: int
    speed: int
    color: tuple

    def draw(self):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)

    def move_towards(self, target):
        dx = target[0] - self.x
        dy = target[1] - self.y
        distance = math.hypot(dx, dy)
        if distance > 3.0:
            # Allow three pixels of leeway to avoid jittering
            self.x += (dx / distance) * self.speed
            self.y += (dy / distance) * self.speed

@dataclass
class Player(Agent):
    x: int = WIDTH // 2
    y: int = HEIGHT // 2
    radius: int = 20
    speed: int = 5
    color: tuple = (200, 200, 255)

    def teleport(self, pos):
        self.x, self.y = pos

@dataclass
class Fish(Agent):
    radius: int = 20
    speed: int = 2
    color: tuple = (80, 255, 0)

player = Player()
Fishes = [
    Fish(x=20, y=20, speed=1.8),
    Fish(x=WIDTH-20, y=20),
    Fish(x=20, y=HEIGHT-20, speed=2.5),
    Fish(x=WIDTH-20, y=HEIGHT-20, speed=0.9)]

def draw_scene():
    player.move_towards(pygame.mouse.get_pos())
    for Fish in Fishes:
        Fish.move_towards((player.x, player.y))
    screen.fill((0, 0, 0))          # paint the whole background
    player.draw()                   # paint the things in the scene (players & zombies)
    for Fish in Fishes:
        Fish.draw()
    clock.tick(60)                  # slow down to 60 fps
    pygame.display.flip()           # MAKE IT VISIBLE

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
    clock.tick(60)
    draw_scene()