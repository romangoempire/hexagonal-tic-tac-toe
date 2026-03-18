import math
from dataclasses import dataclass, field

from domains.constants import HEX_SIZE


# This implementation is heavily copied from https://www.redblobgames.com/grids/hexagons/

@dataclass
class Cube:
    q: int
    r: int
    s: int


@dataclass
class Hex:
    q: int
    r: int
    s: int = field(init=False)

    def __post_init__(self):
        self.s = -self.q - self.r


def cube_round(cube: Cube) -> Cube:
    q = round(cube.q)
    r = round(cube.r)
    s = round(cube.s)

    q_diff = abs(q - cube.q)
    r_diff = abs(r - cube.r)
    s_diff = abs(s - cube.s)

    if q_diff > r_diff and q_diff > s_diff:
        q = -r - s
    elif r_diff > s_diff:
        r = -q - s
    else:
        s = -q - r

    return Cube(q, r, s)


def cube_to_axial(cube: Cube) -> Hex:
    q = cube.q
    r = cube.r
    return Hex(q, r)


def axial_to_cube(hex: Hex) -> Cube:
    q = hex.q
    r = hex.r
    s = -q - r
    return Cube(q, r, s)


def axial_round(hex: Hex) -> Hex:
    return cube_to_axial(cube_round(axial_to_cube(hex)))


def pixel_to_pointy_hex(x, y) -> Hex:
    # invert the scaling
    x = x / HEX_SIZE
    y = y / HEX_SIZE
    # cartesian to hex
    q = math.sqrt(3) / 3 * x - 1.0 / 3 * y
    r = 2.0 / 3 * y
    return axial_round(Hex(q, r))
