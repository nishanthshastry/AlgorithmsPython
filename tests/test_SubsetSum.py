import itertools
import random
import unittest

from helpers import load

algo = load("DynamicProgramming/KnapsackPattern/SubsetSum/SubsetSumAlgo.py")


def brute_force(numbers, target):
    return any(sum(chosen) == target
               for size in range(len(numbers) + 1)
               for chosen in itertools.combinations(numbers, size))


class SubsetSumTests(unittest.TestCase):
    def test_all_approaches(self):
        random.seed(1)
        for _ in range(1000):
            numbers = [random.randint(0, 15) for _ in range(random.randint(0, 9))]
            target = random.randint(0, 50)
            expected = brute_force(numbers, target)
            for solve in (algo.subset_sum_recursive, algo.subset_sum_memo, algo.subset_sum_tab):
                self.assertEqual(solve(numbers, target), expected)
