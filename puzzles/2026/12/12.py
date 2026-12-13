from collections import deque
from heapq import heappop, heappush
from math import inf

MOVES = (1, 0, -1, 0, 1) #SWNE

def parse(D):
    stage = 0
    maps = {}
    rec_maps = {}
    room_id = ''
    rec_map = []
    m = []
    i = 0
    while i < len(D):
        line = D[i]
        if stage == 0:
            room_id = line.split()[1][1]
            stage = 1
            i += 2
        elif stage == 1:
            if line:
                i += 1
                rec_map.append([ch for ch in line])
            else:
                i += 1
                stage = 2
        elif stage == 2:
            if line:
                i += 1
                m.append([ch for ch in line])
            else:
                i += 2
                maps[room_id] = m
                rec_maps[room_id] = rec_map
                m = []
                rec_map = []
                stage = 0
    maps[room_id] = m
    rec_maps[room_id] = rec_map
    return maps, rec_maps

def part1(D):
    maps, rec_maps = parse(D)
    n = len(maps['T'])

    half = n // 2
    left = (half, 0)
    right = (half, n-1)
    top = (0, half)
    bottom = (n-1, half)
    passages = [bottom, left, top, right]

    points = []
    points.extend((0, i, 0) for i in range(n)) # from up
    points.extend((i, n-1, 1) for i in range(n)) # from right
    points.extend((n-1, i, 2) for i in range(n)) # from down
    points.extend((i, 0, 3) for i in range(n)) # from left

    dist = {}
    for id, m in maps.items():
        d = [[inf for _ in range(4)] for _ in range(4)]
        for i in range(4):
            for j in range(i+1, 4):
                seen = {passages[i]}
                q = deque([(1, passages[i])])
                while q:
                    cost, (row, col) = q.popleft()
                    if (row, col) == passages[j]:
                        d[i][j] = d[j][i] = cost
                        break
                    for k in range(4):
                        r = row + MOVES[k]
                        c = col + MOVES[k+1]
                        if 0 <= r < n and 0 <= c < n and m[r][c] == '.' and (r, c) not in seen:
                            seen.add((r, c))
                            q.append((cost+1, (r, c)))

        big_d = [[inf for _ in range(4*n)] for _ in range(4*n)]
        for i in range(4):
            for j in range(i+1, 4):
                pos_i = points.index((passages[i][0], passages[i][1], (i+2)%4))
                pos_j = points.index((passages[j][0], passages[j][1], (j+2)%4))
                big_d[pos_i][pos_j] = big_d[pos_j][pos_i] = d[i][j]
        dist[id] = big_d


    def bfs(start, end, dist, m):
        seen = {start}
        q = [(0, start)]
        while q:
            cost, (row, col, dir) = heappop(q)
            if (row, col) == end:
                return cost
            if not ((0 <= row < n) and (0 <= col < n)):
                continue
            for k in range(4*n):
                step_cost = dist[m[row][col]][dir][(k+2*n)%(4*n)]
                if step_cost == inf:
                    continue
                r = row + MOVES[k//n]
                c = col + MOVES[k//n+1]

                if (r, c, k) not in seen:
                    seen.add((r, c, k))
                    heappush(q, (cost+step_cost, (r, c, k)))
        return inf


    def expand(rec_m, dist):
        p = 4*n
        d = [[inf for _ in range(p)] for _ in range(p)]

        for p1 in range(p):
            for p2 in range(p1+1, p):
                start = (points[p1][0], points[p1][1], p1)
                enddir = (points[p2][2]+2)%4
                end = (points[p2][0]+MOVES[enddir], points[p2][1]+MOVES[enddir+1])
                d[p1][p2] = d[p2][p1] = bfs(start, end, dist, rec_m)
        return d

    for _ in range(9):
        next_dist = {}
        for id, m in rec_maps.items():
            next_dist[id] = expand(m, dist)
        dist = next_dist

    ans = inf
    for i in range(3*n, 4*n): # left border
        for j in range(n, 2*n): # right border
            ans = min(ans, dist['T'][i][j])
    return ans-1 # don't count start

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, None)