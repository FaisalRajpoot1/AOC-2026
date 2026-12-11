# day 2 - part 1

path = "/content/day2-part1.txt"

with open(path) as f:
    prog = "".join(f.read().split())

colors = "roygbv"
pos = 0      # start on red
total = 0
for c in prog:
    t = colors.index(c)
    total += (t - pos - 1) % 6 + 1   # 1..6, a full lap if it's the same color
    pos = t

print(total)
