# /// script
# requires-python = ">=3.15"
# dependencies = [
# ]
# ///
import sys
import time
import unittest

from util import d, Grid, Point, distance

day = __file__.split("/")[-1].removesuffix(".py")
print("Day", day)


def parse_input(in_str: str) -> tuple[Grid, set[Point]]:
    trees = set()

    def collect_trees(x: int, y: int, val: str):
        is_a_tree = val == "#"
        if not is_a_tree:
            return
        trees.add(Point(x=x, y=y))

    grid = in_str.strip()
    print()
    d(grid)

    g = Grid(grid)
    g.walk(collect_trees)
    return (g, trees)


def part1(in_str: str) -> int:
    """Part 1: Count squares"""
    g, trees = parse_input(in_str)
    squares = set()
    # walk the grid and for each cell check if it is a tree (#).
    # if true, go step by step both in x and y direction to search for trees at pos+x, pos+y and pos+xy that is a square
    # add the square as a tuple to the set

    visited = set()
    for tree in sorted(trees):
        if tree in visited:
            continue
        d(f"considering tree {tree}")
        for otherx in trees - visited:
            if otherx.y != tree.y and otherx.x == tree.x:
                distance_tree_otherx = distance(tree, otherx)
                d(
                    " found other tree at same x pos",
                    otherx,
                    "distance:",
                    distance_tree_otherx,
                )
                # find one at same y pos and at same distance:
                for othery in trees - visited:
                    if (
                        othery.x != tree.x
                        and othery.y == tree.y
                        and (distance(tree, othery) == distance_tree_otherx)
                    ):
                        d(
                            " found other tree at same y pos",
                            othery,
                            "and same distance",
                        )
                        # find different one at same distance from otherx and othery
                        for otherxy in trees - visited:
                            if (
                                otherxy.x != tree.x
                                and otherxy.y != tree.y
                                and distance(otherx, otherxy)
                                == distance(othery, otherxy)
                                == distance_tree_otherx
                            ):
                                d(
                                    " found other tree at xy pos",
                                    otherxy,
                                    "and + distance xy",
                                )
                                squares.add((tree, otherx, othery, otherxy))
        visited.add(tree)

    print("num trees:", len(trees))
    print("num squares:", len(squares))
    return len(squares)


def part2(in_str: str) -> int:
    """Part 2:"""
    return distance(Point(x=0, y=0), Point(x=10, y=10))


class Tester(unittest.TestCase):
    def setUp(self):
        self.testinput1_1 = """
#...#
.....
.....
.....
#...#
"""
        self.testinput1_2 = """
.#..#
.....
.....
.#..#
.....
"""
        self.testinput1_3 = """
.....
.....
.##..
.##..
.....
"""
        self.testinput1_4 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
        self.testinput2_1 = """
#..#
.##.
.##.
#..#
"""
        self.testinput2_2 = """
#...#
.....
..#.#
.....
#.#.#
"""
        self.testinput2_3 = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""
        self.testinput2_4 = """
.##..
.##.#
.....
#.##.
..##.
"""
        self.testinput5_1 = """
#.#.#
.....
#.#.#
.....
#.#.#
"""
        self.testinput30_1 = """
#####
#####
#####
#####
#####
"""

        self.testinput1_5 = """
#...#
.....
.....
.....
#...#
"""
        self.testinput1_6 = """
.#...
....#
.....
#....
...#.
"""
        self.testinput1_7 = """
..#..
.....
#...#
.....
..#..
"""
        self.testinput1_8 = """
....#..
.......
#......
.......
......#
.......
..#....
"""
        self.testinput6_1 = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""
        self.testinput6_2 = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""
        self.testinput5_2 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
        self.testinput196_1 = """
#######
#######
#######
#######
#######
#######
#######
"""

    def test_part1(self):
        self.assertEqual(part1(self.testinput1_1), 1)
        self.assertEqual(part1(self.testinput1_2), 1)
        self.assertEqual(part1(self.testinput1_3), 1)
        self.assertEqual(part1(self.testinput1_4), 1)
        self.assertEqual(part1(self.testinput2_1), 2)
        self.assertEqual(part1(self.testinput2_2), 2)
        self.assertEqual(part1(self.testinput2_3), 2)
        self.assertEqual(part1(self.testinput2_4), 2)
        self.assertEqual(part1(self.testinput5_1), 5)
        self.assertEqual(part1(self.testinput30_1), 30)

    def test_part2(self):
        self.assertEqual(part2(self.testinput1_5), 1)
        self.assertEqual(part2(self.testinput1_6), 1)
        self.assertEqual(part2(self.testinput1_7), 1)
        self.assertEqual(part2(self.testinput1_8), 1)
        self.assertEqual(part2(self.testinput6_1), 6)
        self.assertEqual(part2(self.testinput6_2), 6)
        self.assertEqual(part2(self.testinput5_2), 5)
        self.assertEqual(part2(self.testinput196_1), 196)


result = unittest.main(failfast=True, exit=False)
if result.result.errors or result.result.failures:
    pass
    sys.exit(1)
print()


# Redefine d to a noop function so we dont get debug print in the real program
def d(*args): ...  # noqa


with open(f"{day}.input") as in_file:
    for part in (part1, part2):
        in_file.seek(0)
        t0 = time.perf_counter()
        ans = part(in_file.read())
        t1 = time.perf_counter()
        print(f"{part.__name__} answer:", ans)
        print(f"(took {t1 - t0:.3f} seconds)")
