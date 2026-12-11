# day 7 - part 2

import numpy as np

path = "/content/day7-part1.txt"

# some places are described more than once, so keep every line as an equation
# x and y don't mix, so each line gives one equation for x and one for y
eqs = []
with open(path) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        name, rest = line.split(" is ", 1)
        if rest.startswith("at "):
            x, y = map(int, rest[3:].split(","))
            eqs.append(({name: 1}, x, y))
        elif " from " in rest:
            move, other = rest.split(" from ")
            dx, dy = map(int, move.split(","))
            eqs.append(({name: 1, other: -1}, dx, dy))
        else:
            a, b = rest[len("between "):].split(" and ")
            eqs.append(({name: 2, a: -1, b: -1}, 0, 0))   # 2*name = a + b

names = sorted({n for coef, _, _ in eqs for n in coef})
col = {n: i for i, n in enumerate(names)}

A = np.zeros((len(eqs), len(names)))
bx = np.zeros(len(eqs))
by = np.zeros(len(eqs))
for i, (coef, x, y) in enumerate(eqs):
    for n, c in coef.items():
        A[i, col[n]] += c
    bx[i], by[i] = x, y

# there are more names than equations, but SHOVEL and X are pinned down,
# so least squares lands on their real spots anyway
xs = np.linalg.lstsq(A, bx, rcond=None)[0]
ys = np.linalg.lstsq(A, by, rcond=None)[0]


def spot(n):
    return f"{round(xs[col[n]])},{round(ys[col[n]])}"


print("part 1:", spot("SHOVEL"))
print("part 2:", spot("X"))
