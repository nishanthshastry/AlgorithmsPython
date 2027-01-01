import unittest

import numpy as np

from helpers import load

algo = load("DivideAndConquer/StrassensMatrixMultiplication/StrassensMatrixMultiplicationAlgo.py")


class StrassenTests(unittest.TestCase):
    def test_matches_numpy(self):
        rng = np.random.default_rng(1)
        for size in range(1, 10):
            a = rng.integers(-20, 20, (size, size))
            b = rng.integers(-20, 20, (size, size))
            np.testing.assert_array_equal(algo.strassen_multiply(a, b), a @ b)
