# /// script
# requires-python = ">=3.15"
# dependencies = [
# ]
# ///
import time
import unittest

day = __file__.split("/")[-1].removesuffix(".py")
print("Day", day)


def part1():
    pass


def part2():
    pass


class Tester(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(part1(), None)

    def test_part2(self):
        self.assertEqual(part2(), None)


result = unittest.main(exit=False)
if result.result.errors or result.result.failures:
    exit(1)
print()
for part in (part1, part2):
    t0 = time.perf_counter()
    ans = part()
    t1 = time.perf_counter()
    print(f"{part.__name__} answer:", ans)
    print(f"(took {t1 - t0:2f} seconds)")
