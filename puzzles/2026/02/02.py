def calc_distance(program):
    pattern = "roygbv"
    ans = 0
    pos = 0
    for p in program:
        next = pattern.index(p)
        diff = next - pos
        if diff <= 0:
            diff += len(pattern)
        ans += diff
        pos = next
    return ans


def part1(D):
    return calc_distance(D[0])


def part2(D):
    program = [x for x in D[0]]
    program.sort(key=lambda x: "oygbvr".index(x), reverse=True)
    return calc_distance(program)


if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)