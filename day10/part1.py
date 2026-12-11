# day 10 - part 1

from collections import deque
from functools import cache
from math import prod

path = "/content/day10-part1.txt"

with open(path) as f:
    regions = f.read().strip().split("\n\n")


def steps_from(grid, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != "#":
                if (nr, nc) not in dist:
                    dist[nr, nc] = dist[r, c] + 1
                    q.append((nr, nc))
    return dist


answers = []
for region in regions:
    grid = region.split("\n")
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    shelters = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "S"]

    # how far every robot is from every shelter
    far = []
    for robot in robots:
        dist = steps_from(grid, robot)
        far.append([dist.get(s, float("inf")) for s in shelters])

    # robots can't walk through each other, but they all look the same, so when one
    # is in the way it can just take over the trip. that means we only need the
    # cheapest way to give each robot its own shelter. "taken" is a bitmask of used shelters
    @cache
    def best(i, taken):
        if i == len(robots):
            return 0
        return min(far[i][j] + best(i + 1, taken | 1 << j)
                   for j in range(len(shelters)) if not taken >> j & 1)

    answers.append(best(0, 0))

print(answers)
print(prod(answers))
