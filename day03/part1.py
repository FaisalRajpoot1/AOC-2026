# day 3 - part 1

path = "/content/day3-part1.txt"

with open(path) as f:
    grid = [line.strip() for line in f if line.strip()]

trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}
size = max(len(grid), max(len(row) for row in grid))

count = 0
for r, c in trees:
    # treat this tree as the top-left corner and try every side length
    for d in range(1, size):
        if (r, c + d) in trees and (r + d, c) in trees and (r + d, c + d) in trees:
            count += 1

print(count)
