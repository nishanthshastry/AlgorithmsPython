import itertools
import random
import unittest

from helpers import load

algo = load("DynamicProgramming/KnapsackPattern/PartitionEqualSubsetSum/PartitionEqualSubsetSumAlgo.py")


def brute_force(numbers):
    total = sum(numbers)
    return any(2 * sum(chosen) == total
               for size in range(len(numbers) + 1)
               for chosen in itertools.combinations(numbers, size))


class PartitionEqualSubsetSumTests(unittest.TestCase):
    def test_all_approaches(self):
        random.seed(1)
        for _ in range(1000):
            numbers = [random.randint(0, 15) for _ in range(random.randint(0, 9))]
            expected = brute_force(numbers)
            for solve in (algo.can_partition_recursive, algo.can_partition_memo, algo.can_partition_tab):
                self.assertEqual(solve(numbers), expected)
