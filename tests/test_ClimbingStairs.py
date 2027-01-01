import unittest

from helpers import load

algo = load("DynamicProgramming/BasicDP/ClimbingStairs/ClimbingStairsAlgo.py")


def count_paths(n):
    return 1 if n == 0 else sum(count_paths(n - step) for step in (1, 2) if step <= n)


class ClimbingStairsTests(unittest.TestCase):
    def test_all_approaches(self):
        for n in range(18):
            for climb in (algo.climb_recursive, algo.climb_memo, algo.climb_tab):
                self.assertEqual(climb(n), count_paths(n))
