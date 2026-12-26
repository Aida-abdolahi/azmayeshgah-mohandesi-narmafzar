import msvcrt
import os
import random
import time

WIDTH = 50
HEIGHT = 25
PICKUP_RANGE = 3
INITIAL_STAR_COUNT = 10
STEP_DELAY = 0.120
BLUE_BACKGROUND = "\033[104m"
RESET_COLOR = "\033[0m"


def same_position(first, second):
    return first == second


def read_key():
    key = msvcrt.getch()
    if key in (b"\x00", b"\xe0"):
        return msvcrt.getch()
    return key.lower()


def draw(snake, stars, score):
    os.system("cls")
    print(f"SNAKE | Score: {score} | WASD / arrows to move | Q quits")
    print("Stars are collected when the snake gets within 3 cells.")

    for y in range(-1, HEIGHT + 1):
        cells = []
        for x in range(-1, WIDTH + 1):
            if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
                cell = "##"
            elif same_position((x, y), snake[0]):
                cell = "😒"
            elif (x, y) in snake[1:]:
                cell = "o "
            elif (x, y) in stars:
                cell = "* "
            else:
                cell = "  "

            in_pickup_range = (
                0 <= x < WIDTH
                and 0 <= y < HEIGHT
                and abs(x - snake[0][0]) <= PICKUP_RANGE
                and abs(y - snake[0][1]) <= PICKUP_RANGE
            )
            if in_pickup_range:
                cell = f"{BLUE_BACKGROUND}{cell}{RESET_COLOR}"
            cells.append(cell)
        print("".join(cells))


def main():
    snake = [(WIDTH // 2, HEIGHT // 2)]
    stars = []
    while len(stars) < INITIAL_STAR_COUNT:
        star = (random.randrange(WIDTH), random.randrange(HEIGHT))
        if star not in snake and star not in stars:
            stars.append(star)

    direction = (1, 0)
    score = 0
    game_over = False

    while not game_over and stars:
        draw(snake, stars, score)
        move_deadline = time.monotonic() + STEP_DELAY

        while time.monotonic() < move_deadline:
            if not msvcrt.kbhit():
                time.sleep(0.005)
                continue

            key = read_key()
            if key == b"q":
                game_over = True
                break

            requested = direction
            if key in (b"w", b"H"):
                requested = (0, -1)
            elif key in (b"s", b"P"):
                requested = (0, 1)
            elif key in (b"a", b"K"):
                requested = (-1, 0)
            elif key in (b"d", b"M"):
                requested = (1, 0)

            if requested != (-direction[0], -direction[1]):
                direction = requested

        if game_over:
            break

        next_position = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        x, y = next_position
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_over = True
            break

        collected = next(
            (
                star
                for star in stars
                if abs(star[0] - x) <= PICKUP_RANGE
                and abs(star[1] - y) <= PICKUP_RANGE
            ),
            None,
        )
        grows = collected is not None
        collision_body = snake if grows else snake[:-1]
        if next_position in collision_body:
            game_over = True
            break

        snake.insert(0, next_position)
        if grows:
            stars.remove(collected)
            score += 1
        else:
            snake.pop()

    os.system("cls")
    if not stars:
        print(f"You collected all 10 stars! Final score: {score}")
    else:
        print(f"Game over. Final score: {score}")


if __name__ == "__main__":
    main()
