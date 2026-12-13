from math import sqrt

def calc_num_steps(total):
    l = 1
    r = 2*int(sqrt(total)) + 1
    ans = 0
    while l <= r:
        m = (l+r) // 2
        if m * (m+1) // 2 > total:
            ans = m
            r = m-1
        else:
            l = m+1
    return ans

def calc_letter(seed, p):
    prefix = len(seed)
    while p >= prefix:
        n = calc_num_steps(p - prefix)
        start_pos = n * (n-1) // 2 + prefix
        p_pos = n - 1 - (p - start_pos)
        p = n-1 + p_pos
    return seed[p]

def solve(D, start_bonus=0):
    def parse(line): return line.split(': ')[1]
    seed = parse(D[0])
    start = int(parse(D[1])) + start_bonus - 1
    length = int(parse(D[2]))

    return ''.join([calc_letter(seed, i) for i in range(start, start+length)])

def part1(D):
    return solve(D)

def part2(D):
    return solve(D, 100000000000000)

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)