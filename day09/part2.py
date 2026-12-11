# day 9 - part 2

path = "/content/day9-part1.txt"

with open(path) as f:
    board = [line.strip() for line in f if line.strip()]

shapes = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}
cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
step = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
back = {"U": "D", "D": "U", "L": "R", "R": "L"}

# for every trace, the shapes it could still be
maybe = {}
for r, row in enumerate(board):
    for c, ch in enumerate(row):
        if ch == ".":
            maybe[r, c] = set(shapes)
        elif ch != "#":
            maybe[r, c] = {ch}


def next_to(p, d):
    return p[0] + step[d][0], p[1] + step[d][1]


def answers(p, d):
    # could the neighbour in direction d link back to us? gives {True}, {False} or both
    q = next_to(p, d)
    if q not in maybe:   # edge of the board or an obstruction
        return {False}
    return {back[d] in shapes[s] for s in maybe[q]}


def narrow(todo):
    # keep throwing out shapes that don't fit the neighbours until nothing changes
    while todo:
        p = todo.pop()
        keep = {s for s in maybe[p] if all((d in shapes[s]) in answers(p, d) for d in "UDLR")}
        if keep != maybe[p]:
            maybe[p] = keep
            todo += [next_to(p, d) for d in "UDLR" if next_to(p, d) in maybe]


def sure(p):
    # directions this trace links to whatever shape it ends up being
    return [d for d in "UDLR" if all(d in shapes[s] for s in maybe[p])]


def print_time():
    total = 0
    for (r, c), options in maybe.items():
        if len(options) == 1:
            (s,) = options
            total += cost[s] * (1 + r + 1000 * c)
    return total


narrow(list(maybe))
print("part 1:", print_time())

# part 2: it all has to be one big loop, so the two ends of a piece of wire
# can't be joined to each other unless that piece already covers the whole board
while True:
    seen = set()
    changed = []
    for p in maybe:
        if p in seen:
            continue
        piece = [p]
        seen.add(p)
        for u in piece:   # the list grows while we walk it
            for d in sure(u):
                v = next_to(u, d)
                if v not in seen:
                    seen.add(v)
                    piece.append(v)
        ends = [u for u in piece if len(sure(u)) < 2]
        if len(ends) == 2 and len(piece) < len(maybe):
            a, b = ends
            for d in "UDLR":
                if next_to(a, d) == b:
                    fewer = {s for s in maybe[a] if d not in shapes[s]}
                    if fewer != maybe[a]:
                        maybe[a] = fewer
                        changed += [a] + [next_to(a, e) for e in "UDLR" if next_to(a, e) in maybe]
    if not changed:
        break
    narrow(changed)

if any(len(v) != 1 for v in maybe.values()):
    print("some traces are still not worked out, this needs guessing")
print("part 2:", print_time())
