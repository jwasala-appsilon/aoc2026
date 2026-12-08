import math
from collections import defaultdict


def parse() -> tuple[list[list[int]], int, dict[int, tuple[int, int]]]:
    with open("day06.txt") as f:
        g = defaultdict(set)
        for line in f.read().splitlines():
            k, v = line.split("-")
            v = list(map(int, v.split(",")))
            g[int(k)].update(v)
            for k1 in v:
                g[k1].add(int(k))

    d = int(math.sqrt(len(g)))
    mtx = [[None for _ in range(d)] for _ in range(d)]
    visited = {}

    for i in range(d):
        for j in range(d):
            if (i, j) == (0, 0):
                cand = min(g, key=lambda k: len(g[k]))
            elif i == 0:
                cand = min((g[mtx[i][j - 1]] - set(visited)), key=lambda x: len(g[x]))
            elif j == 0:
                cand = (g[mtx[i - 1][j]] - set(visited)).pop()
            else:
                cand = ((g[mtx[i - 1][j]] & g[mtx[i][j - 1]]) - set(visited)).pop()
            mtx[i][j] = cand
            visited[mtx[i][j]] = (i, j)

    return mtx, d, visited


def part_1(mtx: list[list[int]], d: int) -> int:
    return mtx[d // 2][d // 2]


def part_2(mapping: dict[int, tuple[int, int]]) -> tuple[int, int]:
    (x1, y1), (x2, y2), (x2026, y2026) = mapping[1], mapping[2], mapping[2026]
    xd = (x2026 - x1) if x1 > x2 else (x1 - x2026)
    yd = (y2026 - y1) if y1 < y2 else (y1 - y2026)
    return (47 + xd, 30 + yd)


if __name__ == "__main__":
    mtx, d, mapping = parse()
    print(part_1(mtx, d))
    print(part_2(mapping))
