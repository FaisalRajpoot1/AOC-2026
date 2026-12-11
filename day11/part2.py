# day 11 - part 2

path = "/content/day11-part1.txt"

with open(path) as f:
    program = [line.strip() for line in f if line.strip()]

# turn every line into (op, n, sign, y), e.g. "acc = 1538 - acc if acc > 1055" -> ("-", 1538, ">", 1055)
lines = []
for line in program:
    do, _, cond = line.partition(" if ")
    if do.startswith("acc = acc + "):
        op, n = "+", int(do[len("acc = acc + "):])
    else:
        op, n = "-", int(do.split()[2])
    sign, y = (cond.split()[1], int(cond.split()[2])) if cond else (None, None)
    lines.append((op, n, sign, y))


def allowed(sign, y, acc):
    if sign == "<":
        return acc < y
    if sign == ">":
        return acc > y
    return True


def run(acc):
    for op, n, sign, y in lines:
        if allowed(sign, y, acc):
            acc = acc + n if op == "+" else n - acc
    return acc


print("part 1:", run(2026))

# part 2: go backwards from 2026. there are way too many answers to list one by one,
# so keep ranges (lo, hi) of acc values that still end up at 2026 from this line on
good = [(2026, 2026)]
for op, n, sign, y in reversed(lines):
    before = []
    for lo, hi in good:
        # the line was skipped: acc was already in this range and the condition was false
        if sign == "<":
            before.append((max(lo, y), hi))
        elif sign == ">":
            before.append((lo, min(hi, y)))
        # the line ran: undo it, and the condition must have been true
        a, b = (lo - n, hi - n) if op == "+" else (n - hi, n - lo)
        if sign == "<":
            b = min(b, y - 1)
        elif sign == ">":
            a = max(a, y + 1)
        before.append((a, b))

    # drop empty ranges and join the ones that touch, or the list blows up
    good = []
    for lo, hi in sorted(before):
        if lo > hi:
            continue
        if good and lo <= good[-1][1] + 1:
            good[-1] = (good[-1][0], max(good[-1][1], hi))
        else:
            good.append((lo, hi))

print("part 2:", sum(hi - lo + 1 for lo, hi in good))
