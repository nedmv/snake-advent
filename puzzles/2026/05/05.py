def apply_button(b, num):
    def val(ch):
        return ord(ch) - ord('0')

    if len(b) == 1:
        num *= 10
        num += val(b[0])
    elif b[0] == '*':
        num *= val(b[1])
    elif b[0] == '/':
        num //= val(b[1])
    elif "->" in b:
        s = str(num)
        s = s.replace(b[0], b[3])
        num = int(s)
    elif b == "oct":
        num = int(oct(num)[2:])
    elif b == "bksp":
        num //= 10
    return num


def solve(D, press_fn):
    buttons = [x[1:-1] for x in D[0].split()]
    nums = {0}
    press_fn(buttons, nums)
    return sum(nums)

def part1(D):
    def press1(buttons, nums, num=0, times=0):
        if times == 3:
            return
        for b in buttons:
            nxt = apply_button(b, num)
            nums.add(nxt)
            press1(buttons, nums, nxt, times+1)
    return solve(D, press1)

def part2(D):
    sys.setrecursionlimit(10000)
    def press2(buttons, nums, num=0):
        for b in buttons:
            nxt = apply_button(b, num)
            if nxt >= 10000 or nxt in nums:
                continue
            nums.add(nxt)
            press2(buttons, nums, nxt)
    return solve(D, press2)

if __name__ == "__main__":
    import sys

    sys.path.insert(0, "../../../scripts/")
    from aoc import run

    run(part1, part2)