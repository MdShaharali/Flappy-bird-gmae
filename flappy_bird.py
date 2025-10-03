import pygame
import sys
import random
import os

pygame.init()
WIDTH, HEIGHT = 400, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Clone")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# Game variables
gravity = 0.5
bird_movement = 0
bird_y = HEIGHT // 2
score = 0
high_score = 0

# Pipe settings
pipe_gap = 150
pipe_width = 60
pipe_velocity = 3
pipes = []

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 200, 0)

def draw_bird():
    pygame.draw.circle(win, BLUE, (100, int(bird_y)), 15)

def create_pipe():
    height = random.randint(100, 400)
    return {"x": WIDTH, "top": height, "bottom": height + pipe_gap}

def draw_pipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(win, GREEN, (pipe["x"], 0, pipe_width, pipe["top"]))
        pygame.draw.rect(win, GREEN, (pipe["x"], pipe["bottom"], pipe_width, HEIGHT))

def display_score(current_score, high_score):
    score_text = font.render(f"Score: {current_score}", True, (0, 0, 0))
    high_score_text = font.render(f"High Score: {high_score}", True, (0, 0, 0))
    win.blit(score_text, (10, 10))
    win.blit(high_score_text, (10, 50))

def check_collision(pipes, bird_y):
    for pipe in pipes:
        if 100 + 15 > pipe["x"] and 100 - 15 < pipe["x"] + pipe_width:
            if bird_y < pipe["top"] or bird_y > pipe["bottom"]:
                return True
    if bird_y >= HEIGHT or bird_y <= 0:
        return True
    return False

# Main game loop
running = True
game_active = False
frame = 0

# Load high score from file
if os.path.exists("high_score.txt"):
    with open("high_score.txt", "r") as f:
        high_score = int(f.read())

while running:
    win.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_active:
                bird_movement = -8
            if event.key == pygame.K_SPACE and not game_active:
                bird_y = HEIGHT // 2
                bird_movement = 0
                pipes.clear()
                score = 0
                game_active = True

    if game_active:
        bird_movement += gravity
        bird_y += bird_movement

        if frame % 90 == 0:
            pipes.append(create_pipe())

        for pipe in pipes:
            pipe["x"] -= pipe_velocity

        pipes = [pipe for pipe in pipes if pipe["x"] + pipe_width > 0]

        for pipe in pipes:
            if pipe["x"] + pipe_width == 100:
                score += 1

        if check_collision(pipes, bird_y):
            game_active = False
            if score > high_score:
                high_score = score
                with open("high_score.txt", "w") as f:
                    f.write(str(high_score))

        draw_pipes(pipes)
        draw_bird()
        display_score(score, high_score)
        frame += 1
    else:
        message = font.render("Press SPACE to Start", True, (100, 100, 100))
        win.blit(message, (WIDTH // 2 - 100, HEIGHT // 2 - 20))
        display_score(score, high_score)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
