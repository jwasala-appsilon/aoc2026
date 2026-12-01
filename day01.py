from collections import Counter
from functools import reduce
from operator import mul


def top_n(xs: list, n: int):
    return [k for k, v in Counter(xs).most_common(n)]


def bottom_n(xs: list, n: int):
    return [k for k, v in Counter(xs).most_common()[-n:]]


def parse() -> list[int]:
    with open("day01.txt") as f:
        return list(map(int, f))


def part_1(input: list[int]):
    return reduce(mul, top_n(input, 3), 1)


def part_2(input: list[int]):
    return reduce(mul, bottom_n(input, 3), 1)


if __name__ == "__main__":
    input = parse()
    print(part_1(input))
    print(part_2(input))
