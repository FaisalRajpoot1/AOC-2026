# day 7 - part 1

import sys
from fractions import Fraction

path = "/content/day7-part1.txt"

sys.setrecursionlimit(100000)   # the chains of "from" and "between" can get long

rules = {}
with open(path) as f:
    for line in f:
        line = line.strip()
        if line:
            name, rest = line.split(" is ", 1)
            rules[name] = rest

pos = {}


def where(name):
    if name in pos:
        return pos[name]
    rest = rules[name]
    if rest.startswith("at "):
        x, y = map(int, rest[3:].split(","))
    elif " from " in rest:
        move, other = rest.split(" from ")
        dx, dy = map(int, move.split(","))
        ox, oy = where(other)
        x, y = ox + dx, oy + dy
    else:
        a, b = rest[len("between "):].split(" and ")
        (ax, ay), (bx, by) = where(a), where(b)
        # halfway might not be a whole number, Fraction keeps it exact
        x, y = Fraction(ax + bx, 2), Fraction(ay + by, 2)
    pos[name] = (x, y)
    return x, y


x, y = where("SHOVEL")
print(f"{x},{y}")
