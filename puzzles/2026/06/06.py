from collections import defaultdict, deque

def corners(lights):
    return [k for k in lights if len(lights[k]) == 2]

def get_lights_and_corners(D):
    lights = defaultdict(set)
    for line in D:
        id, conn = line.split('-')
        id = int(id)
        conn = {int(x) for x in conn.split(',')}
        lights[id] |= conn
        for c in conn:
            lights[c].add(id)
    corners = [k for k in lights if len(lights[k]) == 2]
    return lights, corners

def part1(D):
    lights, corners = get_lights_and_corners(D)
    seen = set(corners)
    q = deque(corners)
    id = q[-1]
    while q:
        id = q.popleft()
        for nxt in lights[id]:
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return id


def part2(D, **kwargs):
    coords = kwargs['coords']
    target = kwargs['target']

    lights, corners = get_lights_and_corners(D)
    corner_id = corners[0]

    q = [next(iter(lights[corner_id]))]
    q2 = deque([(0, corner_id)])
    coord = defaultdict(tuple)
    coord[corner_id] = (0, 0)
    coord[q[0]] = (1, 0)
    x = 1
    while q:
        x += 1
        id = q.pop()
        for nxt in lights[id]:
            if nxt in coord:
                continue
            if len(lights[nxt]) <= 3:
                coord[nxt] = (x, 0)
                if len(lights[nxt]) == 3:
                    q.append(nxt)
                else:
                    q2.appendleft((0, nxt))
            else:
                coord[nxt] = (x, 1)
                q2.append((1, nxt))
    while q2:
        y, id = q2.popleft()
        for nxt in lights[id]:
            if nxt not in coord:
                coord[nxt] = (coord[id][0], y+1)
                q2.append((y+1, nxt))

    def check_diff(coord, coords):
        diff = []
        for i in range(1, 4):
            diff.append((coord[i][0]-coords[i-1][0], coord[i][1]-coords[i-1][1]))
        if diff[0] == diff[1] == diff[2]:
            return diff[0]
        return None

    def transform(x, y):
        return [(x, y), (-x, y), (x, -y), (-x, -y), (y, x), (-y, x), (y, -x), (-y, -x)]

    a = transform(*coord[1])
    b = transform(*coord[2])
    c = transform(*coord[3])
    t = transform(*coord[target])

    ans = ""
    for i in range(8):
        coord[1] = a[i]
        coord[2] = b[i]
        coord[3] = c[i]
        diff = check_diff(coord, coords)
        if diff:
            ans = f'{t[i][0]-diff[0]},{t[i][1]-diff[1]}'
            break
    return ans

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2,  test={"2": {"coords": [(11, 20), (10, 22), (12, 20)], "target": 7}},
        input={"2": {"coords": [(47, 30), (29, 59), (56, 35)], "target": 2026}})