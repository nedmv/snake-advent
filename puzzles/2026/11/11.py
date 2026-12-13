def parse(line):
    term = line.split('= ')[1]
    cond = ()
    if 'if' in term:
        term, cond = term.split(' if ')
        _, cond_op, c = cond.split()
        cond = (cond_op, int(c))
    term = term.split()
    return term, cond

def part1(D):
    acc = 2026
    for line in D:
        (a, op, b), cond = parse(line)
        if cond:
            cond_op, c = cond
            if (cond_op == '>' and acc <= c) or (cond_op == '<' and acc >= c):
                continue
        if a == 'acc':
            a = acc
            b = int(b)
        else:
            a = int(a)
            b = acc
        if op == '+':
            acc = a+b
        else:
            acc = a-b
    return acc

def part2(D):
    accs = {(2026, 2026)}

    def less(start, end, val):
        if start < val <= end:
            return (start, val-1), (val, end)
        if val <= start:
            return (), (start, end)
        return (start, end), ()

    def greater(start, end, val):
        if start <= val < end:
            return (start, val), (val+1, end)
        if val < start:
            return (), (start, end)
        return (start, end), ()

    def join(int1, int2):
        return (min(int1[0], int2[0]), max(int1[1], int2[1]))

    def can_join(int1, int2):
        return not (int1[1] < int2[0]-1 or int2[1]+1 < int1[0])


    for line in reversed(D):
        (a, op, b), cond = parse(line)
        next_accs = set()
        for start, end in accs:
            new_start = start
            new_end = end
            if op == '+':
                b = int(b)
                new_start = start - b
                new_end = end - b
            else:
                a = int(a)
                new_start = a - start
                new_end = a - end
                if new_start > new_end:
                    new_start, new_end = new_end, new_start
            if cond:
                cond_op, c = cond
                ok = ()
                if cond_op == '>':
                    _, ok = greater(new_start, new_end, c)
                else:
                    ok, _ = less(new_start, new_end, c)
                if ok:
                    next_accs.add(ok)
                ok = ()
                if cond_op == '>':
                    ok, _ = greater(start, end, c)
                else:
                    _, ok = less(start, end, c)
                if ok:
                    next_accs.add(ok)
            else:
                next_accs.add((new_start, new_end))
        next_accs = list(next_accs)
        next_accs.sort()
        cur_acc = next_accs[0]
        accs = set()
        for i in range(1, len(next_accs)):
            if can_join(cur_acc, next_accs[i]):
                cur_acc = join(cur_acc, next_accs[i])
            else:
                accs.add(cur_acc)
                cur_acc = next_accs[i]
        accs.add(cur_acc)

    return sum(b-a+1 for a, b in accs)


if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)