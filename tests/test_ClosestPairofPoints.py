import itertools
import math
import random
import unittest

from helpers import load

algo = load("DivideAndConquer/ClosestPairofPoints/ClosestPairofPoints.py")


class ClosestPairTests(unittest.TestCase):
    def test_matches_brute_force(self):
        random.seed(1)
        for _ in range(500):
            points = [(random.randint(0, 50), random.randint(0, 50))
                      for _ in range(random.randint(2, 20))]
            expected = min(math.dist(p, q) for p, q in itertools.combinations(points, 2))
            distance, pair = algo.closest_pair(points)
            self.assertAlmostEqual(distance, expected)
            self.assertAlmostEqual(math.dist(*pair), expected)
