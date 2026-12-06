def calc_min_len(line):
    n = len(line)
    for t in range(1, n+1):
        code = [x for x in line[:t]]
        for i in range(n):
            if line[i] == '?':
                continue
            if code[i % t] != line[i]:
                if code[i % t] == '?':
                    code[i % t] = line[i]
                else:
                    break
        else:
            break
    return t

def part1(D):
    ans = 0
    for line in D:
        ans += calc_min_len(line)
    return ans

def part2(D):
    return calc_min_len(''.join(D))

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)