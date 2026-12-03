import operator
from collections.abc import Iterable
from functools import reduce


def d(*args):
    """Debug print"""
    print(*args)


def product(iterable: Iterable) -> int:
    return reduce(operator.mul, map(int, iterable))
