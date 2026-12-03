import inspect
import operator
from collections.abc import Iterable
from functools import reduce
from typing import Callable, Any
from collections import namedtuple


def d(*args):
    """Debug print"""
    print(*args)


def product(iterable: Iterable) -> int:
    return reduce(operator.mul, map(int, iterable))


def testing():
    return any(
        frame.frame.f_globals.get("__name__", "").startswith("unittest")
        for frame in inspect.stack()
    )


class Grid:
    def __init__(self, grid_str: str) -> "Grid":
        self.g = grid_str.splitlines()
        self.rows = len(self.g)
        self.cols = len(self.g[0])
        assert all(len(row) == self.cols == self.rows for row in self.g), (
            "Grid is not square"
        )

    def walk(self, callback: Callable[[int, int, str], Any]) -> None:
        for x in range(self.rows):
            for y in range(self.cols):
                val = self.g[x][y]
                callback(x, y, val)


Point = namedtuple("point", ["x", "y"])
