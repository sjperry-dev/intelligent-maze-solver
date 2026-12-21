import unittest
from route import MAP, ITEMS, plan


class Planner(unittest.TestCase):
    def test_budget(self):
        self.assertIsNone(plan(MAP, ITEMS, 4, 9))
        for cap, value in [(0, 0), (3, 6), (4, 10), (5, 11), (7, 16)]:
            score, walk = plan(MAP, ITEMS, cap, 12)
            self.assertEqual(score, value)
            self.assertEqual(len(walk), 11)
            for ((a,b), before), ((r,c), after) in zip(walk, walk[1:]):
                self.assertEqual(abs(a-r)+abs(b-c), 1)
                self.assertNotEqual(MAP[r][c], '#')
                self.assertTrue(before <= after <= before | {MAP[r][c]})
                self.assertLessEqual(sum(ITEMS[x][0] for x in after), cap)
            self.assertEqual(score, sum(ITEMS[x][1] for x in walk[-1][1]))

    def test_revisit_junction_without_collecting_twice(self):
        grid = ('S.E', '#A#')
        self.assertEqual(plan(grid, {'A':(1,9)}, 2, 3)[0], 0)
        self.assertEqual(plan(grid, {'A':(1,9)}, 2, 10)[0], 9)

    def test_disconnected(self):
        self.assertIsNone(plan(['S#E'], {}, 0, 100))

    def test_exit_ends_walk(self):
        self.assertEqual(plan(['SEA'], {'A':(1,9)}, 2, 10)[0], 0)

    def test_bad_limits(self):
        with self.assertRaises(ValueError):
            plan(MAP, ITEMS, -1, 10)
