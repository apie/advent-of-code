# /// script
# requires-python = ">=3.15"
# dependencies = [
#   "rich",
# ]
# ///
import sys
import time
import unittest

from rich import print

from util import d

day = __file__.split("/")[-1].removesuffix(".py")
print("Day", day)


def part1(in_str: str) -> int:
    """Part 1:"""


def part2(in_str: str) -> int:
    """Part 2:"""


class Tester(unittest.TestCase):
    def setUp(self):
        self.testinput = """
"""

    def test_part1(self):
        self.assertEqual(part1(self.testinput), -1)

    def test_part2(self):
        self.assertEqual(part2(self.testinput), -1)


result = unittest.main(failfast=True, exit=False)
if result.result.errors or result.result.failures:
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
        duration = t1 - t0
        print(f"(took {duration:.3f} seconds)")
        if duration > 60:
            minutes, seconds = divmod(duration, 60)
            print(f"({int(minutes)}:{seconds:.3f} seconds)")
