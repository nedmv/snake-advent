from collections import defaultdict

MOVES = (1, 0, -1, 0, 1) #SWNE

def parse_map(data):
    return [[ch for ch in data[i]] for i in range(len(data))]

def base_print_time(ch):
    match ch:
        case '|': return 2
        case '-': return 3
        case 'F': return 5
        case '7': return 7
        case 'L': return 11
        case 'J': return 13

def calc_print_time(m):
    rows, cols = len(m), len(m[0])
    ans = 0
    for row in range(rows):
        for col in range(cols):
            ch = m[row][col]
            if ch == '#':
                continue
            if ch != '.':
                ans += base_print_time(ch) * (1 + row + col*1000)
    return ans

def determine(connects):
    trues = 0
    nones = 0
    for i in range(4):
        if connects[i] is None:
            nones += 1
        if connects[i] == True:
            trues += 1
    if trues == 2 or trues + nones == 2:
        for i in range(4):
            if connects[i] is None:
                connects[i] = trues != 2
        return True
    return False

def get_dirs(ch):
    match ch:
        case '|': return [True, False, True, False]
        case '-': return [False, True, False, True]
        case 'F': return [True, False, False, True]
        case '7': return [True, True, False, False]
        case 'L': return [False, False, True, True]
        case 'J': return [False, True, True, False]

def get_ch(connects):
    for ch in '|-F7LJ':
        dirs = get_dirs(ch)
        if all(dirs[i] == connects[i] for i in range(4)):
            return ch


def find(parent, x):
    if parent[x] == x:
        return x
    parent[x] = find(parent, parent[x])
    return parent[x]

def join(size, parent, x, y):
    x = find(parent, x)
    y = find(parent, y)
    if x == y:
        return False

    if size[x] < size[y]:
        x, y = y, x
    size[x] += size[y]
    parent[y] = x
    return True

def get_connects(m, row, col, parent=None):
    rows, cols = len(m), len(m[0])
    connects = [True]*4
    for i in range(4):
        r = row + MOVES[i]
        c = col + MOVES[i+1]
        if 0 <= r < rows and 0 <= c < cols:
            ch = m[r][c]
            match ch:
                case '#':
                    connects[i] = False
                case '.':
                    if parent and find(parent, (row, col)) == find(parent, (r, c)):
                        connects[i] = False
                    else:
                        connects[i] = None
                case _:
                    connects[i] = get_dirs(ch)[(i+2)%4]
        else:
            connects[i] = False
    return connects


def part1(D):
    m = parse_map(D)
    rows, cols = len(m), len(m[0])

    changed = True
    while changed:
        changed = False
        for row in range(rows):
            for col in range(cols):
                if m[row][col] == '.':
                    connects = get_connects(m, row, col)
                    if determine(connects):
                        m[row][col] = get_ch(connects)
                        changed = True
    return calc_print_time(m)


def part2(D):
    m = parse_map(D)
    rows, cols = len(m), len(m[0])

    parent = {}
    for r in range(rows):
        for c in range(cols):
            parent[(r, c)] = (r, c)
    size = defaultdict(lambda: 1)

    for row in range(rows):
        for col in range(cols):
            ch = m[row][col]
            if ch in '#.':
                continue
            dirs = get_dirs(ch)
            for i in range(4):
                if dirs[i]:
                    join(size, parent, (row, col), (row+MOVES[i], col+MOVES[i+1]))

    changed = True
    while changed:
        changed = False
        for row in range(rows):
            for col in range(cols):
                if m[row][col] == '.':
                    connects = get_connects(m, row, col, parent)
                    if determine(connects):
                        m[row][col] = get_ch(connects)
                        changed = True
                        for i in range(4):
                            if connects[i]:
                                join(size, parent, (row, col), (row+MOVES[i], col+MOVES[i+1]))

    # connect last two points
    for row in range(rows):
        for col in range(cols):
            if m[row][col] == '.':
                connects = get_connects(m, row, col)
                for i in range(4):
                    if connects[i] is None:
                        connects[i] = True
                        m[row][col] = get_ch(connects)
                        r = row + MOVES[i]
                        c = col + MOVES[i+1]
                        m[r][c] = get_ch(get_connects(m, r, c))
                        break
                break

    return calc_print_time(m)

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)