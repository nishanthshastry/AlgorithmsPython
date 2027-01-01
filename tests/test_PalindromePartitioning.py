import itertools
import random
import unittest

from helpers import load

algo = load("DynamicProgramming/StringDP/PalindromePartitioning/PalindromePartitioningAlgo.py")


def brute_force(text):
    # try 0 cuts, then 1, and so on, in every position
    for count in range(len(text)):
        for cuts in itertools.combinations(range(1, len(text)), count):
            ends = [0, *cuts, len(text)]
            pieces = [text[a:b] for a, b in zip(ends, ends[1:])]
            if all(piece == piece[::-1] for piece in pieces):
                return count
    return 0


class PalindromePartitioningTests(unittest.TestCase):
    def test_all_approaches(self):
        random.seed(1)
        for _ in range(500):
            text = "".join(random.choices("ABC", k=random.randint(0, 10)))
            expected = brute_force(text)
            for solve in (algo.cuts_recursive, algo.cuts_memo, algo.cuts_tab):
                self.assertEqual(solve(text), expected)
