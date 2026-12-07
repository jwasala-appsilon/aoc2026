from itertools import combinations


def parse() -> list[str]:
    with open("day04.txt") as f:
        return [line for line in f.read().splitlines()]


def get_min_instruction_len(line: str) -> int:
    positions = [[i for i, c1 in enumerate(line) if c1 == c] for c in "roygbv"]

    for ln in range(1, len(line)):
        if not any(
            t1 & t2
            for t1, t2 in combinations(
                [{i % ln for i in p} for p in positions if p], r=2
            )
        ):
            return ln
    return len(line)


def part_1(inp: list[str]) -> int:
    return sum(map(get_min_instruction_len, inp))


def part_2(inp: list[str]) -> int:
    return get_min_instruction_len("".join(inp))


if __name__ == "__main__":
    inp = parse()
    print(part_1(inp))
    print(part_2(inp))
