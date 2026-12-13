def gauss_solve(D, target):
    equations = []
    for line in D:
        tokens = line.split()
        item = tokens[0]
        if tokens[2] == 'at':
            a, b = [int(x) for x in tokens[3].split(',')]
            equations.append({item: 1, '': complex(a, b)})
        elif tokens[2] == 'between':
            a = tokens[3]
            b = tokens[5]
            equations.append({item: 2, a: -1, b: -1})
        else:
            a, b = [int(x) for x in tokens[2].split(',')]
            c = tokens[4]
            equations.append({item: 1, c: -1, '': complex(a, b)})

    target_res = {}
    for eq in equations:
        key = next(k for k in eq if k and abs(eq[k]) > 1e-6)
        if not key:
            continue
        val = eq[key]
        for k in eq:
            eq[k] /= val
        for other in equations:
            if other == eq:
                continue
            other_val = other.get(key, 0)
            if abs(other_val) > 1e-6:
                for k in eq:
                    other[k] = other.get(k, 0) - other_val * eq[k]
        if key == target:
            target_res = eq

    res = target_res['']
    return f"{int(res.real)},{int(res.imag)}"

def part1(D):
    return gauss_solve(D, 'SHOVEL')

def part2(D):
    return gauss_solve(D, 'X')


if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)