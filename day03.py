from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int


def parse() -> tuple[Point, set[Point]]:
    with open("day03.txt") as f:
        lines = f.read().splitlines()
        m, n = len(lines), len(lines[0])
        trees = {Point(i, j) for i in range(m) for j in range(n) if lines[i][j] == "#"}
        return trees


def part_1(trees: set[Point]):
    return sum(
        (t1.x, t2.y) in trees and (t2.x, t1.y) in trees
        for t1 in trees
        for t2 in trees
        if t1.x < t2.x and t1.y < t2.y and (t1.x - t2.x) == (t1.y - t2.y)
    )


def part_2(trees: set[Point]):
    return sum(
        (
            (t1.x - (t2.y - t1.y), t1.y + (t2.x - t1.x)) in trees
            and (t2.x - (t2.y - t1.y), t2.y + (t2.x - t1.x)) in trees
        )
        for t1 in trees
        for t2 in trees
        if t1.x <= t2.x and t1.y < t2.y
    )


if __name__ == "__main__":
    trees = parse()
    print(part_1(trees))
    print(part_2(trees))
