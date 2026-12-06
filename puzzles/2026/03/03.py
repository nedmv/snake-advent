def parse_map(data):
    return [[ch for ch in data[i]] for i in range(len(data))]

def part1(D):
    m = parse_map(D)
    rows, cols = len(m), len(m[0])
    ans = 0
    for row in range(rows):
        for col in range(cols):
            for step in range(1, max(rows, cols)):
                r = row + step
                c = col + step
                if 0 <= r < rows and 0 <= c < cols:
                    if m[row][col] == '#' and m[row][c] == '#' and m[r][col] == '#' and m[r][c] == '#':
                        ans += 1
    return ans


def part2(D):
    m = parse_map(D)
    rows, cols = len(m), len(m[0])
    results = set()
    for step1 in range(max(rows, cols)):
        for step2 in range(max(rows, cols)):
            if step1 == 0 and step2 == 0:
                continue
            for row in range(rows):
                for col in range(cols):
                    s = (row, col)
                    a = (row + step1, col + step2)
                    b = (a[0] + step2, a[1] - step1)
                    ce = (b[0] - step1, b[1] - step2)
                    for r, c in (s, a, b, ce):
                        if 0 <= r < rows and 0 <= c < cols and m[r][c] == '#':
                            continue
                        break
                    else:
                        results.add(tuple(sorted([s, a, b, ce])))
    return len(results)


if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)