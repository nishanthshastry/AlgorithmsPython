import itertools
import random
import unittest

from helpers import load

algo = load("DynamicProgramming/KnapsackPattern/UnboundedKnapsack/UnboundedKnapsackAlgo.py")


def brute_force(weights, values, capacity):
    # Try every count of every item.
    ranges = [range(capacity // weight + 1) for weight in weights]
    return max(sum(n * value for n, value in zip(counts, values))
               for counts in itertools.product(*ranges)
               if sum(n * weight for n, weight in zip(counts, weights)) <= capacity)


class UnboundedKnapsackTests(unittest.TestCase):
    def test_all_approaches(self):
        random.seed(1)
        for _ in range(500):
            n = random.randint(0, 4)
            weights = [random.randint(1, 8) for _ in range(n)]
            values = [random.randint(0, 30) for _ in range(n)]
            capacity = random.randint(0, 16)
            expected = brute_force(weights, values, capacity)
            for solve in (algo.knapsack_recursive, algo.knapsack_memo, algo.knapsack_tab):
                self.assertEqual(solve(weights, values, capacity), expected)
