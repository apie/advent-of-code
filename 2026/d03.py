# /// script
# requires-python = ">=3.15"
# dependencies = [
#   "rich",
# ]
# ///
import sys
import time
import unittest
import math

from rich import print

from util import d, Grid, Point, distance, testing, add_points, sub_points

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
    d()
    d(grid)

    g = Grid(grid)
    g.walk(collect_trees)
    return (g, trees)


def part1(in_str: str) -> int:
    """Part 1: Count squares"""
    g, trees = parse_input(in_str)
    num_squares = 0
    # walk the grid and for each cell check if it is a tree (#).
    # if true, go step by step both in x and y direction to search for trees at pos+x, pos+y and pos+xy that is a square
    # add the square as a tuple to the set

    visited = set()
    for tree in sorted(trees):
        if tree in visited:
            continue
        d(f"considering tree {tree}")
        for otherx in trees - visited:
            # find one at same x pos:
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
                                num_squares += 1
        visited.add(tree)

    print("num trees:", len(trees))
    print("num squares:", num_squares)
    return num_squares


def part2(in_str: str) -> int:
    """Part 2: seach squares, also allow rotated squares"""
    d()
    d("----------part2----------")
    g, trees = parse_input(in_str)
    print("num trees:", len(trees))
    squares = set()
    sorted_squares = set()
    for tree1 in sorted(trees):
        # d(f"considering tree1 {tree1}")
        for tree2 in trees - set([tree1]):
            # d(f" found tree2 {tree2} distance: {distance(tree1, tree2)}")
            found = False
            z = 1 / (math.sqrt(2) * distance(tree1, tree2))
            for tree3 in trees - set([tree1, tree2]):
                if found:
                    continue
                if (
                    distance(tree1, tree2)
                    == distance(tree1, tree3)
                    != distance(tree2, tree3)
                ):
                    if round(distance(tree2, tree3) * z) != 1:
                        continue
                    d(f"  found tree3 {tree3} at same distance")
                    # calculate tree4
                    tree4 = sub_points(add_points(tree2, tree3), tree1)
                    if tree4 in trees - set([tree1, tree2, tree3]):
                        if distance(tree1, tree4) != distance(tree2, tree3):
                            d("xx3")
                            continue
                        # all direct connected sides must have the same length, the diagonals must be equal but have another length. it must be sqrt2 times bigger.
                        if False:
                            direct_sides_equal = (
                                distance(tree1, tree2)
                                == distance(tree1, tree3)
                                == distance(tree2, tree4)
                                == distance(tree3, tree4)
                            )
                            if not direct_sides_equal:
                                print("x1")
                                continue
                            if distance(tree1, tree2) == distance(tree1, tree4):
                                print("x2")
                                continue
                            if distance(tree1, tree4) != distance(tree2, tree3):
                                print("x3")
                                continue
                        square = (tree1, tree2, tree3, tree4)
                        sorted_square = tuple(sorted(square))
                        if sorted_square not in sorted_squares:
                            squares.add(square)
                            sorted_squares.add(sorted_square)
                            print(f"   FOUND square {len(squares)}")
                            found = True
                            if testing():
                                g.ppoints(square)
                        else:
                            d("x4")
                    else:
                        pass
                        # print('x0')

    print("num squares:", len(squares))
    if testing():
        for i, s in enumerate(squares, start=1):
            d("square", i, s)
            tree1, tree2, tree3, tree4 = s
            d(
                "distances",
                distance(tree1, tree2),
                distance(tree1, tree3),
                distance(tree2, tree4),
                distance(tree3, tree4),
                distance(tree1, tree4) / distance(tree1, tree2),
                distance(tree2, tree3) / distance(tree1, tree2),
            )
            g.ppoints(s)
        print(math.sqrt(2))
    return len(squares)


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
        self.assertEqual(distance(Point(x=0, y=0), Point(x=10, y=0)), 10)
        self.assertEqual(
            distance(Point(x=0, y=0), Point(x=10, y=10)), 10 * math.sqrt(2)
        )
        self.assertEqual(
            add_points(Point(x=0, y=0), Point(x=10, y=10)), Point(x=10, y=10)
        )
        self.assertEqual(
            add_points(Point(x=1, y=1), Point(x=10, y=10)), Point(x=11, y=11)
        )
        self.assertEqual(
            sub_points(Point(x=11, y=11), Point(x=10, y=10)), Point(x=1, y=1)
        )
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
