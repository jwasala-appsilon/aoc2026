def parse() -> tuple[str, str]:
    with open("day02.txt") as f:
        return f.read(), "roygbv"


def part_1(prog: str, key: str):
    return sum(
        [
            ((key.index(b) - key.index(a)) % len(key)) or len(key)
            for a, b in zip(key[0] + prog, prog)
        ]
    )


def part_2(prog: str, key: str):
    return part_1(
        "".join(sorted(prog, key=(key[1:] + key[0]).index, reverse=True)), key
    )


if __name__ == "__main__":
    input = parse()
    print(part_1(*input))
    print(part_2(*input))
