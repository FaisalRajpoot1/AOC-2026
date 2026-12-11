# day 10 - part 2

import heapq
from collections import deque
from functools import cache
from math import prod

path = "/content/day10-part1.txt"

with open(path) as f:
    regions = f.read().strip().split("\n\n")

moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def free(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[r]) and grid[r][c] != "#"


def steps_from(grid, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            if free(grid, nr, nc) and (nr, nc) not in dist:
                dist[nr, nc] = dist[r, c] + 1
                q.append((nr, nc))
    return dist


def one_at_a_time(grid, robots, shelters):
    # part 1: cheapest way to give each robot its own shelter. "taken" is a bitmask of used shelters
    far = []
    for robot in robots:
        dist = steps_from(grid, robot)
        far.append([dist.get(s, float("inf")) for s in shelters])

    @cache
    def best(i, taken):
        if i == len(robots):
            return 0
        return min(far[i][j] + best(i + 1, taken | 1 << j)
                   for j in range(len(shelters)) if not taken >> j & 1)

    return best(0, 0)


def all_at_once(grid, robots):
    # part 2: every robot is walled off in its own little maze with one shelter in it,
    # so they never bump into each other. find each robot's shelter and how far every cell is from it
    homes = []
    for robot in robots:
        maze = steps_from(grid, robot)
        homes.append(next(p for p in maze if grid[p[0]][p[1]] == "S"))
    to_home = [steps_from(grid, home) for home in homes]

    def guess(state):
        # every instruction moves a robot at most one step, so the robot that's
        # furthest from home tells us the fewest instructions we still need
        return max(to_home[i][p] for i, p in enumerate(state))

    # a* search over where all the robots are at once
    start = tuple(robots)
    goal = tuple(homes)
    best = {start: 0}
    heap = [(guess(start), 0, start)]
    while heap:
        _, n, state = heapq.heappop(heap)
        if state == goal:
            return n
        if n > best[state]:
            continue
        for dr, dc in moves:
            # a robot that would walk into a wall just stays put
            new = tuple((r + dr, c + dc) if free(grid, r + dr, c + dc) else (r, c) for r, c in state)
            if n + 1 < best.get(new, float("inf")):
                best[new] = n + 1
                heapq.heappush(heap, (n + 1 + guess(new), n + 1, new))


part1 = []
part2 = []
for region in regions:
    grid = region.split("\n")
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    shelters = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "S"]
    part1.append(one_at_a_time(grid, robots, shelters))
    part2.append(all_at_once(grid, robots))

print("part 1:", part1, prod(part1))
print("part 2:", part2, prod(part2))
