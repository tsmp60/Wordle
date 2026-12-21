"""Pygame interface for the word guessing game."""

import asyncio

import pygame

from wordle import ABSENT, CORRECT, PRESENT, WordleGame

WIDTH = 900
HEIGHT = 800

WHITE = (255, 255, 255)
INK = (45, 47, 51)
MUTED = (125, 129, 135)
LINE = (211, 214, 218)
KEY = (220, 224, 234)
GREEN = (106, 170, 100)
YELLOW = (201, 180, 88)
GRAY = (120, 124, 126)

TILE_COLORS = {
    CORRECT: GREEN,
    PRESENT: YELLOW,
    ABSENT: GRAY,
}

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Wordle - Five Letter Word Game")

font = pygame.font.SysFont("Arial", 32, bold=True)
small_font = pygame.font.SysFont("Arial", 15, bold=True)
key_font = pygame.font.SysFont("Arial", 22, bold=True)
message_font = pygame.font.SysFont("Arial", 16, bold=True)

new_game_button = pygame.Rect(WIDTH - 160, 27, 128, 40)
keyboard_buttons = {}


def draw_text(surface, text, text_font, color, center):
    image = text_font.render(text, True, color)
    surface.blit(image, image.get_rect(center=center))


def draw_header(surface):
    draw_text(surface, "WORDLE", font, INK, (WIDTH // 2, 38))
    draw_text(surface, "UNLIMITED", small_font, MUTED, (WIDTH // 2, 68))

    pygame.draw.rect(surface, KEY, new_game_button, border_radius=7)
    draw_text(surface, "NEW GAME", small_font, INK, new_game_button.center)

    pygame.draw.line(surface, (240, 241, 243), (40, 91), (WIDTH - 40, 91), 1)


def draw_board(surface, game):
    tile_size = 58
    gap = 8
    board_width = tile_size * 5 + gap * 4
    left = (WIDTH - board_width) // 2
    top = 108

    for row in range(6):
        for column in range(5):
            rect = pygame.Rect(
                left + column * (tile_size + gap),
                top + row * (tile_size + gap),
                tile_size,
                tile_size,
            )

            if row < len(game.guesses):
                guess, result = game.guesses[row]
                state = result[column]
                pygame.draw.rect(surface, TILE_COLORS[state], rect, border_radius=4)
                draw_text(surface, guess[column].upper(), font, WHITE, rect.center)
            elif row == len(game.guesses) and not game.finished:
                if column < len(game.current_guess):
                    pygame.draw.rect(surface, WHITE, rect, border_radius=4)
                    pygame.draw.rect(surface, MUTED, rect, width=2, border_radius=4)
                    draw_text(
                        surface,
                        game.current_guess[column].upper(),
                        font,
                        INK,
                        rect.center,
                    )
                else:
                    pygame.draw.rect(surface, WHITE, rect, border_radius=4)
                    pygame.draw.rect(surface, LINE, rect, width=2, border_radius=4)
            else:
                pygame.draw.rect(surface, WHITE, rect, border_radius=4)
                pygame.draw.rect(surface, LINE, rect, width=2, border_radius=4)


def draw_keyboard(surface, game):
    global keyboard_buttons

    keyboard_buttons = {}
    states = game.keyboard_states()
    rows = (
        ("QWERTYUIOP", 50),
        ("ASDFGHJKL", 50),
        ("ZXCVBNM", 50),
    )
    key_height = 49
    gap = 7
    start_y = 535

    for row_index, (letters, key_width) in enumerate(rows):
        if row_index == 2:
            keys = ["DEL", *"ZXCVBNM", "ENTER"]
            widths = [78, *([50] * 7), 82]
        else:
            keys = list(letters)
            widths = [key_width] * len(keys)

        row_width = sum(widths) + gap * (len(keys) - 1)
        x = (WIDTH - row_width) // 2
        y = start_y + row_index * (key_height + gap)

        for key, width in zip(keys, widths):
            rect = pygame.Rect(x, y, width, key_height)
            state = states.get(key.lower())
            color = TILE_COLORS.get(state, KEY)
            pygame.draw.rect(surface, color, rect, border_radius=5)

            label = key
            draw_text(surface, label, key_font, WHITE if state else INK, rect.center)
            keyboard_buttons[key] = rect
            x += width + gap


def draw_message(surface, message):
    draw_text(surface, message, message_font, MUTED, (WIDTH // 2, 750))
    draw_text(
        surface,
        "6 GUESSES  ·  UNLIMITED PLAY",
        small_font,
        (175, 179, 184),
        (WIDTH // 2, 779),
    )


def handle_action(game, key, message):
    if key == "DEL":
        game.remove_letter()
        return "TYPE A WORD AND PRESS ENTER"

    if key == "ENTER":
        if game.finished:
            game.new_game()
            return "TYPE A WORD AND PRESS ENTER"

        result = game.submit_guess()
        if result == "short":
            return "NOT ENOUGH LETTERS"
        if result == "invalid":
            return "WORD NOT IN THE LIST"
        if result == "won":
            return "GREAT JOB! PRESS ENTER TO PLAY AGAIN"
        if result == "lost":
            return f"THE WORD WAS {game.answer.upper()} · PRESS ENTER TO PLAY AGAIN"
        return "TYPE A WORD AND PRESS ENTER"

    if len(key) == 1 and key.isalpha():
        game.add_letter(key)
        return "TYPE A WORD AND PRESS ENTER"

    return message


def handle_mouse_click(game, position, message):
    if new_game_button.collidepoint(position):
        game.new_game()
        return "TYPE A WORD AND PRESS ENTER"

    for key, rect in keyboard_buttons.items():
        if rect.collidepoint(position):
            return handle_action(game, key, message)

    return message


async def main():
    game = WordleGame()
    message = "TYPE A WORD AND PRESS ENTER"
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    message = handle_action(game, "DEL", message)
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    message = handle_action(game, "ENTER", message)
                elif pygame.K_a <= event.key <= pygame.K_z:
                    message = handle_action(game, pygame.key.name(event.key), message)

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                message = handle_mouse_click(game, event.pos, message)

        screen.fill(WHITE)
        draw_header(screen)
        draw_board(screen, game)
        draw_keyboard(screen, game)
        draw_message(screen, message)
        pygame.display.flip()

        # pygbag needs this so the browser can process input and draw the next frame.
        await asyncio.sleep(0)


asyncio.run(main())