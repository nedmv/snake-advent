from collections import defaultdict, deque
from heapq import heappop, heappush
from math import inf
from functools import cache

MOVES = (1, 0, -1, 0, 1)

def parse_map(data):
    return [[ch for ch in data[i]] for i in range(len(data))]

def find_shelter(m, robot):
    rows, cols = len(m), len(m[0])
    q = deque([(0, robot)])
    seen = [[inf for _ in range(cols)] for _ in range(rows)]
    seen[robot[0]][robot[1]] = 0
    while q:
        t, (row, col) = q.popleft()
        if m[row][col] == 'S':
            return t, (row, col)

        for i in range(4):
            r = row + MOVES[i]
            c = col + MOVES[i+1]
            if m[r][c] != '#' and seen[r][c] > t+1:
                seen[r][c] = t+1
                q.append((t+1, (r, c)))

def calc_map(m):
    rows, cols = len(m), len(m[0])
    robots = []
    for row in range(rows):
        for col in range(cols):
            if m[row][col] == '@':
                robots.append((row, col))
    return sum(find_shelter(m, r)[0] for r in robots)

@cache
def distance(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def calc_map2(m):
    rows, cols = len(m), len(m[0])
    robots = []
    for row in range(rows):
        for col in range(cols):
            if m[row][col] == '@':
                robots.append((row, col))
    shelters = [find_shelter(m, r)[1] for r in robots]

    n = len(robots)
    d = max(distance(robots[i], shelters[i]) for i in range(n))
    q = [(d, 0, tuple(robots))]
    seen = defaultdict(lambda: inf)
    seen[tuple(robots)] = 0
    while q:
        dt, t, robots = heappop(q)
        if dt == t: # d == 0
            return t
        if t > seen[robots]:
            continue
        for i in range(4):
            new_robots = []
            for row, col in robots:
                r = row + MOVES[i]
                c = col + MOVES[i+1]
                if m[r][c] == '#':
                    r = row
                    c = col
                new_robots.append((r, c))
            d = max(distance(new_robots[i], shelters[i]) for i in range(n))
            tup = tuple(new_robots)
            if seen[tup] > t+1:
                seen[tup] = t+1
                heappush(q, (t+1+d, t+1, tup))

def solve(D, calc_map_fn):
    regions = []
    start = 0
    for i in range(len(D)):
        if len(D[i]) == 0:
            regions.append(parse_map(D[start:i]))
            start = i+1
    regions.append(D[start:])

    res = 1
    for m in regions:
        res *= calc_map_fn(m)
    return res

def part1(D):
    return solve(D, calc_map)

def part2(D):
    return solve(D, calc_map2)

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)