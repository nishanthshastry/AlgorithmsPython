import random
import unittest

from helpers import load

algo = load("DynamicProgramming/StringDP/EditDistance/EditDistanceAlgo.py")


def one_edit(text):
    """Every string that is a single edit away from text."""
    for i in range(len(text) + 1):
        for letter in "AB":
            yield text[:i] + letter + text[i:]
            if i < len(text):
                yield text[:i] + letter + text[i + 1:]
        if i < len(text):
            yield text[:i] + text[i + 1:]


def brute_force(first, second):
    # breadth-first search: apply one more edit until second is reached
    reached, edits = {first}, 0
    while second not in reached:
        reached = {new for text in reached for new in one_edit(text)}
        edits += 1
    return edits


class EditDistanceTests(unittest.TestCase):
    def test_all_approaches(self):
        random.seed(1)
        for _ in range(200):
            first = "".join(random.choices("AB", k=random.randint(0, 4)))
            second = "".join(random.choices("AB", k=random.randint(0, 4)))
            expected = brute_force(first, second)
            for solve in (algo.edit_recursive, algo.edit_memo, algo.edit_tab):
                self.assertEqual(solve(first, second), expected)
