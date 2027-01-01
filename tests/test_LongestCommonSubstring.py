import random
import unittest

from helpers import load

algo = load("DynamicProgramming/StringDP/LongestCommonSubstring/LongestCommonSubstringAlgo.py")


def brute_force(first, second):
    return max((end - start for start in range(len(first))
                for end in range(start, len(first) + 1)
                if first[start:end] in second), default=0)


class LongestCommonSubstringTests(unittest.TestCase):
    def test_all_approaches(self):
        random.seed(1)
        for _ in range(1000):
            first = "".join(random.choices("ABC", k=random.randint(0, 12)))
            second = "".join(random.choices("ABC", k=random.randint(0, 12)))
            expected = brute_force(first, second)
            for solve in (algo.substring_recursive, algo.substring_memo, algo.substring_tab):
                self.assertEqual(solve(first, second), expected)
