import random
import unittest

from helpers import load

algo = load("DivideAndConquer/MergeSort/MergeSortAlgo.py")


class MergeSortTests(unittest.TestCase):
    def test_matches_sorted(self):
        random.seed(1)
        for _ in range(500):
            array = [random.randint(-50, 50) for _ in range(random.randint(0, 30))]
            result = array[:]
            algo.merge_sort(result, 0, len(result))
            self.assertEqual(result, sorted(array))
