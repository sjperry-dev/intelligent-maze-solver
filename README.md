# Walk past the six

The first item on the route is worth six and weighs three. With four units of space, walking straight past it lets you collect two fives instead.

![Ten moves from S via A, B and C to E](route.svg)

| Item | Weight | Value |
| --- | ---: | ---: |
| A | 3 | 6 |
| B | 2 | 5 |
| C | 2 | 5 |

Run `python route.py` with Python 3.10+ and watch the last column. It stays empty at A. Try `python route.py --capacity 5` and A goes in the bag. The path can be identical while the answer changes. Each successful run redraws route.svg. Run `python -m unittest -v` for the tests.

## What changed from my original solver?

At RMIT I worked on recursive and memoised knapsack and an explorer that discounted the cost of promising cells and penalised revisits. The awkward bit was estimating the value of an unseen square. If every unseen square has the same estimate, it tells you very little about which direction to go.

This follow-up asks a different question. With the map and values known, how much can you take to the exit in a fixed number of moves? It's a new AI-assisted reference implementation for small examples. The university framework and assessment solution are excluded.

[The queue](route.py) holds a position **and** the set of items carried. A later visit with the same set cannot improve the answer because all moves cost one and the first visit leaves at least as many moves. A different bag makes it worth checking the same square again. The test with an item down a dead end relies on this.

The first exit ends that walk. Among equally valuable walks the shortest wins. There are up to V × 2^k states for V open squares and k items, with additional copying and storage costs for the sets. This becomes expensive long before an ordinary shortest-path search does.
