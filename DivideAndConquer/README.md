[Home](../README.md)

# Divide And Conquer

**Status:** 6 of 6 algorithms ready. A link means the code and notes are ready; the others are planned.

**Divide and Conquer** is a problem-solving strategy that splits a problem into smaller independent problems, solves them and joins their answers.

## How it works

- **Divide** Phase : Break the given problem into smaller sub-problems.
- **Conquer** Phase : Solve the smaller sub-problems.
- **Combine** Phase : Use the solutions of smaller sub-problems to find the overall result.

## When to use it

Use Divide and Conquer when a problem splits into **independent** smaller problems of the same kind, and their answers can be joined cheaply. If the smaller problems repeat, see [Dynamic Programming](../DynamicProgramming/README.md) instead.

The running time is usually described by a recurrence, T(n) = a T(n/b) + f(n): a sub-problems, each 1/b of the size, plus f(n) work to divide and combine.

## Algorithms

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| [Binary Search](BinarySearch/README.md) | Find a value in sorted data | Avoids checking every element | O(log n) |
| [Merge Sort](MergeSort/README.md) | Sort a list | Predictable speed, stable | O(n log n) |
| [Quick Sort](QuickSort/README.md) | Sort a list in place | Fast in practice, little extra memory | O(n log n) average, O(n<sup>2</sup>) worst |
| [Strassen's Matrix Multiplication](StrassensMatrixMultiplication/README.md) | Multiply square matrices | Fewer multiplications for large matrices | O(n<sup>2.81</sup>) |
| [Karatsuba Algorithm](KaratsubaAlgorithm/README.md) | Multiply large numbers | Beats long multiplication | O(n<sup>1.585</sup>) |
| [Closest Pair of Points](ClosestPairofPoints/README.md) | Find the two nearest points | Avoids comparing every pair | O(n log n) |

## Study order

Follow the table from top to bottom for searching and sorting first. The last three show how a clever combine step reduces the work.
