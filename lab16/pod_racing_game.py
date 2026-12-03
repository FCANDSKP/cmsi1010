from dataclasses import dataclass
from typing import Callable
import pygame

WIDTH, HEIGHT = 1024, 600

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pod Racing")
clock = pygame.time.Clock()
FONT = pygame.font.Font(None, 28)

@dataclass
class Pod:
    name: str
    velocity_at: Callable[[float], float]
    def trajectory(self, total_time, dt):
        distance = 0
        points = [(0, 0)]
        t = 0
        while t < total_time:
            step = min(dt, total_time - t)
            v_t = self.velocity_at(t)
            v_t_plus_dt = self.velocity_at(t + step)
            distance += ((v_t + v_t_plus_dt) / 2) * step
            t += step
            points.append((t, distance))
        return points
    def print_trajectories(pods, total_time, dt):
        for pod in pods:
            print(f"Trajectory for {pod.name}:")
            for t, d in pod.trajectory(total_time, dt):
                print(f"  At t={t}s: {d}m")
            print()

racers = [
    Pod("Solid Performer", lambda t: t if t < 20 else 20),
    Pod("Slow Starter", lambda t: 0 if t < 30 else min(25, (t - 30) / 2)),
    Pod("To Infinity and Beyond", lambda t: t * 0.75),
    Pod("Jerky", lambda t: 15 if (t // 10) % 2 == 0 else -5),
]

def draw_scene(elapsed):
    screen.fill((24, 28, 38))
    margin = 60
    track_width = WIDTH - 2 * margin
    race_time = 60
    lane_height = 100
    colors = [(255, 90, 90), (90, 190, 255), (100, 230, 130), (255, 205, 80)]

    for index, (pod, color) in enumerate(zip(racers, colors)):
        y = 90 + index * lane_height
        road_top = y - 30
        road_height = 60
        finish_x = WIDTH - margin

        # Draw a wide road with edge lines and a dashed center marking.
        pygame.draw.rect(screen, (48, 51, 57),
                         (margin, road_top, track_width, road_height))
        pygame.draw.line(screen, (205, 207, 210), (margin, road_top),
                         (finish_x, road_top), 2)
        pygame.draw.line(screen, (205, 207, 210), (margin, road_top + road_height),
                         (finish_x, road_top + road_height), 2)
        dash_width, dash_gap = 18, 14
        dash_x = margin
        while dash_x < finish_x:
            dash_end = min(dash_x + dash_width, finish_x)
            pygame.draw.line(screen, (125, 128, 132), (dash_x, y), (dash_end, y), 2)
            dash_x += dash_width + dash_gap

        # Checkerboard goalpost spans the road at its finish line.
        tile_size = 10
        for row, tile_y in enumerate(range(road_top, road_top + road_height, tile_size)):
            tile_height = min(tile_size, road_top + road_height - tile_y)
            for col in range(2):
                tile_color = (245, 245, 245) if (row + col) % 2 == 0 else (25, 25, 25)
                pygame.draw.rect(screen, tile_color,
                                 (finish_x - tile_size + col * tile_size, tile_y,
                                  tile_size, tile_height))
        result = finish_times[pod.name]
        label_text = (
            f"{pod.name}: incompleted" if finished and result is None
            else f"{pod.name}: {result:.2f}s" if result is not None
            else pod.name
        )
        label = FONT.render(label_text, True, (235, 238, 245))
        screen.blit(label, (margin, y - 52))

        # Integrate only up to the current race time so each pod moves smoothly.
        current_time = min(elapsed, race_time)
        distance = pod.trajectory(current_time, 1)[-1][1]
        progress = max(0.0, min(1.0, distance / 700))
        x = margin + progress * track_width
        pygame.draw.circle(screen, color, (round(x), y), 15)
        pygame.draw.circle(screen, (255, 255, 255), (round(x), y), 15, 2)

race_duration = 60
elapsed = 0.0
paused = False
finished = False
finish_distance = 700
finish_times = {pod.name: None for pod in racers}
instruction_font = pygame.font.Font(None, 24)

def calculate_finish_times():
    for pod in racers:
        points = pod.trajectory(race_duration, 0.01)
        for (previous_time, previous_distance), (time, distance) in zip(points, points[1:]):
            if distance >= finish_distance and distance > previous_distance:
                fraction = (finish_distance - previous_distance) / (distance - previous_distance)
                finish_times[pod.name] = previous_time + fraction * (time - previous_time)
                break

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not finished:
                paused = not paused
            elif event.key == pygame.K_r:
                elapsed, paused, finished = 0.0, False, False
                finish_times = {pod.name: None for pod in racers}

    dt = clock.tick(30) / 1000
    if not paused and not finished:
        elapsed = min(elapsed + dt, race_duration)
        finished = elapsed >= race_duration
        if finished:
            calculate_finish_times()

    draw_scene(elapsed)
    status = "Finished! Press R to race again" if finished else (
        "Paused - Space to resume" if paused else "Space: Pause   R: Restart"
    )
    screen.blit(instruction_font.render(status, True, (235, 238, 245)), (60, 545))
    timer_text = f"Race time: {elapsed:.1f}s / {race_duration:.1f}s"
    screen.blit(instruction_font.render(timer_text, True, (235, 238, 245)), (WIDTH - 200, 545))
    pygame.display.flip()