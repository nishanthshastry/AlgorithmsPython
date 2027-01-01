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
| [Dynamic Programming](DynamicProgramming/README.md) | Solve each sub-problem once and store the result | Sub-problems repeat | 7 of 20 |
| [Greedy Algorithms](GreedyAlgorithms/README.md) | Take the best choice now | A local best choice is safe | 0 of 4 (planned) |
| [Backtracking](Backtracking/README.md) | Try, check, and undo | You search for arrangements that obey rules | 0 of 5 (planned) |
| [Graph Algorithms](GraphAlgorithms/README.md) | Explore vertices and edges | Data is a network of links | 0 of 8 (planned) |
| [Branch and Bound](BranchAndBound/README.md) | Skip branches that cannot win | You need the best of very many choices | 0 of 3 (planned) |
| [String Matching](StringMatching/README.md) | Find a pattern in text | You search text | 0 of 3 (planned) |

## Roadmap

Work continues in this order:

1. **Now**: Dynamic Programming, starting with String DP (Longest Common Subsequence is next)
2. **Then**: the rest of Dynamic Programming (Grid, Sequence and Advanced DP)
3. **Later**: Greedy Algorithms, Backtracking, Graph Algorithms, Branch and Bound, String Matching

## Algorithms

All 49 algorithms, finished and planned. A link means the code and notes are ready.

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
- [0/1 Knapsack](DynamicProgramming/KnapsackPattern/ZeroOneKnapsack/README.md): get the most value within a weight limit
- [Unbounded Knapsack](DynamicProgramming/KnapsackPattern/UnboundedKnapsack/README.md): the same, with items that can be reused
- [Subset Sum Problem](DynamicProgramming/KnapsackPattern/SubsetSum/README.md): check whether some numbers add up to a target
- [Partition Equal Subset Sum](DynamicProgramming/KnapsackPattern/PartitionEqualSubsetSum/README.md): split numbers into two halves with equal sums

Planned, String DP:
- Longest Common Subsequence (LCS)
- Longest Common Substring
- Edit Distance (Levenshtein Distance)
- Palindrome Partitioning

Planned, Grid / Matrix DP:
- Unique Paths
- Minimum Path Sum
- Maximum Path Sum

Planned, Sequence DP:
- Longest Increasing Subsequence (LIS)
- Maximum Subarray (Kadane’s Algorithm)

Planned, Advanced DP:
- Matrix Chain Multiplication
- Coin Change
- Rod Cutting Problem
- Longest Palindromic Subsequence

### [Greedy Algorithms](GreedyAlgorithms/README.md) (planned)
- Activity Selection
- Fractional Knapsack
- Huffman Coding
- Job Sequencing with Deadlines

### [Backtracking](Backtracking/README.md) (planned)
- Permutations and Combinations
- N-Queens
- Sudoku Solver
- Rat in a Maze
- Graph Coloring

### [Graph Algorithms](GraphAlgorithms/README.md) (planned)
- Breadth-First Search
- Depth-First Search
- Topological Sort
- Dijkstra's Algorithm
- Bellman-Ford Algorithm
- Floyd-Warshall Algorithm
- Kruskal's Algorithm
- Prim's Algorithm

### [Branch and Bound](BranchAndBound/README.md) (planned)
- 0/1 Knapsack (Branch and Bound)
- Travelling Salesman Problem
- Job Assignment Problem

### [String Matching](StringMatching/README.md) (planned)
- Naive String Search
- Rabin-Karp Algorithm
- Knuth-Morris-Pratt (KMP) Algorithm

## Getting started

You need Python 3. Strassen's Matrix Multiplication also needs NumPy (`pip install numpy`).

Each algorithm folder is self-contained. Run it from inside the folder:

```bash
cd DivideAndConquer/BinarySearch
python3 main.py
```

## Checks

Two GitHub workflows run on every push and pull request. They check only the algorithms that were added or modified:

- **Structure**: the changed algorithm folder has its code, `main.py`, a complete `README.md`, a test file and a link from the technique README. README links are checked across the repository.
- **Tests**: the changed algorithm is compared with known answers, and its `main.py` starts and exits cleanly.

To check every algorithm, start a workflow by hand from the Actions tab.

To add an algorithm, include the files above and `tests/test_<FolderName>.py`. To run the checks locally:

```bash
pip install -r requirements.txt
python3 .github/scripts/check_structure.py
python3 -m unittest discover -s tests
```

Locally, these check every algorithm.

## Page layout

Technique pages have these sections: How it works, When to use it, Algorithms, Study order.

Algorithm pages have these sections: Why it matters, How it works, Algorithm, Complexity, Walkthrough, Things to know, Example Run, Example of error handling, and References where needed.

## How to study an algorithm

1. Read why it matters and try to solve the problem yourself.
2. Follow the walkthrough by hand.
3. Compare the pseudo-code with the Python code.
4. Run `main.py` with your own inputs, including unusual ones.

## License

See [LICENSE](LICENSE).
