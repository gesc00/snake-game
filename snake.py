import random
import pygame

pygame.init()

CELL = 24
COLS, ROWS = 24, 10
HEADER = 44
WIDTH = COLD * CELL
HEIGHT = ROWS * CELL + HEADER

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 28)

controls = {
    pygame.K_UP: (0, -1),
    pygame.K_w: (0, -1),
    pygame.K_DOWN: (0, 1),
    pygame.K_s: (0, 1),
    pygame.K_LEFT: (-1, 0),
    pygame.K_a: (-1, 0),
    pygame.K_RIGHT: (1, 0),
    pygame.K_d: (1, 0),
}

def place_food(snake):
    # Pick an empty square instead of guessing until one is free.
    occupied = set(snake)
    empty = [
        (x, y)
        for y in range(ROWS)
        for x in range (COLS)
        if (x, y) not in occupied
    ]
    return random.choice(empty) if empty else None

def new_game():
    # The first item is the head. Start by moving right.
    snake = [(5, 8), (4, 8), (3, 8)]
    return snake, (1, 0), place_food(snake)

def centered_text(text, y):
    label = font.render(text, True, (240, 240, 240))
    screen.blit(label, label.get_rect(center=(WIDTH // 2, y)))

snake, direction, food = new_game()
game_over = False
running = True

while running:
    score = len(snake) - 3

    # One movement step per frame. Speed increases every three points.
    clock.tick(10 + min(score // 3, 8))
    next_direction = direction

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            elif event.key == pygame.K_SPACE and game_over:
                snake, direction, food = new_game()
                next_direction = direction
                game_over = False

            elif event.key in controls and not game_over:
                wanted = controls[event.key]

                # No instant U-turns, even if several keys arrive together.
                reverse = (-direction[0], -direction[1])
                if wanted != reverse:
                    next_direction = wanted
