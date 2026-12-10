# Advent of Code 2026 in Python

Each day has a Python module with a function for each part. From the `2026/` directory, to run both parts on your personal input, use `python3 solve.py 1` and change the day number as needed. To try an example, pass a text file as the second argument, such as `python3 solve.py 1 example.txt`. Add `--part 1` or `--part 2` to run a single part. This is useful for examples that only define one target. The solvers use the Python standard library. Personal inputs live in the Git-ignored `inputs/` directory.

## Accepted answers

| Day | Part 1 | Part 2 |
| --- | ---: | ---: |
| [1 · Dusty Shed](#day-1--dusty-shed) | 11420235 | 54025476 |
| [2 · Fulminating Farmland](#day-2--fulminating-farmland) | 3568 | 5845 |
| [3 · Foggy Forest](#day-3--foggy-forest) | 290 | 1115 |
| [4 · Perilous Pier](#day-4--perilous-pier) | 7823 | 1803 |
| [5 · Rhythmic Factory](#day-5--rhythmic-factory) | 19096 | 40829482 |
| [6 · Obscured Airfield](#day-6--obscured-airfield) | 1313 | `46,56` |
| [7 · Lava Flows](#day-7--lava-flows) | `14260,19169` | `14150,13947` |
| [8 · Word Pass](#day-8--word-pass) | `tpnvcjwbjtbvcjtp` | `vbtjwbpnjcjwbpnv` |
| [9 · Peaceful Parlor](#day-9--peaceful-parlor) | 7984704548 | 8771038389 |
| [10 · Icy Expanse](#day-10--icy-expanse) | 57388498944 | 1097652175 |

## Day 1 · Dusty Shed

Count how many times each container ID appears with `Counter`. Sort the distinct IDs by their counts, from rarest to most frequent. Part 1 multiplies the last three IDs in this order. Part 2 multiplies the first three. The counts determine which IDs to choose, but the **IDs themselves** are the factors.

In the example, 57 appears six times, 43 five times, and 76 four times. Their product is **186276**. At the other end, 55, 45, and 78 occur once, twice, and three times, giving **193050**. [Puzzle](https://adventofcode.com/2026/day/1) · [Python](day01.py)

## Day 2 · Fulminating Farmland

Number the six colors from 0 to 5. The total distance traveled also tells us the current color through its remainder modulo six. In Part 1, subtract the current position from the target color index and take the result modulo six. A remainder of zero costs six steps because the robot must reach the **next** waypoint. The five moves in `obbvb` cost 1, 3, 6, 1, and 5 steps, totaling **16**.

For Part 2, every remaining copy of the current color gives the largest possible move, six. Once those copies run out, the color immediately behind the current one on the cycle gives five steps, the next gives four, and so on. Starting at red, this consumes whole groups in the order `r, v, b, g, y, o`, skipping empty groups. In `rybryb`, the resulting order is `rrbbyy` and the distance is **32**. [Puzzle](https://adventofcode.com/2026/day/2) · [Python](day02.py)

## Day 3 · Foggy Forest

Part 1 stores each row as a set of tree columns. Pick two rows separated by `s` cells and intersect their sets. If both `x` and `x + s` appear in that intersection, there are trees at all four corners of a square. On a full 5×5 grid the four possible side lengths give 16, 9, 4, and 1 squares, totaling **30**.

For Part 2, pick a tree and a second tree to its right on the same or a lower row. Their displacement is `(dx, dy)`. Rotate it a quarter turn to get `(-dy, dx)`, then add that vector to each endpoint. If trees occupy both new points, the four trees form a square. Every square has exactly one clockwise-directed edge with `dx > 0` and `dy >= 0`, so this counts each orientation once. A 3×3 grid of trees contains the four unit squares, the outer square, and a diamond joining the four edge midpoints, for **6** in all. [Puzzle](https://adventofcode.com/2026/day/3) · [Python](day03.py)

## Day 4 · Perilous Pier

Suppose the printer repeats a pattern of length `p`. Positions with the same remainder modulo `p` must print the same color. Walk the barcode and record the known color for each slot. A second, different color in that slot rules out `p`. Question marks place no constraint. Try lengths starting at one and stop at the first that works. The last repetition can end halfway through, so the period need not divide the barcode length.

In Part 1, apply this independently to each line and add the minimum lengths. For `?rv`, length one would force red and violet into the same slot. Length two works with the pattern `vr`, which prints `vrv`. For Part 2, join the lines first and run the same check once. A newline no longer resets the printer's position. [Puzzle](https://adventofcode.com/2026/day/4) · [Python](day04.py)

## Day 5 · Rhythmic Factory

Treat each displayed integer as a node and each button as a move to another node. Start a breadth-first search at zero. The first time a value is reached is the fewest presses needed to reach it, and its available next moves depend only on that value. This lets us expand each display once even if several button sequences lead there.

In Part 1, expand three layers and sum every distinct value seen, including intermediate layers. On the example machine, pressing 9, converting to octal, and backspacing visits 9, 11, and 1. The full example reaches 22 values totaling **4268**. In Part 2, a move above 9999 leaves the current display as it was. Skip these moves and search until no new value appears. There are at most 10,000 displays to visit. The example now totals **35332647**. [Puzzle](https://adventofcode.com/2026/day/5) · [Python](day05.py)

## Day 6 · Obscured Airfield

Build an undirected graph from the wire list. A boundary light has fewer than four neighbors. Start a breadth-first search from **all** boundary lights at once. The first time it reaches each light is that light's distance from the nearest edge. The middle of an odd square grid is the unique light farthest from every edge. In the 3×3 example, only light **6** is one step inside the border.

For Part 2, pick two adjacent corners and temporarily label them `(0, 0)` and `(s, 0)`, where `s` is their wire distance. A light at `(x, y)` then has distances `a = x + y` and `b = s - x + y` from those corners. Subtraction gives `x = (a - b + s) / 2`, then `y = a - x`. Try the eight rotations and reflections, translating each so light 1 lands on its given coordinate. Keep the one that also places lights 2 and 3 correctly, and apply it to the target. With the example's anchors, light 7 lands at **12,22**. The personal anchors are supplied in the puzzle text and are recorded in the Python module. [Puzzle](https://adventofcode.com/2026/day/6) · [Python](day06.py)

## Day 7 · Lava Flows

For Part 1, trace the locations needed for `SHOVEL`. An absolute clue gives a coordinate, an offset adds to a known point, and a midpoint averages two points. In the example the shovel lies halfway between `(9960, 13817)` and `(10410, 13777)`, which gives **10185,13797**.

Part 2 asks for the location named `X`. Some points appear in multiple clues, and the personal input reaches a point where reading one clue at a time, even backward, reveals nothing further. Treat each clue as an equation. For example, “M is between A and B” gives `2M - A - B = 0`. An offset from A to B gives `B - A = offset`. Both axes have the same coefficients, so the Python solver eliminates variables for both parts with the same arithmetic, keeping a pair of right-hand-side values.

For a small worked example, suppose `M = (10, 8)` is the midpoint of `A` and `X`, and `X - A = (4, 2)`. The midpoint gives `A + X = (20, 16)`. Add the offset equation to cancel `A`, leaving `2X = (24, 18)`, so **X is at 12,9**. The solver performs this cancellation across all clues, eliminating the requested location last. Python's `Fraction` keeps every division exact. [Puzzle](https://adventofcode.com/2026/day/7) · [Python](day07.py)

## Day 8 · Word Pass

Each step appends a reversed slice of the existing string. To find one password letter, trace its position back to the letter it copied. With seed `abcde`, step 2 appends `cb`. The eighth character is the second letter of that new block, so it comes from the second character of the seed, `b`.

After `k` steps, the appended blocks contain `k(k+1)/2` letters. For each requested position, an integer square root finds the block containing it. If that block was written by step `n`, its first letter came from original position `2n−1` (counting from one). Each step to the right in the block moves one position left in the source. Repeat until the position lies in the seed. Part 2 shifts the start by 100 trillion. The same lookup handles it without storing the intervening letters. In the worked puzzle example, the two passwords are `dceacbed` and `edebcaac`. [Puzzle](https://adventofcode.com/2026/day/8) · [Python](day08.py)

## Day 9 · Peaceful Parlor

For Part 1, give each damaged tile six possible trace shapes. At every shared edge, the two neighboring tiles must agree about whether a wire crosses it. For example, at the board's top-left corner the only available directions are right and down, which forces an `F`. Each time a tile loses a possibility, revisit its neighbors. Once no more shapes can be ruled out, sum the print times of the known tiles, multiplying each base time by `1 + row + 1000 × column` using zero-based coordinates. The first example totals **290521** microseconds.

Part 2 adds a constraint that can rule out shapes even when their neighbors agree. Follow the connections present in every remaining possibility to identify the paths already forced on the board. If a proposed shape joins the ends of one such path, it closes a loop. Reject it whenever any trace would be left outside. Alternate this check with the neighbor checks. For the puzzle boards, these deductions settle every tile. The solver checks that the result is one connected circuit. The first example's completed board takes **662985** microseconds to print. [Puzzle](https://adventofcode.com/2026/day/9) · [Python](day09.py)

## Day 10 · Icy Expanse

Each robot has its own walled-off room. For Part 1, run breadth-first search from each shelter to find the fewest steps from every cell in its room. Individual commands move one robot at a time, so the minimum for the region is the sum of the robots' starting distances. In the first example those distances are 8, 8, and 12, giving **28** commands.

For Part 2, a command moves every robot that can follow it. Store all their positions together as one search state. Each of the four commands produces a possible next state. A wall keeps a robot in place, and a robot can leave a shelter on a later command. Use A* search with the largest remaining individual distance as the lower bound. If any robot still needs eight moves alone, the group needs at least eight broadcasts. The first all-sheltered state removed from the queue therefore gives the minimum. The three example regions need 21, 16, and 34 broadcasts, giving a product of **11424**. [Puzzle](https://adventofcode.com/2026/day/10) · [Python](day10.py)
