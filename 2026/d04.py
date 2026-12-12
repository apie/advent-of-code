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

COLORS = "roygbv"
import re
from itertools import batched


def find_min(barcode: str) -> int:
    # pat = re.compile(barcode.replace('?', '.'))
    # if m:= pat.match('vr'):
    # return len('vr')
    print("---", barcode)
    pos = 0
    c = barcode[pos]
    pos2 = barcode.index(c, pos + 1)
    l = pos2 - pos
    d("batchlen", l)
    batches = batched(barcode, l)
    # print(list(batches))
    pat = ""
    for batch in batches:
        batch = "".join(batch)
        # print('batch', batch)
        if not pat:
            pat += batch
            d(" initial", batch)
            continue
        if pat == batch:
            d(" equal", batch)
        elif pat[: len(batch)] == batch:
            d(" first", len(batch), "chars equal")
        else:
            d(" not equal", batch)
            raise Exception("not found", batch)

    print("FOUND", pat)
    return len(pat)


def min_instructions_to_reprint_barcode(barcode: str) -> int:
    rv = 999
    if "?" in barcode:
        for c in COLORS:
            try:
                l = find_min(barcode.replace("?", c, count=1))
                print("LEN", l)
                rv = min(rv, l)
            except:
                pass
    else:
        rv = find_min(barcode)
        print(rv)
    if rv == 999:
        print("MIN INSTR TO REPRINT", barcode, "!!NOT!! FOUND")
        raise Exception()
        return 0
    else:
        print("MIN INSTR TO REPRINT", barcode, "FOUND", rv)
        return rv


def equalatpos(s, p1, p2) -> bool:
    try:
        return s[p1] == s[p2]
    except IndexError:
        return True


def xinstructions_to_reprint_barcode(barcode: str) -> str:
    """how to reprint barcode"""
    print(" bcode", barcode)
    instructions = ""
    # find repeating patterns in the code
    pos = 0
    c = barcode[pos]
    print(c)
    try:
        pos2 = barcode.index(c, pos + 1)
    except ValueError:
        print("not found")
        return "ONZIN"
    else:
        print(c, pos, "repeats at", pos2)
        if len(barcode) % (pos2 - pos):
            print("PATTERN NOT SYNCED WITH CODE")
        if all(equalatpos(barcode, pos + i, pos2 + i) for i in range(pos2 - pos)):
            print("full sequence", barcode[pos:pos2], "of len", pos2 - pos, "repeats")
            instructions = barcode[pos:pos2]

    print("instructions", instructions)
    return instructions


def xmin_instructions_to_reprint_barcode(barcode: str) -> str:
    """how to reprint barcode"""
    return min(
        len(instructions_to_reprint_barcode(barcode.replace("?", c))) for c in COLORS
    )


def part1(in_str: str) -> int:
    """Part 1: Figure out the fewest number of instructions required to reprint each barcode in the list. What is the total number of required instructions?"""
    lines = in_str.strip().splitlines()
    print()
    print(lines)
    return sum(min_instructions_to_reprint_barcode(line) for line in lines)


def part2(in_str: str) -> int:
    """Part 2:"""


class Tester(unittest.TestCase):
    def setUp(self):
        self.testinput1 = "rgbrgbrgbr"
        self.testinput2 = "?rv"
        self.testinput = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

    def test_part1(self):
        self.assertEqual(part1(self.testinput1), 3)
        self.assertEqual(part1(self.testinput2), 2)
        ...
        self.assertEqual(part1(self.testinput), 16)

    def test_part2(self):
        self.assertEqual(part2(self.testinput), -1)


result = unittest.main(failfast=True, exit=False)
if result.result.errors or result.result.failures:
    sys.exit(1)
print()


# Redefine d to a noop function so we dont get debug print in the real program
def d(): ...  # noqa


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
