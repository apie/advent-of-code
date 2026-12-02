# /// script
# requires-python = ">=3.15"
# dependencies = [
# ]
# ///
import sys
import time
import unittest
from itertools import cycle, islice

day = __file__.split("/")[-1].removesuffix(".py")
print("Day", day)

WAYPOINTS_STR = "roygbv"
NUM_WAYPOINTS = len(WAYPOINTS_STR)
WAYPOINTS = cycle(WAYPOINTS_STR)


def part1(in_str: str) -> int:
    """Read program and apply it to WAYPOINTS. Record and return the distance travelled."""
    pos = 0
    program = in_str.strip()
    print()
    # print(f"{program=}")
    print(len(program))
    wp = ""
    for instruction in program:
        wp += "".join(islice(WAYPOINTS, 6 * 2))
        # print(f"{wp=}")
        print(f"{instruction=}")
        newpos = wp.find(instruction, pos + 1)
        if newpos == -1:  # not found, dont update position
            newpos = pos
        print(f"{newpos=}")
        distance = newpos - pos
        print(f"{distance=}")
        print()
        pos = newpos
    return pos


def part2(in_str: str) -> int:
    """Read program and apply it to WAYPOINTS. Rearrange the program so that the distance travelled is maximised. Record and return the distance travelled."""
    # Depending on your current character and the available instructions, pick the next instruction and remove it from the instruction list.
    # distance can at max be NUM_WAYPOINTS (instruction char is the same as your current char, and at min 1)
    program = list(in_str.strip())
    distance = 0
    pos = 0
    wp = "".join(islice(WAYPOINTS, NUM_WAYPOINTS * 2))
    print("wp", wp)
    while len(program):
        print()
        print(f"{program[:20]=}")
        print(wp)
        for i, _c in enumerate(wp):
            if i == pos:
                print("#", end="")
            else:
                print(i % NUM_WAYPOINTS, end="")
        print()
        # print(f"pos: {pos}")
        for i in reversed(range(1, NUM_WAYPOINTS + 1)):
            if wp[pos + i] in program:
                mv = i
                break

        print("moving", mv)
        program.remove(wp[pos + mv])
        distance += mv
        pos += mv
        pos = pos % NUM_WAYPOINTS

    return distance


class Tester(unittest.TestCase):
    def setUp(self):
        self.program1 = "obbvb"
        self.program2 = "roygbv"
        self.program3 = "vbgyor"
        self.program4 = "vvvvvv"
        self.program5 = "ox"
        self.program6 = "vvvvvvvvv"

        self.program7 = "rybryb"
        self.program8 = "vrvbvg"
        self.program9 = "groovyyoyo"
        self.program10 = "roygbvroygbvroygbv"

    def test_part1(self):
        self.assertEqual(part1(self.program1), 16)
        self.assertEqual(part1(self.program2), 11)
        self.assertEqual(part1(self.program3), 30)
        self.assertEqual(part1(self.program4), 35)
        self.assertEqual(part1(self.program5), 1)
        self.assertEqual(part1(self.program6), 53)

    def test_part2(self):
        self.assertEqual(part2(self.program7), 32)
        self.assertEqual(part2(self.program8), 33)
        self.assertEqual(part2(self.program9), 55)
        self.assertEqual(part2(self.program10), 103)


result = unittest.main(failfast=True, exit=False)
if result.result.errors or result.result.failures:
    sys.exit(1)
print()

with open(f"{day}.input") as in_file:
    for part in (part1, part2):
        in_file.seek(0)
        t0 = time.perf_counter()
        ans = part(in_file.read())
        if part.__name__ == "part1":
            assert ans != 10
            assert ans != 47
        t1 = time.perf_counter()
        print(f"{part.__name__} answer:", ans)
        print(f"(took {t1 - t0:.3f} seconds)")
