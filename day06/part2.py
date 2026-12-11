# day 6 - part 2

from collections import defaultdict, deque

path = "/content/day6-part1.txt"

# where lights 1, 2 and 3 have to end up
want = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
target = 2026

links = defaultdict(set)
with open(path) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        a, rest = line.split("-")
        for b in rest.split(","):
            links[int(a)].add(int(b))
            links[int(b)].add(int(a))


def steps_from(start):
    dist = {start: 0}
    q = deque([start])
    while q:
        a = q.popleft()
        for b in links[a]:
            if b not in dist:
                dist[b] = dist[a] + 1
                q.append(b)
    return dist


# corners are the only lights with just two wires
corners = [a for a in links if len(links[a]) == 2]
from_corner = [steps_from(c) for c in corners]

# part 1: the middle light is the same number of steps away from all four corners
middle = [a for a in links if len({d[a] for d in from_corner}) == 1]
print("part 1:", *middle)

# part 2: lay the grid flat with the first corner at 0,0 and a neighbouring corner at side,0
da = from_corner[0]
side = min(da[c] for c in corners[1:])
db = from_corner[next(i for i, c in enumerate(corners) if da[c] == side)]

spot = {}
for light in links:
    spot[light] = ((da[light] - db[light] + side) // 2, (da[light] + db[light] - side) // 2)


def place(light, swap, sx, sy):
    x, y = spot[light]
    if swap:
        x, y = y, x
    return sx * x, sy * y


# try all 8 ways to flip and turn the grid, and keep the one where 1, 2 and 3 line up
for swap in (False, True):
    for sx in (1, -1):
        for sy in (1, -1):
            x, y = place(1, swap, sx, sy)
            dx, dy = want[1][0] - x, want[1][1] - y
            if all(place(k, swap, sx, sy) == (want[k][0] - dx, want[k][1] - dy) for k in want):
                x, y = place(target, swap, sx, sy)
                print("part 2:", f"{x + dx},{y + dy}")
