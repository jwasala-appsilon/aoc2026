from functools import reduce
from itertools import product


def parse() -> set[str]:
    with open("day05.txt") as f:
        return set(f.readline()[1:-1].split("] ["))


def push(x: int, btn: str) -> int:
    if btn == "bksp":
        return x // 10
    if btn == "oct":
        return int(oct(x)[2:])
    if btn.startswith("*"):
        return x * int(btn[1:])
    if btn.startswith("/"):
        return x // int(btn[1:])
    if "->" in btn:
        return int(str(x).replace(*btn.split("->")))
    return x * 10 + int(btn)


def part_1(inp: set[str]) -> int:
    return sum({reduce(push, btns, 0) for btns in product(inp, repeat=3)})


def part_2(inp: set[str]) -> int:
    visited = set()
    q = [0]

    while q:
        n1 = q.pop(0)
        visited.add(n1)

        for btn in inp:
            if (n2 := push(n1, btn)) not in visited and (0 <= n2 <= 9999):
                q.append(n2)

    return sum(visited)


if __name__ == "__main__":
    inp = parse()
    print(part_1(inp))
    print(part_2(inp))
