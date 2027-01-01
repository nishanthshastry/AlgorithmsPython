import unittest

from helpers import load

algo = load("DynamicProgramming/BasicDP/Fibonacci/FibonacciAlgo.py")


class FibonacciTests(unittest.TestCase):
    def test_all_approaches(self):
        a, b = 0, 1
        for n in range(21):
            for fib in (algo.fib_recursive, algo.fib_memo, algo.fib_tab):
                self.assertEqual(fib(n), a)
            a, b = b, a + b
