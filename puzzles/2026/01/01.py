from collections import Counter


def part1(D):
    c = Counter()
    for line in D:
        c[int(line)]+=1

    sor = list(c.most_common())
    ans = sor[0][0]*sor[1][0]*sor[2][0]
    return ans


def part2(D):
    c = Counter()
    for line in D:
        c[int(line)]+=1

    sor = list(c.most_common())
    ans = sor[-1][0]*sor[-2][0]*sor[-3][0]
    return ans


if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)