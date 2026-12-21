# Why did both knapsack solvers take 27 minutes?

Sam Perry · [Run the current maze example](README.md)

At 28 items, both versions of the original program took about 13 seconds. At 32 items, both took nearly 27 minutes. I was changing how the program chose what to carry, but the timer was running while it worked out how to visit everything as well.

## What I measured

I wrote a script to change the item count, select a knapsack solver and time a run of the program. These are the saved timings, rounded to two decimal places. The script launched a new Python process for each run.

| Available items | Recursive (s) | Memoised (s) |
| ---: | ---: | ---: |
| 4 | 1.43 | 1.30 |
| 8 | 1.57 | 1.58 |
| 12 | 1.73 | 1.74 |
| 16 | 2.36 | 2.33 |
| 24 | 4.13 | 4.07 |
| 28 | 13.38 | 12.87 |
| 32 | 1,623.89 | 1,603.14 |

The script for this series fixed capacity at 15 on a 10 × 10 maze. My original report also discussed runs at other capacities. The saved CSV only records solver, item count and elapsed time, so I've kept this series separate.

## Choosing the items and visiting them

My recursive knapsack solver compared the value of taking an item with the value of leaving it. Two different sets of earlier choices can leave exactly the same capacity and the same items to consider. The memoised version kept the answer for that combination.

The table had a drawback. Even if the recursion skipped most of the possible capacities, I still allocated a row for each item and a column for every capacity. For *n* items and integer capacity *W*, that's O(nW) space.

Once the items were chosen, the route code in the supplied framework found paths between the entrance, the selected items and the exit. It then tried every order in which it could visit those items. If eight items fit, there are 40,320 orders. If ten fit, there are 3,628,800. The number that **fit** matters more to this step than the number available.

This is a plausible explanation for the jump. I didn't log the number selected or time the stages separately. I also only have one observation per combination. At 32 items the difference between the two times was about 1.3%, which isn't enough evidence to rank the knapsack implementations. I'd time selection, pathfinding and ordering separately and repeat each configuration across several seeds.

## When the items are hidden

In a separate part of the project I tried to guide the explorer with the total value still out there, divided by the number of unexplored squares. That gives every unseen square the same estimate. It can make exploring attractive, but it doesn't tell you whether to turn left or right.

I also tried to penalise revisits. Looking back, I was using the set of squares already processed in a shortest-path search to decide when to apply the penalty. A square processed by the search isn't necessarily somewhere the explorer has walked. I'd keep those two histories separate.

## A small case where I can check the answer

The [current planner](route.py) has a different job. It can see the items, it can leave them on the ground, and reaching the exit ends the walk. I ran it with a ten-move limit and changed only the capacity.

| Capacity | Bag at exit | Value |
| ---: | :--- | ---: |
| 0–1 | Empty | 0 |
| 2 | C | 5 |
| 3 | A | 6 |
| 4 | B, C | 10 |
| 5–6 | A, C | 11 |
| 7 | A, B, C | 16 |

All seven units of weight lie along one ten-move route. The interesting change is what gets left behind. With capacity five, A and B would also score eleven. The table shows the solution the program returned.

Run `python route.py --steps 10 --capacity 4` and vary the capacity to reproduce the table. For *k* items there can be up to 2ᵏ different bags at each square. A breadth-first search can discard a later arrival with the same bag because every move costs one. That's useful on this map and expensive on a large one.

The first table is historical. The second comes from the new, AI-assisted portfolio example. The RMIT framework, assessment instructions and original submission are excluded.
