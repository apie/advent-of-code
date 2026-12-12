# /// script
# requires-python = ">=3.15"
# dependencies = [
#   "rich",
# ]
# ///
import sys
import time
import unittest
import operator
import re
from functools import cache
from pathlib import Path
from datetime import datetime

from rich import print

from util import d

day = __file__.split("/")[-1].removesuffix(".py")
print("Day", day)

LOGFILE = Path(__file__).parent / f"{day}.log"
# clear logfile
with open(LOGFILE, "w") as f:
    f.write("")

tt0 = time.perf_counter()
ttll = tt0


def append_log(text: str):
    global ttll
    tt1 = time.perf_counter()
    time_since_start = tt1 - tt0
    time_since_last_log = tt1 - ttll
    ttll = tt1
    with open(LOGFILE, "a") as f:
        f.write(
            f"{datetime.now()} {time_since_start=:07.3f} {time_since_last_log=:07.3f}: {text}\n"
        )


OPERATIONS = {
    "A": lambda a, b: int(operator.concat(str(a), str(b))),
    "*A": operator.mul,
    "/A": operator.floordiv,
    "A->B": lambda s, a, b: int(str(s).replace(str(a), str(b))),
    "oct": lambda v: int(oct(int(v))[2:]),  # ltrims 0o
    "bksp": lambda v: int(str(v)[: len(str(v)) - 1] or 0),
}


@cache
def operate(button) -> tuple[str, callable]:
    v = re.findall(r"\d", button)
    v1, v2 = "", ""
    if v:
        if len(v) > 1:
            v1, v2 = v
        else:
            v1 = v[0]
    d(f"x{button}x")
    searchb = button
    if v1:
        searchb = searchb.replace(v1, "A")
    if v2:
        searchb = searchb.replace(v2, "B")
    op = OPERATIONS[searchb]
    return searchb, op


def calculate(buttons, initial, buttonpresses) -> int:
    rv = initial
    for p in buttonpresses:
        if not p:
            continue
        v = re.findall(r"\d", p)
        v1, v2 = None, None
        if v:
            if len(v) > 1:
                v1, v2 = int(v[0]), int(v[1])
            else:
                v1 = int(v[0])
        d("v1 v2", v1, v2)
        name, op = operate(p)
        d("rv", rv, "op", name, op, "v1", v1, "v2", v2)
        if v1 is not None and v2 is not None:
            rv = op(rv, v1, v2)
        elif v1 is not None:
            rv = op(rv, v1)
        else:
            if p == "bksp" and rv == 0:
                pass
            else:
                rv = op(rv)
    return rv


def part1(in_str: str) -> int:
    """Part 1: the sum of every number reachable in at most three button presses"""
    buttons = in_str.strip().replace("[", "").replace("]", "").split(" ")
    print(f"{buttons=}")
    possible_numbers = set()
    for b in buttons:
        d("in", b)
        ans = calculate(buttons, 0, [b])
        d("ans", ans)
        possible_numbers.add(ans)
    d("r2")
    for possible_number in set(possible_numbers):
        for b in buttons:
            d("in", b, "pn", possible_number)
            ans = calculate(buttons, possible_number, [b])
            d("ans", ans)
            possible_numbers.add(ans)
    d("r3")
    for possible_number in set(possible_numbers):
        for b in buttons:
            d("in", b, "pn", possible_number)
            ans = calculate(buttons, possible_number, [b])
            d("ans", ans)
            possible_numbers.add(ans)

    d(sorted(possible_numbers))
    return sum(possible_numbers)


def calculate2(buttons, initial, buttonpresses) -> int:
    """same as calculate() but ignores calculations if result is more than 4 digits"""
    rv = initial
    for p in buttonpresses:
        ov = rv
        if not p:
            continue
        v = re.findall(r"\d", p)
        v1, v2 = None, None
        if v:
            if len(v) > 1:
                v1, v2 = int(v[0]), int(v[1])
            else:
                v1 = int(v[0])
        d("v1 v2", v1, v2)
        name, op = operate(p)
        d("rv", rv, "op", name, op, "v1", v1, "v2", v2)
        if v1 is not None and v2 is not None:
            rv = op(rv, v1, v2)
        elif v1 is not None:
            rv = op(rv, v1)
        else:
            if p == "bksp" and rv == 0:
                pass
            else:
                rv = op(rv)
        if len(str(rv)) > 4:
            rv = ov
    return rv


def part2(in_str: str) -> int:
    """Part 2:What is the sum of every number reachable in any number of button presses? Screen can max display 4 digits"""
    buttons = in_str.strip().replace("[", "").replace("]", "").split(" ")
    print(f"{buttons=}")
    possible_numbers = set()
    d("r1")
    append_log("r1")
    for b in buttons:
        d("in", b)
        ans = calculate2(buttons, 0, [b])
        d("ans", ans)
        possible_numbers.add(ans)
    for i in range(2, 16):
        d("r", i)
        append_log(f"r{i} {len(possible_numbers)=}")
        for possible_number in set(possible_numbers):
            for b in buttons:
                d("in", b, "pn", possible_number)
                ans = calculate2(buttons, possible_number, [b])
                d("ans", ans)
                possible_numbers.add(ans)

    d(sorted(possible_numbers))
    return sum(possible_numbers)


class Tester(unittest.TestCase):
    def setUp(self):
        self.testinput = """
[9] [*9] [/2] [1->9] [oct] [bksp]
"""

    def test_part1(self):
        self.assertEqual(part1(self.testinput), 4268)

    def test_part2(self):
        self.assertEqual(part2(self.testinput), 35332647)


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
