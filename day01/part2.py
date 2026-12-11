# day 1 - part 2

from collections import Counter
from math import prod

path = "/content/day1-part1.txt"

with open(path) as f:
    nums = [int(line) for line in f if line.strip()]

cnt = Counter(nums)
order = cnt.most_common()   # most common first

print("part 1:", prod(n for n, _ in order[:3]))

least = order[-3:]
# if the 4th least common has the same count as the 3rd, the answer is ambiguous
if len(order) > 3 and order[-4][1] == least[0][1]:
    print("tie at the cutoff:", order[-4], least[0])
print("part 2:", prod(n for n, _ in least))
