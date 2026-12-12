# day 12 - part 2

import heapq
from collections import defaultdict, deque

path = "/content/day12-part1.txt"

layout = {}   # recursive mode: a square of room names
plan = {}     # mundane mode: a square of # and .
name = None
with open(path) as f:
    for line in f:
        line = line.strip()
        if line.startswith("Room"):
            name = line.split('"')[1]
            layout[name], plan[name] = [], []
            rows = layout[name]
        elif line:
            rows.append(line)
        elif name and layout[name]:
            rows = plan[name]   # blank line after the first square, the mundane one comes next

n = len(layout["T"])
m = len(plan["T"])

# T's own layout is level 1, every expansion adds one more level on top
LEVELS = 1 + 8

# the full map is way too big to build, so think in blocks instead.
# a block of level k is a room's layout where every name is a block of level k-1,
# and level 0 is just the mundane room.
# from the outside a block only matters through its doors on the edge, so for every
# block we keep:
#   far[door] = {other door: steps}   only doors that lead to another door
#   gap[door] = where the gap sits in the wall, to check it lines up with the next block
# a door is (side, number along that side)


def walk(g, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < m and g[nr][nc] == "." and (nr, nc) not in dist:
                dist[nr, nc] = dist[r, c] + 1
                q.append((nr, nc))
    return dist


def shortest(graph, start):
    dist = {start: 0}
    heap = [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u].items():
            if d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, v))
    return dist


blocks = {}
for name, g in plan.items():
    found = {}
    for i in range(m):
        if g[0][i] == ".":
            found["U"] = (0, i)
        if g[m - 1][i] == ".":
            found["D"] = (m - 1, i)
        if g[i][0] == ".":
            found["L"] = (i, 0)
        if g[i][m - 1] == ".":
            found["R"] = (i, m - 1)

    gap, far = {}, {}
    for side, start in found.items():
        dist = walk(g, start)
        reach = {(s, 0): dist[cell] for s, cell in found.items() if s != side and cell in dist}
        if reach:
            far[side, 0] = reach
            gap[side, 0] = start[1] if side in "UD" else start[0]
    blocks[name, 0] = (gap, far)

for k in range(1, LEVELS + 1):
    size = n ** (k - 1)   # rooms along one side of a smaller block
    for name, grid in layout.items():
        # put the n x n smaller blocks next to each other, a node is (r, c, side, i)
        graph = defaultdict(dict)
        for r in range(n):
            for c in range(n):
                gap, far = blocks[grid[r][c], k - 1]
                for a, reach in far.items():
                    for b, d in reach.items():
                        graph[(r, c) + a][(r, c) + b] = d

                # one step through the wall into the block on the right or below,
                # but only if the two gaps line up
                if c + 1 < n:
                    right = blocks[grid[r][c + 1], k - 1][0]
                    for (side, i), x in gap.items():
                        if side == "R" and right.get(("L", i)) == x:
                            graph[r, c, "R", i][r, c + 1, "L", i] = 1
                            graph[r, c + 1, "L", i][r, c, "R", i] = 1
                if r + 1 < n:
                    below = blocks[grid[r + 1][c], k - 1][0]
                    for (side, i), x in gap.items():
                        if side == "D" and below.get(("U", i)) == x:
                            graph[r, c, "D", i][r + 1, c, "U", i] = 1
                            graph[r + 1, c, "U", i][r, c, "D", i] = 1

        # doors on the edge of the big block get new numbers
        outer = {}
        for r, c, side, i in graph:
            if side == "U" and r == 0:
                outer[r, c, side, i] = ("U", c * size + i)
            if side == "D" and r == n - 1:
                outer[r, c, side, i] = ("D", c * size + i)
            if side == "L" and c == 0:
                outer[r, c, side, i] = ("L", r * size + i)
            if side == "R" and c == n - 1:
                outer[r, c, side, i] = ("R", r * size + i)

        gap, far = {}, {}
        for start, door in outer.items():
            dist = shortest(graph, start)
            reach = {outer[x]: d for x, d in dist.items() if x in outer and x != start}
            if reach:
                r, c, side, i = start
                far[door] = reach
                gap[door] = blocks[grid[r][c], k - 1][0][side, i]
        blocks[name, k] = (gap, far)

# the whole map is T at the top level: any door on the left to any door on the right
gap, far = blocks["T", LEVELS]
print("part 1:", min(d for (side, i), reach in far.items() if side == "L"
                     for (side2, j), d in reach.items() if side2 == "R"))

# part 2 had no puzzle, the last star was given once all the other stars were done
print("part 2: nothing to solve")
