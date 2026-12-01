# /// script
# requires-python = ">=3.15"
# dependencies = [
# ]
# ///
import sys
import time
import unittest
import operator
from collections import Counter
from collections.abc import Iterable
from functools import reduce

day = __file__.split("/")[-1].removesuffix(".py")
print("Day", day)

def product(iterable: Iterable) -> int:
    return reduce(operator.mul, map(int, iterable))


def part1(in_str: str) -> int:
    """Identify three most common IDs and multiply them together"""
    c = Counter(in_str.splitlines())
    # print('Counter', c)
    return product(int(id) for (id, _count) in c.most_common(3))

def least_common(c: Counter, n: int):
    return c.most_common(None)[-3:]

def part2(in_str: str) -> int:
    """Identify three least common IDs and multiply them together"""
    c = Counter(in_str.splitlines())
    # print('Counter', c)
    return product(int(id) for (id, _count) in least_common(c, 3))


class Tester(unittest.TestCase):
    def setUp(self):
        self.testinput = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

    def test_product(self):
        self.assertEqual(product([2, 3]), 6)

    def test_part1(self):
        self.assertEqual(part1(self.testinput), 186276)

    def test_part2(self):
        self.assertEqual(part2(self.testinput), 193050)


result = unittest.main(failfast=True, exit=False)
if result.result.errors or result.result.failures:
    sys.exit(1)
print()
with open(f"{day}.input") as in_file:
    for part in (part1, part2):
        in_file.seek(0)
        t0 = time.perf_counter()
        ans = part(in_file.read())
        t1 = time.perf_counter()
        print(f"{part.__name__} answer:", ans)
        print(f"(took {t1 - t0:.3f} seconds)")
