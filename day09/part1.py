# day 9 - part 1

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


def answers(r, c, d):
    # could the neighbour in direction d link back to us? gives {True}, {False} or both
    dr, dc = step[d]
    nb = (r + dr, c + dc)
    if nb not in maybe:   # edge of the board or an obstruction
        return {False}
    return {back[d] in shapes[s] for s in maybe[nb]}


todo = list(maybe)
while todo:
    r, c = todo.pop()
    # a shape stays only if every side agrees with what the neighbour can do
    keep = {s for s in maybe[r, c] if all((d in shapes[s]) in answers(r, c, d) for d in "UDLR")}
    if keep != maybe[r, c]:
        maybe[r, c] = keep
        for dr, dc in step.values():
            if (r + dr, c + dc) in maybe:
                todo.append((r + dr, c + dc))

total = 0
for (r, c), options in maybe.items():
    if len(options) == 1:
        (s,) = options
        total += cost[s] * (1 + r + 1000 * c)

print(total)
