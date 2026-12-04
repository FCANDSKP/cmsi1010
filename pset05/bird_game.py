import random
from dataclasses import dataclass
from pathlib import Path

import pygame

WIDTH, HEIGHT = 1024, 600
GROUND_HEIGHT = 45
FIRE_PILLAR_COLOR = (255, 85, 0)
FIRE_PILLAR_DARK = (255, 255, 0)
SLIME_COLOR = (80, 0, 0)
SLIME_EDGE = (100, 0, 0)
SLIME_X = WIDTH // 3
SLIME_SIZE = 18
FIRE_PILLAR_WIDTH = 82
FIRE_PILLAR_GAP = 180
MOVING_FIRE_PILLAR_GAP = 220
FIRE_PILLAR_SPACING = 300
FIRE_PILLAR_SPEED = 210
GRAVITY = 1450
FLAP_VELOCITY = -460
PROJECTILE_SPEED = 520
PROJECTILE_COOLDOWN = 8.0

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
projectile_image = pygame.image.load(
    str(Path(__file__).resolve().with_name("Mario_Fireball.png"))
).convert_alpha()
projectile_image = pygame.transform.smoothscale(projectile_image, (18, 10))
pygame.display.set_caption("WE ARE IN HELL. YES!")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 60)
small_font = pygame.font.Font(None, 30)
background_image = pygame.image.load(
    str(Path(__file__).resolve().with_name("Terraria_Hell.png"))
).convert()
background_image = pygame.transform.smoothscale(background_image, (WIDTH, HEIGHT))


@dataclass
class FirePillar:
    x: float
    gap_y: int
    scored: bool = False
    vertical_speed: float = 0.0
    gap_size: int = FIRE_PILLAR_GAP
    top_destroyed: bool = False
    bottom_destroyed: bool = False

    def update(self, dt):
        if self.vertical_speed == 0:
            return
        self.gap_y += self.vertical_speed * dt
        min_gap_y = self.gap_size // 2 + 20
        max_gap_y = HEIGHT - GROUND_HEIGHT - self.gap_size // 2 - 20
        if self.gap_y < min_gap_y:
            self.gap_y = min_gap_y
            self.vertical_speed = abs(self.vertical_speed)
        elif self.gap_y > max_gap_y:
            self.gap_y = max_gap_y
            self.vertical_speed = -abs(self.vertical_speed)

    def rectangles(self):
        gap_top = self.gap_y - self.gap_size // 2
        gap_bottom = self.gap_y + self.gap_size // 2
        return (
            pygame.Rect(round(self.x), 0, FIRE_PILLAR_WIDTH, gap_top)
            if not self.top_destroyed else pygame.Rect(0, 0, 0, 0),
            pygame.Rect(round(self.x), gap_bottom, FIRE_PILLAR_WIDTH,
                        HEIGHT - GROUND_HEIGHT - gap_bottom)
            if not self.bottom_destroyed else pygame.Rect(0, 0, 0, 0),
        )

    def draw(self):
        top, bottom = self.rectangles()
        for rect in (top, bottom):
            pygame.draw.rect(screen, FIRE_PILLAR_COLOR, rect)
            inner = rect.inflate(-16, -16)
            pygame.draw.rect(screen, FIRE_PILLAR_DARK, inner)


def new_game():
    fire_pillars = [
        FirePillar(WIDTH + 100 + i * FIRE_PILLAR_SPACING,
                   random.randint(150, HEIGHT - GROUND_HEIGHT - 150),
                   vertical_speed=60 if i % 2 == 0 else 0,
                   gap_size=MOVING_FIRE_PILLAR_GAP if i % 2 == 0
                   else FIRE_PILLAR_GAP)
        for i in range(3)
    ]
    return HEIGHT / 2, 0.0, fire_pillars, 0, False


def draw_slime(y, velocity, game_over=False):
    body = pygame.Rect(SLIME_X - SLIME_SIZE, round(y) - SLIME_SIZE,
                       SLIME_SIZE * 2, SLIME_SIZE * 2)

    if game_over:
        # Bright red slime after a collision or ground hit
        pygame.draw.ellipse(screen, (255, 0, 0), body.inflate(4, 4))
        pygame.draw.ellipse(screen, (255, 40, 40), body)
    else:
        # Orange slime body
        pygame.draw.ellipse(screen, (210, 90, 20), body.inflate(4, 4))
        pygame.draw.ellipse(screen, (255, 145, 35), body)

    # Wing tucked or spread based on the slime's velocity
    wing_lift = round(max(-5, min(6, velocity * 0.012)))
    wing_color = (255, 80, 80) if game_over else (255, 190, 80)
    pygame.draw.polygon(screen, wing_color, (
        (SLIME_X - SLIME_SIZE + 4, round(y) - 4),
        (SLIME_X - SLIME_SIZE - 12, round(y) - 12 - wing_lift),
        (SLIME_X - SLIME_SIZE - 2, round(y) + 8),
    ))


def draw_scene(y, velocity, fire_pillars, score, game_over, projectiles,
               cooldown_progress):
    screen.blit(background_image, (0, 0))
    for fire_pillar in fire_pillars:
        fire_pillar.draw()
    pygame.draw.rect(screen, (100, 25, 25),
                     (0, HEIGHT - GROUND_HEIGHT, WIDTH, GROUND_HEIGHT))
    pygame.draw.line(screen, (139, 0, 0), (0, HEIGHT - GROUND_HEIGHT),
                     (WIDTH, HEIGHT - GROUND_HEIGHT), 4)
    draw_slime(y, velocity, game_over)
    score_surface = font.render(str(score), True, (255, 255, 255))
    screen.blit(score_surface, score_surface.get_rect(midtop=(WIDTH // 2, 24)))
    bar_rect = pygame.Rect(20, HEIGHT - GROUND_HEIGHT - 24, 150, 12)
    pygame.draw.rect(screen, (35, 35, 35), bar_rect)
    pygame.draw.rect(screen, (255, 0, 0),
                     (bar_rect.x, bar_rect.y,
                      round(bar_rect.width * cooldown_progress), bar_rect.height))
    pygame.draw.rect(screen, (255, 255, 255), bar_rect, 2)
    screen.blit(small_font.render("Shoot (E)", True, (255, 255, 255)),
                (bar_rect.x, bar_rect.y - 27))
    for projectile in projectiles:
        screen.blit(projectile_image, projectile)
    if game_over:
        title = font.render("Game Over", True, (255, 255, 255))
        hint = small_font.render("Press Space or click to play again", True,
                                 (255, 255, 255))
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
        screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 22)))
    pygame.display.flip()


y, velocity, fire_pillars, score, game_over = new_game()
started = False
running = True
projectiles = []
projectile_cooldown = 0.0

while running:
    dt = min(clock.tick(60) / 1000, 0.05)
    flap = False
    shoot = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key in (pygame.K_SPACE, pygame.K_UP):
            flap = True
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_e:
            shoot = True
        elif event.type == pygame.MOUSEBUTTONDOWN:
            flap = True

    if game_over and flap:
        y, velocity, fire_pillars, score, game_over = new_game()
        started = True
        velocity = FLAP_VELOCITY
        projectiles.clear()
        projectile_cooldown = 0.0
    elif flap and not game_over:
        started = True
        velocity = FLAP_VELOCITY

    projectile_cooldown = max(0.0, projectile_cooldown - dt)
    if shoot and started and not game_over and projectile_cooldown == 0.0:
        projectiles.append(pygame.Rect(SLIME_X + SLIME_SIZE, round(y) - 5, 18, 10))
        projectile_cooldown = PROJECTILE_COOLDOWN

    if started and not game_over:
        velocity += GRAVITY * dt
        y += velocity * dt
        for fire_pillar in fire_pillars:
            fire_pillar.x -= FIRE_PILLAR_SPEED * dt
            fire_pillar.update(dt)
            if not fire_pillar.scored and fire_pillar.x + FIRE_PILLAR_WIDTH < SLIME_X:
                fire_pillar.scored = True
                score += 1
        if fire_pillars[-1].x < WIDTH - FIRE_PILLAR_SPACING:
            fire_pillars.append(FirePillar(
                fire_pillars[-1].x + FIRE_PILLAR_SPACING,
                random.randint(150, HEIGHT - GROUND_HEIGHT - 150),
                vertical_speed=60 if score % 2 == 0 else 0,
                gap_size=MOVING_FIRE_PILLAR_GAP if score % 2 == 0
                else FIRE_PILLAR_GAP,
            ))
        fire_pillars = [fire_pillar for fire_pillar in fire_pillars
                        if fire_pillar.x + FIRE_PILLAR_WIDTH + 10 > 0]

        for projectile in projectiles:
            projectile.x += round(PROJECTILE_SPEED * dt)
        projectiles = [projectile for projectile in projectiles
                       if projectile.left < WIDTH]
        for projectile in projectiles[:]:
            target = next(((pillar, rect) for pillar in fire_pillars
                           for rect in pillar.rectangles()
                           if projectile.colliderect(rect)), None)
            if target is not None:
                pillar, _ = target
                top, bottom = pillar.rectangles()
                if projectile.colliderect(top):
                    pillar.top_destroyed = True
                elif projectile.colliderect(bottom):
                    pillar.bottom_destroyed = True
                projectiles.remove(projectile)

        slime_rect = pygame.Rect(SLIME_X - SLIME_SIZE + 3, round(y) - SLIME_SIZE + 3,
                                 (SLIME_SIZE - 3) * 2, (SLIME_SIZE - 3) * 2)
        hit_fire_pillar = any(slime_rect.colliderect(rect)
                              for fire_pillar in fire_pillars
                              for rect in fire_pillar.rectangles())
        if (y - SLIME_SIZE <= 0 or y + SLIME_SIZE >= HEIGHT - GROUND_HEIGHT
                or hit_fire_pillar):
            game_over = True

    draw_scene(y, velocity, fire_pillars, score, game_over, projectiles,
               1.0 - projectile_cooldown / PROJECTILE_COOLDOWN)

pygame.quit()