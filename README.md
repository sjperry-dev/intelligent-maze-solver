# Picking up items on the way out of a maze

Give the bag a capacity of four and the solver walks straight past A. Give it five and it picks A up. The interesting bit is that it takes exactly the same route both times.

![The ten-step route from S through A, B and C to the exit E](route.svg)

| Item | Weight | Value |
| --- | ---: | ---: |
| A | 3 | 6 |
| B | 2 | 5 |
| C | 2 | 5 |

A is worth the most on its own. With four units of space, taking it leaves you with one spare and nothing else fits. B and C together are worth ten. With five units you can take A and one of the others for eleven.

## Try changing the capacity

You'll need Python 3.10 or later. The last column shows what's in the bag after each move.

```sh
python route.py
python route.py --capacity 5
python route.py --steps 9
python -m unittest -v
```

Nine moves won't get you out. Each successful run updates [route.svg](route.svg), so the last example leaves the previous drawing in place.

## Keeping track of where I've been

My original RMIT project involved recursive and memoised knapsack solvers and an explorer that didn't know where the items were. I tried reducing the cost of visiting promising squares and adding a penalty for going back over old ground. The problem was that if every unseen square had the same estimated value, it didn't help much with choosing a direction.

For this follow-up I used AI assistance to build a small example where all the items are visible. That gives me a way to work out the best possible haul for a fixed number of moves.

[The breadth-first search](route.py) remembers the square and the contents of the bag. If I walk down a dead end and come back with an item, I'm back on the same square but I've got a different set of choices. There's a [test for that case](test_route.py).

With the same bag on the same square, the earlier visit always leaves at least as many moves. That's safe to assume here because each move costs one. Reaching the exit ends the walk. The main limitation is the number of possible bags. With *k* items there can be up to 2ᵏ combinations per square.
