import inspect
import math
import operator
from collections import namedtuple
from collections.abc import Iterable
from functools import reduce, cache
from typing import Callable, Any

try:
    from rich import print
except ImportError:
    pass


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


NUMBER_EMOJI = {
    0: "0️⃣",
    1: "1️⃣",
    2: "2️⃣",
    3: "3️⃣",
    4: "4️⃣",
    5: "5️⃣",
    6: "6️⃣",
    7: "7️⃣",
    8: "8️⃣",
    9: "9️⃣",
}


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

    def pgrid(self):
        print("\n".join(self.g))

    def ppoints(self, points: Iterable["Point"]):
        for x in range(self.rows):
            for y in range(self.cols):
                val = self.g[x][y]
                for i, p in enumerate(points, start=1):
                    if p.x == x and p.y == y:
                        # val = NUMBER_EMOJI[i] + " "
                        val = str(i)
                        val = "[bold red]" + val + "[/]"
                        break
                print(val, end="")
            print()
        print()


Point = namedtuple("point", ["x", "y"])


@cache
def distance(p1: Point, p2: Point) -> float:
    return math.sqrt((p2.x - p1.x) ** 2 + (p2.y - p1.y) ** 2)


@cache
def add_points(p1: Point, p2: Point) -> Point:
    return Point(x=p1.x + p2.x, y=p1.y + p2.y)


@cache
def sub_points(p1: Point, p2: Point) -> Point:
    return Point(x=p1.x - p2.x, y=p1.y - p2.y)
