print("game starting...")

import pygame
import random
import sys
import time

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Balloon Blast Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (255, 0, 0)
BLUE  = (0, 0, 255)
GREEN = (0, 200, 0)
GOLD  = (255, 215, 0)

# Fonts
font = pygame.font.SysFont("Arial", 28)

# Balloon class
class Balloon:
    def __init__(self, x, y, color, speed, btype):
        self.x = x
        self.y = y
        self.color = color
        self.speed = speed
        self.type = btype
        self.radius = 30

    def move(self):
        self.y -= self.speed

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)

    def is_clicked(self, pos):
        return (self.x - pos[0]) ** 2 + (self.y - pos[1]) ** 2 <= self.radius ** 2

# Game variables
balloons = []
score = 0
lives = 3
level = 1
balloon_speed = 2
spawn_rate = 30
clock = pygame.time.Clock()
game_over = False
timer_duration = 0
start_time = time.time()

# Balloon spawning
def spawn_balloon():
    x = random.randint(50, WIDTH - 50)
    y = HEIGHT + 30
    chance = random.randint(1, 100)
    if chance <= 70:
        return Balloon(x, y, random.choice([RED, BLUE, GREEN]), balloon_speed, "normal")
    elif chance <= 85:
        return Balloon(x, y, GOLD, balloon_speed, "gold")
    else:
        return Balloon(x, y, BLACK, balloon_speed, "black")

# Draw text
def draw_text(text, x, y, color=BLACK):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))

# Main game loop
frame_count = 0
while True:
    screen.fill(WHITE)

    if game_over:
        draw_text("GAME OVER", WIDTH//2 - 80, HEIGHT//2, RED)
        draw_text(f"Final Score: {score}", WIDTH//2 - 100, HEIGHT//2 + 40, BLACK)
        pygame.display.update()
        pygame.time.delay(3000)
        pygame.quit()
        sys.exit()

    # Timer logic
    if level > 1:
        elapsed = int(time.time() - start_time)
        remaining_time = timer_duration - elapsed
        if remaining_time <= 0:
            game_over = True
        draw_text(f"Time: {remaining_time}", 10, 60, BLACK)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = pygame.mouse.get_pos()
            for b in balloons[:]:
                if b.is_clicked(pos):
                    if b.type == "normal":
                        score += 1
                    elif b.type == "gold":
                        score += 5
                    elif b.type == "black":
                        game_over = True
                    balloons.remove(b)

    # Spawn balloons
    frame_count += 1
    if frame_count % spawn_rate == 0:
        balloons.append(spawn_balloon())

    # Update and draw balloons
    for b in balloons[:]:
        b.move()
        if b.y + b.radius < 0:
            balloons.remove(b)
        else:
            b.draw(screen)

    # Leveling system
    if score >= level * 20:  # every 20 points increase level
        level += 1
        balloon_speed += 1
        if spawn_rate > 10:
            spawn_rate -= 2
        timer_duration = 30
        start_time = time.time()

    # Draw HUD
    draw_text(f"Score: {score}", 10, 10, BLACK)
    draw_text(f"Level: {level}", 10, 35, BLACK)

    # Update display
    pygame.display.update()
    clock.tick(60)