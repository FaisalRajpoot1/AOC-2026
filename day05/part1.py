# day 5 - part 1

import re

path = "/content/day5-part1.txt"

with open(path) as f:
    buttons = re.findall(r"\[(.*?)\]", f.read())


def press(n, b):
    if b == "oct":
        return int(oct(n)[2:])
    if b == "bksp":
        return n // 10
    if b[0] == "*":
        return n * int(b[1:])
    if b[0] == "/":
        return n // int(b[1:])
    if "->" in b:
        a, c = b.split("->")
        return int(str(n).replace(a, c))
    # plain number gets typed on the end (a lone 0 just gets replaced)
    return int(b) if n == 0 else int(str(n) + b)


seen = {0}
now = {0}
for _ in range(3):
    now = {press(n, b) for n in now for b in buttons}
    seen |= now

print(sum(seen))
