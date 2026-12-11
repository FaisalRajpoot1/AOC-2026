# day 4 - part 2

path = "/content/day4-part1.txt"

with open(path) as f:
    codes = f.read().split()

big = "".join(codes)   # turns out it was one long barcode all along


def fits(code, n):
    # every n-th color comes from the same instruction, so they can't clash
    for start in range(n):
        seen = set(code[start::n]) - {"?"}
        if len(seen) > 1:
            return False
    return True


def shortest(code):
    n = 1
    while not fits(code, n):
        n += 1
    return n


print("part 1:", sum(shortest(code) for code in codes))
print("part 2:", shortest(big))
