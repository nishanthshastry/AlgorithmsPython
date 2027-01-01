# Algorithms Code in Python

## Objectives
- Categorize algorithm techniques.
- Provide detailed outline of the Algorithm techniques
    - Provide pseudo-code of the algorithm
    - Provide the code in python applying Python and OOPs concepts
    - Provide example runs

## Why this repository

Knowing a technique is more useful than memorising single solutions. This repository is a study reference that groups algorithms by technique, so you can see what problems in a group have in common and when each approach applies. Every finished algorithm explains why it is needed, walks through a small example, gives pseudo-code and complexity, and includes runnable Python.

## Techniques

| Technique | Core idea | Use it when | Progress |
|---|---|---|---|
| [Divide and Conquer](DivideAndConquer/README.md) | Split into independent parts, solve each, combine | Sub-problems do not overlap | 6 of 6 |
| [Dynamic Programming](DynamicProgramming/README.md) | Solve each sub-problem once and store the result | Sub-problems repeat | 3 of 20 |

## Algorithms

### Divide and Conquer
- [Binary Search](DivideAndConquer/BinarySearch/README.md): find a value in sorted data quickly
- [Merge Sort](DivideAndConquer/MergeSort/README.md): stable sorting with guaranteed O(n log n)
- [Quick Sort](DivideAndConquer/QuickSort/README.md): fast in-place sorting
- [Strassen's Matrix Multiplication](DivideAndConquer/StrassensMatrixMultiplication/README.md): multiply large matrices with fewer multiplications
- [Karatsuba Algorithm](DivideAndConquer/KaratsubaAlgorithm/README.md): multiply very large numbers
- [Closest Pair of Points](DivideAndConquer/ClosestPairofPoints/README.md): find the two nearest points

### Dynamic Programming
- [Fibonacci Sequence](DynamicProgramming/BasicDP/Fibonacci/README.md): the first example of storing results
- [Climbing Stairs](DynamicProgramming/BasicDP/ClimbingStairs/README.md): count the ways to reach the top
- [House Robber](DynamicProgramming/BasicDP/HouseRobber/README.md): choose the best non-neighbouring values

## Getting started

You need Python 3. Strassen's Matrix Multiplication also needs NumPy (`pip install numpy`).

Each algorithm folder is self-contained. Run it from inside the folder:

```bash
cd DivideAndConquer/BinarySearch
python3 main.py
```

## Checks

Two GitHub workflows run on every push and pull request:

- **Structure**: every algorithm folder has its code, `main.py`, a complete `README.md`, a test file and a link from the technique README, and no README link is broken.
- **Tests**: every algorithm is compared with known answers, and every `main.py` starts and exits cleanly.

To add an algorithm, include the files above and `tests/test_<FolderName>.py`. To run the checks locally:

```bash
pip install -r requirements.txt
python3 .github/scripts/check_structure.py
python3 -m unittest discover -s tests
```

## How to study an algorithm

1. Read why it matters and try to solve the problem yourself.
2. Follow the walkthrough by hand.
3. Compare the pseudo-code with the Python code.
4. Run `main.py` with your own inputs, including unusual ones.

## License

See [LICENSE](LICENSE).
