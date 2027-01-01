import random
import unittest

from helpers import load

algo = load("DivideAndConquer/KaratsubaAlgorithm/KaratsubaAlgorithmAlgo.py")


class KaratsubaTests(unittest.TestCase):
    def test_matches_multiplication(self):
        random.seed(1)
        for _ in range(500):
            x, y = random.randint(-10**30, 10**30), random.randint(-10**30, 10**30)
            self.assertEqual(algo.karatsuba_Optimized(x, y), x * y)
            self.assertEqual(algo.karatsuba(abs(x), abs(y)), abs(x * y))
