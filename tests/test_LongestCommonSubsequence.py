import itertools
import random
import unittest

from helpers import load

algo = load("DynamicProgramming/StringDP/LongestCommonSubsequence/LongestCommonSubsequenceAlgo.py")


def subsequences(text):
    return {"".join(chosen) for size in range(len(text) + 1)
            for chosen in itertools.combinations(text, size)}


def brute_force(first, second):
    return max(len(common) for common in subsequences(first) & subsequences(second))


class LongestCommonSubsequenceTests(unittest.TestCase):
    def test_all_approaches(self):
        random.seed(1)
        for _ in range(500):
            first = "".join(random.choices("ABC", k=random.randint(0, 8)))
            second = "".join(random.choices("ABC", k=random.randint(0, 8)))
            expected = brute_force(first, second)
            for solve in (algo.lcs_recursive, algo.lcs_memo, algo.lcs_tab):
                self.assertEqual(solve(first, second), expected)
