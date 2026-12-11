# day 2 - part 2

from collections import Counter

path = "/content/day2-part1.txt"

with open(path) as f:
    prog = "".join(f.read().split())

colors = "roygbv"

# part 1: follow the program as it is
pos = total = 0
for c in prog:
    t = colors.index(c)
    total += (t - pos - 1) % 6 + 1
    pos = t
print("part 1:", total)

# part 2: always take the color that moves the robot furthest
left = Counter(colors.index(c) for c in prog)
pos = total = 0
for _ in range(len(prog)):
    for d in range(6, 0, -1):     # 6 = same color again, a full lap
        t = (pos + d) % 6
        if left[t]:
            break
    left[t] -= 1
    total += d
    pos = t
print("part 2:", total)
