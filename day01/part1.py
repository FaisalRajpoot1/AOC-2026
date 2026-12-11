# day 1 - part 1

from collections import Counter
from pathlib import Path

# Put the path of your input file here.
INPUT_PATH = "/content/day1-part1.txt"


def solve(text):
    """Return (answer, top3) where top3 is a list of (id, count)."""
    counts = Counter(int(line) for line in text.split())
    if len(counts) < 3:
        raise ValueError(f"need at least 3 different IDs, found {len(counts)}")

    ranked = counts.most_common()
    top3 = ranked[:3]

    # The puzzle does not say what to do on a tie, so warn if one changes the answer.
    if len(ranked) > 3 and ranked[3][1] == ranked[2][1]:
        tied = [id_ for id_, n in ranked if n == ranked[2][1]]
        print(f"WARNING: tie for 3rd place between IDs {tied}; the answer may be wrong.")

    answer = 1
    for id_, _ in top3:
        answer *= id_
    return answer, top3


path = Path(INPUT_PATH)
if not path.is_file():
    raise FileNotFoundError(f"File not found: {path}")

text = path.read_text()
if not text.strip():
    raise ValueError(f"{path} is empty. Paste your puzzle input into it.")

answer, top3 = solve(text)
print(f"Input file: {path}")
for id_, n in top3:
    print(f"  ID {id_} appears {n} times")
print(f"Answer: {answer}")
