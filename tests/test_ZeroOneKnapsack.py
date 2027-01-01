import itertools
import random
import unittest

from helpers import load

algo = load("DynamicProgramming/KnapsackPattern/ZeroOneKnapsack/ZeroOneKnapsackAlgo.py")


def brute_force(weights, values, capacity):
    items = list(zip(weights, values))
    return max(sum(value for _, value in chosen)
               for size in range(len(items) + 1)
               for chosen in itertools.combinations(items, size)
               if sum(weight for weight, _ in chosen) <= capacity)


class ZeroOneKnapsackTests(unittest.TestCase):
    def test_all_approaches(self):
        random.seed(1)
        for _ in range(500):
            n = random.randint(0, 9)
            weights = [random.randint(0, 15) for _ in range(n)]
            values = [random.randint(0, 50) for _ in range(n)]
            capacity = random.randint(0, 40)
            expected = brute_force(weights, values, capacity)
            for solve in (algo.knapsack_recursive, algo.knapsack_memo, algo.knapsack_tab):
                self.assertEqual(solve(weights, values, capacity), expected)
