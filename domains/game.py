from dataclasses import dataclass, field

import numpy as np

from domains.hexagon import Hex

RADIUS: int = 10
LENGTH_TO_WIN: int = 6
EMPTY_COLOR: str = "gray"
STARTING_PLAYER: str = "red"


@dataclass
class Tile:
    hex: Hex
    color: str = EMPTY_COLOR

    def is_empty(self) -> bool:
        return self.color == EMPTY_COLOR


@dataclass
class Game:
    board: dict[tuple[int, int], Tile] = field(default_factory=dict)
    moves: list = field(default_factory=list)
    current_player: str = STARTING_PLAYER
    current_player_moves_left: int = 1
    game_over: bool = False

    def __post_init__(self):
        self.reset_board()

    def reset_game(self):
        self.reset_board()
        self.moves = []
        self.current_player = STARTING_PLAYER
        self.current_player_moves_left = 1
        self.game_over = False


    def reset_board(self):
        self.board = {}
        min = -RADIUS
        max = RADIUS + 1

        for q in range(min, max, 1):
            for r in range(min, max, 1):
                hex = Hex(q, r)

                if hex.q + hex.r + hex.s != 0 or abs(hex.s) > RADIUS:
                    continue

                self.board[(q, r)] = Tile(hex=hex)

    def expand_board(self, hex):
        min = -RADIUS
        max = RADIUS + 1

        for q in range(min, max, 1):
            for r in range(min, max, 1):
                new_hex = Hex(hex.q + q, hex.r + r)

                if (
                    new_hex.q + new_hex.r + new_hex.s != 0
                    or abs(new_hex.s - hex.s) > RADIUS
                    or self.board.get((new_hex.q, new_hex.r))
                ):
                    continue
                self.board[(new_hex.q, new_hex.r)] = Tile(hex=new_hex)

    def play_move(self, hex):
        print(len(self.board.items()))
        tile = self.board.get((hex.q, hex.r))
        print(tile)
        if tile is None:
            return

        if not tile.is_empty():
            return

        self.moves.append(hex)
        self.board[(hex.q, hex.r)].color = self.current_player
        self.expand_board(hex)
        self.current_player_moves_left -= 1
        self.game_over = self.is_game_over(hex)
        self.update_current_player()

    def update_current_player(self):
        if self.current_player_moves_left > 0:
            return

        self.current_player = "red" if self.current_player == "blue" else "blue"
        self.current_player_moves_left = 2

    def is_game_over(self, hex: Hex) -> bool:
        options = [
            np.array([0, -1]),
            np.array([1, -1]),
            np.array([1, 0]),
        ]
        for option in options:
            hexes = [i * option for i in range(-LENGTH_TO_WIN + 1, LENGTH_TO_WIN)]

            axis = []
            for q, r in hexes:
                tile = self.board.get((int(hex.q + q), int(hex.r + r)))

                if tile:
                    axis.append(tile.color)
                else:
                    axis.append(EMPTY_COLOR)

            if has_six_consecutive_identical(axis):
                print("game over")
                return True
        return False


def has_six_consecutive_identical(lst) -> bool:
    return any(len(set(lst[i : i + 6])) == 1 for i in range(len(lst) - 5))
