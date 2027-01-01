import random
import unittest

from helpers import load

algo = load("DivideAndConquer/BinarySearch/BinarySearchAlgo.py")


class BinarySearchTests(unittest.TestCase):
    def test_finds_present_and_missing_values(self):
        random.seed(1)
        for _ in range(500):
            array = random.sample(range(100), random.randint(0, 20))
            target = random.randrange(100)
            expected = sorted(array).index(target) if target in array else -1
            for search in (algo.binary_search_iter, algo.binary_search_recur):
                self.assertEqual(search(array, 0, len(array) - 1, target), expected)
