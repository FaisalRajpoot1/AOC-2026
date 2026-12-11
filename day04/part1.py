# day 4 - part 1

path = "/content/day4-part1.txt"

with open(path) as f:
    codes = [line.strip() for line in f if line.strip()]


def fits(code, n):
    # every n-th color comes from the same instruction, so they can't clash
    for start in range(n):
        seen = set(code[start::n]) - {"?"}
        if len(seen) > 1:
            return False
    return True


total = 0
for code in codes:
    n = 1
    while not fits(code, n):
        n += 1
    total += n

print(total)
