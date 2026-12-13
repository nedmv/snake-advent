from collections import Counter, defaultdict, deque
from copy import deepcopy
from heapq import heapify, heappop, heappush
from itertools import combinations, permutations
from math import isqrt, lcm, inf, prod
from functools import cache
from queue import PriorityQueue

MOVES = (1, 0, -1, 0, 1)
MOVES2 = ((1, 1), (1, 0), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, 0), (-1, -1))

def parse_map(data):
    return [[ch for ch in data[i]] for i in range(len(data))]

def part1(D):
    ans = 0
    return ans

def part2(D):
    ans = 0
    return ans

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)