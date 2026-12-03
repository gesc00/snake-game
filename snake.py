import random
import pygame

pygame.init()

CELL = 24
COLS, ROWS = 24, 18
HEADER = 44
WIDTH = COLS * CELL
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
        for x in range(COLS)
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

    if not running:
        break

    if not game_over:
        direction = next_direction
        head_x, head_y = snake[0]
        new_head = (
            head_x + direction[0],
            head_y + direction[1],
        )

        eating = new_head == food

        # The tail moves away unless we're eating, so its old square is safe.
        body = snake if eating else snake[:-1]
        x, y = new_head
        hit_wall = not (0 <= x < COLS and 0 <= y < ROWS)

        if hit_wall or new_head in body:
            game_over = True
        else:
            snake.insert(0, new_head)

            if eating:
                food = place_food(snake)

                # No empty squares left means you've filled the board.
                if food is None:
                    game_over = True
            else:
                snake.pop()

    screen.fill((22, 25, 31))

    # Keep the score outside the playing area.
    pygame.draw.rect(screen, (35, 39, 47), (0, 0, WIDTH, HEADER))
    score_label = font.render(
        f"Score: {len(snake) - 3}", True, (235, 235, 235)
    )
    screen.blit(score_label, (12, 10))

    if food is not None:
        food_rect = pygame.Rect(
            food[0] * CELL + 3,
            food[1] * CELL + HEADER + 3,
            CELL - 6,
            CELL - 6,
        )
        pygame.draw.rect(
            screen, (235, 90, 90), food_rect, border_radius=5
        )

    for index, (x, y) in enumerate(snake):
        square = pygame.Rect(
            x * CELL + 1,
            y * CELL + HEADER + 1,
            CELL - 2,
            CELL - 2,
        )
        color = (165, 235, 110) if index == 0 else (80, 175, 100)
        pygame.draw.rect(screen, color, square, border_radius=4)

    if game_over:
        # Dim the board so the message stays readable.
        shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 175))
        screen.blit(shade, (0, 0))

        message = "Board cleared. Nice work!" if food is None else "Game over!"
        centered_text(message, HEIGHT // 2 - 20)
        centered_text("Press SPACE to try again", HEIGHT // 2 + 20)

    pygame.display.flip()

pygame.quit()