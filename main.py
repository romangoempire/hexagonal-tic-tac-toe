import math

import numpy as np
import pygame

from domains.constants import HEIGHT, HEX_SIZE, WIDTH
from domains.game import EMPTY_COLOR, Game
from domains.hexagon import pixel_to_pointy_hex


def convert_coord(hex):
    vector_q = np.array(
        [
            hex.q * math.sin(math.pi / 3 * 2) * HEX_SIZE,
            hex.q * math.cos(math.pi / 3 * 2) * HEX_SIZE,
        ]
    )
    vector_r = np.array([0, hex.r * HEX_SIZE])
    vector_s = np.array(
        [
            hex.s * math.sin(math.pi / 3 * 4) * HEX_SIZE,
            hex.s * math.cos(math.pi / 3 * 4) * HEX_SIZE,
        ]
    )

    return vector_q + vector_r + vector_s


def draw_hexagon(screen, hex, color=EMPTY_COLOR) -> None:
    x, y = convert_coord(hex)
    points = []
    for i in range(6):
        angle = math.pi / 3 * i
        point_x = WIDTH / 2 + x + HEX_SIZE * math.sin(angle)
        point_y = HEIGHT / 2 + y + HEX_SIZE * math.cos(angle)
        points.append((point_x, point_y))
    pygame.draw.polygon(screen, color, points, 0)
    pygame.draw.polygon(screen, "black", points, 1)


def main() -> None:
    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((HEIGHT, WIDTH))
    clock = pygame.time.Clock()
    running = True

    game = Game()

    while running:
        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONUP and not game.game_over:
                x, y = pygame.mouse.get_pos()
                hex = pixel_to_pointy_hex(x - HEIGHT / 2, y - WIDTH / 2)
                game.play_move(hex)
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
               game.reset_game()

        for key, tile in game.board.items():
            draw_hexagon(screen, tile.hex, tile.color)

        if not game.game_over:
            x, y = pygame.mouse.get_pos()
            hex = pixel_to_pointy_hex(x - HEIGHT / 2, y - WIDTH / 2)
            hovered_hex = game.board.get((hex.q, hex.r))
            if hovered_hex and hovered_hex.color == EMPTY_COLOR:
                draw_hexagon(screen, hex, game.current_player)

        pygame.draw.circle(screen, "green", (HEIGHT / 2, WIDTH / 2), 2)


        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
