import random
import unittest

from helpers import load

algo = load("DynamicProgramming/BasicDP/HouseRobber/HouseRobberAlgo.py")


def brute_force(houses):
    # Each bit of mask marks a robbed house; skip masks with neighbouring bits.
    return max(sum(money for i, money in enumerate(houses) if mask >> i & 1)
               for mask in range(1 << len(houses)) if not mask & (mask >> 1))


class HouseRobberTests(unittest.TestCase):
    def test_all_approaches(self):
        random.seed(1)
        for _ in range(300):
            houses = [random.randint(0, 50) for _ in range(random.randint(0, 10))]
            for rob in (algo.rob_recursive, algo.rob_memo, algo.rob_tab):
                self.assertEqual(rob(houses), brute_force(houses))
