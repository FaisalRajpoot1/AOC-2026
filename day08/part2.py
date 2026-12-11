# day 8 - part 2

from math import isqrt

path = "/content/day8-part1.txt"

with open(path) as f:
    info = dict(line.strip().split(": ") for line in f if line.strip())

seed = info["Seed"]
start = int(info["Password start"])
length = int(info["Password length"])


def letter(p):
    # p counts from 0. keep jumping back to where this letter was copied from
    # until we land inside the seed
    while p >= len(seed):
        q = p - len(seed)                   # how far into the added part we are
        n = (1 + isqrt(1 + 8 * q)) // 2     # the step that added this letter
        k = q - n * (n - 1) // 2            # its spot inside that step's chunk
        p = 2 * n - 2 - k                   # the chunk was reversed, so count back from the end
    return seed[p]


def password(start):
    return "".join(letter(p) for p in range(start - 1, start - 1 + length))


print("part 1:", password(start))
print("part 2:", password(start + 100000000000000))
