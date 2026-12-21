# Maze routes and knapsack choices

This Python solver finds the most valuable set of items you can carry to the exit in a fixed number of moves. If two walks collect the same value, it takes the shorter one.

[Read the algorithm and timing report](report.md) · [Search implementation](route.py) · [Tests](test_route.py)

![Ten moves from S down to A, across B and C and up to the exit E](route.svg)

Give the bag a capacity of four and the solver walks straight past A. Give it five and it picks A up. It takes exactly the same route both times.

| Item | Weight | Value |
| --- | ---: | ---: |
| A | 3 | 6 |
| B | 2 | 5 |
| C | 2 | 5 |

A is worth the most on its own. With four units of space, taking it leaves you with one spare and nothing else fits. B and C together are worth ten. With five units you can take A and one of the others for eleven.

## Try it

Run these from the repository with Python 3.10 or later. The solver uses the standard library.

```sh
python route.py
python route.py --capacity 5
python route.py --steps 9
python -m unittest -v
```

The last column shows what's in the bag. Look for `BC` and `Value: 10` on the first run, then `AC` and `Value: 11` on the second. Nine moves won't get you out, so the third command exits with a message and leaves the previous drawing in place.

## Why the bag matters

If I walk down a dead end and come back with an item, I'm back on the same square with a different set of choices. The breadth-first search remembers both the square and what I'm carrying. There's a [test for that case](test_route.py).

My original RMIT work included recursive and memoised knapsack solvers and an explorer that didn't know where the items were. I used AI assistance to build this follow-up with a visible map so I could check the best possible result on small examples. The [report](report.md) explains why changing the knapsack algorithm made so little difference to my original timings.
