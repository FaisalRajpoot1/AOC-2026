# day 6 - part 1

from collections import defaultdict, deque

path = "/content/day6-part1.txt"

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

# the middle light is the same number of steps away from all four corners
middle = [a for a in links if len({d[a] for d in from_corner}) == 1]
print(*middle)
