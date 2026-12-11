# day 8 - part 1

path = "/content/day8-part1.txt"

with open(path) as f:
    info = dict(line.strip().split(": ") for line in f if line.strip())

seed = info["Seed"]
start = int(info["Password start"])
length = int(info["Password length"])

s = list(seed)
n = 1
while len(s) < start + length - 1:
    # take n letters starting at the nth one and stick them on the end backwards
    s.extend(reversed(s[n - 1:2 * n - 1]))
    n += 1

print("".join(s[start - 1:start - 1 + length]))
