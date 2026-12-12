# /// script
# requires-python = ">=3.15"
# dependencies = [
#   "rich",
# ]
# ///
import sys
import time
import unittest
import itertools
from collections import Counter
from functools import cache
from datetime import datetime
from pathlib import Path

from rich import print

from util import d

day = __file__.split("/")[-1].removesuffix(".py")
print("Day", day)

COLORS = "roygbv"

LOGFILE = Path(__file__).parent / f"{day}.log"
# clear logfile
with open(LOGFILE, "w") as f:
    f.write("")


def append_log(text: str):
    with open(LOGFILE, "a") as f:
        f.write(f"{datetime.now()}: {text}\n")


@cache
def find_min(barcode: str) -> int:
    d("---", barcode)
    pos = 0
    c = barcode[pos]
    try:
        pos2 = barcode.index(c, pos + 1)
    except ValueError as e:
        d(e)
        d(f"{barcode=} {pos=} {c=}")
        # raise
        return len(barcode)
    l = pos2 - pos
    d("batchlen", l)
    batches = itertools.batched(barcode, l)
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

    d("FOUND", pat)
    return len(pat)


@cache
def min_instructions_to_reprint_barcode(barcode: str) -> int:
    rv = 999
    if "?" in barcode:
        num_questionmarks = Counter(barcode)["?"]
        print(f" {barcode=} {num_questionmarks=}")
        append_log(f" {barcode=} {len(barcode)=} {num_questionmarks=}")
        if num_questionmarks == len(barcode):
            # any char is ok
            # return COLORS[0]
            rv = find_min(barcode.replace("?", COLORS[0]))
        elif num_questionmarks == len(barcode) - 1:
            # the single char that is not a questionmark is ok
            char = barcode.replace("?", "")
            rv = find_min(barcode.replace("?", char))

        if rv == 999:
            combinations = itertools.combinations_with_replacement(
                COLORS, num_questionmarks
            )

            for comb in combinations:
                # d(f"{comb=}")
                for perm in itertools.permutations(comb):
                    # d(f"{perm=}")
                    try_barcode = barcode[:]
                    for c in perm:
                        try_barcode = try_barcode.replace("?", c, count=1)
                    # d("trying barcode", try_barcode)
                    try:
                        l = find_min(try_barcode)
                        d("LEN", l)
                        rv = min(rv, l)
                    except Exception:
                        pass
    else:
        try:
            rv = find_min(barcode)
        except Exception:
            return len(barcode)
    if rv == 999:
        print("MIN INSTR TO REPRINT", barcode, "!!NOT!! FOUND")
        # raise Exception()
        return len(barcode)
    else:
        print("MIN INSTR TO REPRINT", barcode, "FOUND", rv)
        return rv


def part1(in_str: str) -> int:
    """Part 1: Figure out the fewest number of instructions required to reprint each barcode in the list. What is the total number of required instructions?"""
    lines = in_str.strip().splitlines()
    print()
    d(lines)
    return sum(min_instructions_to_reprint_barcode(line) for line in lines)


def part2(in_str: str) -> int:
    """Part 2:"""


class Tester(unittest.TestCase):
    def setUp(self):
        self.testinput0 = "yg"
        self.testinput00 = "bbyy"
        self.testinput1 = "rgbrgbrgbr"
        self.testinput2 = "?rv"
        self.testinput3 = "o??v???y"
        self.testinput4 = "??bg?v??"
        self.testinput5 = "??b?????"
        self.testinput6 = "???"
        self.testinput = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

    def test_part1(self):
        append_log("start test part 00")
        self.assertEqual(part1(self.testinput00), 4)
        append_log("found testinput00")
        append_log("start test part 0")
        self.assertEqual(part1(self.testinput0), 2)
        append_log("found testinput0")
        append_log("start test part 1")
        self.assertEqual(part1(self.testinput1), 3)
        append_log("found testinput1")
        self.assertEqual(part1(self.testinput2), 2)
        append_log("found testinput2")
        self.assertEqual(part1(self.testinput3), 5)
        append_log("found testinput3")
        # self.assertEqual(part1(self.testinput4), 4)
        append_log("found testinput4")
        self.assertEqual(part1(self.testinput5), 1)
        append_log("found testinput5")
        self.assertEqual(part1(self.testinput6), 1)
        append_log("found testinput6")
        # self.assertEqual(part1(self.testinput), 16)
        append_log("found testinput")

    def test_part2(self):
        append_log("start test part 2")
        # self.assertEqual(part2(self.testinput), -1)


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
        append_log(f"trying {part.__name__}...")
        ans = part(in_file.read())
        if part.__name__ == 'part1':
            assert ans < 8349, 'too high'
        t1 = time.perf_counter()
        print(f"{part.__name__} answer:", ans)
        duration = t1 - t0
        print(f"(took {duration:.3f} seconds)")
        append_log(f"found {part.__name__} answer: {ans} in {duration} seconds")
        if duration > 60:
            minutes, seconds = divmod(duration, 60)
            print(f"({int(minutes)}:{seconds:.3f} seconds)")
