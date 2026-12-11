# day 11 - part 1

path = "/content/day11-part1.txt"

with open(path) as f:
    program = [line.strip() for line in f if line.strip()]


def run(acc):
    for line in program:
        do, _, cond = line.partition(" if ")
        if cond:
            _, sign, y = cond.split()   # "acc < 460" -> "<", "460"
            if sign == "<" and not acc < int(y):
                continue
            if sign == ">" and not acc > int(y):
                continue
        if do.startswith("acc = acc + "):
            acc += int(do[len("acc = acc + "):])
        else:
            x = do.split()[2]           # "acc = 1538 - acc" -> "1538"
            acc = int(x) - acc
    return acc


print(run(2026))
