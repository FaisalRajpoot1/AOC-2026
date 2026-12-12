# AOC 2026

My Python solutions for the AOC 2026 puzzles.

Author: Muhammad Faisal

## Layout

Each day has its own folder:

```
day01/
  part1.py   solves part 1
  part2.py   solves part 2 (and prints the part 1 answer too)
day02/
  ...
```

## Running a solution

I run the code in Google Colab.

1. Upload the day's input file in Colab's Files panel. It goes into `/content/`.
2. Paste the code into a cell and run it.

Each file reads its input from a path like `/content/day3-part1.txt`.
To run it on your own computer, change the `path` line at the top of the file.

Almost everything uses only the Python standard library.
Day 7 part 2 also needs `numpy` (Colab already has it).

## Days

| Day | Puzzle | Idea used |
|-----|--------|-----------|
| 1 | Most and least common IDs | Count them with `Counter` |
| 2 | Robot moving round six colors | Simulate it; part 2 picks the longest move each time |
| 3 | Squares of trees | Use every pair of trees as one side of a square |
| 4 | Damaged barcodes | Find the shortest repeat that fits the known colors |
| 5 | Microwave buttons | Search every number the buttons can reach |
| 6 | Tangled grid of lights | Steps from the corners give each light's position |
| 7 | Finding the shovel | Treat every line as an equation and solve them together |
| 8 | Growing password string | Trace each letter back to the seed |
| 9 | Broken circuit board | Rule out shapes until only one fits |
| 10 | Robots to shelters | Cheapest way to give each robot its own shelter; part 2 uses A* search over all robots at once |
| 11 | Warehouse logistics program | Run the program line by line; part 2 works backwards from the answer with ranges of values |
| 12 | Recursive workshop | The map is too big to build, so each block only keeps the steps between its edge doors; part 2 has no puzzle |

## Inputs

Puzzle inputs are not in this repo.
Every player gets their own input, and inputs should not be shared.
