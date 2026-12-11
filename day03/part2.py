# day 3 - part 2

path = "/content/day3-part1.txt"

with open(path) as f:
    grid = [line.strip() for line in f if line.strip()]

trees = sorted((r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#")
tree_set = set(trees)

part1 = part2 = 0
for i, (r1, c1) in enumerate(trees):
    for r2, c2 in trees[i + 1:]:
        dr, dc = r2 - r1, c2 - c1
        # only use sides that point down-right, so each square is counted once
        if dc <= 0:
            continue
        # turn the side 90 degrees to get the other two corners
        if (r1 + dc, c1 - dr) in tree_set and (r2 + dc, c2 - dr) in tree_set:
            part2 += 1
            if dr == 0:   # flat side, so it's a normal grid-aligned square
                part1 += 1

print("part 1:", part1)
print("part 2:", part2)
