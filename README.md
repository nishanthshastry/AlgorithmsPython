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
| [Dynamic Programming](DynamicProgramming/README.md) | Solve each sub-problem once and store the result | Sub-problems repeat | 11 of 20 |
| [Greedy Algorithms](GreedyAlgorithms/README.md) | Take the best choice now | A local best choice is safe | 0 of 4 (planned) |
| [Backtracking](Backtracking/README.md) | Try, check, and undo | You search for arrangements that obey rules | 0 of 5 (planned) |
| [Graph Algorithms](GraphAlgorithms/README.md) | Explore vertices and edges | Data is a network of links | 0 of 8 (planned) |
| [Branch and Bound](BranchAndBound/README.md) | Skip branches that cannot win | You need the best of very many choices | 0 of 3 (planned) |
| [String Matching](StringMatching/README.md) | Find a pattern in text | You search text | 0 of 3 (planned) |

## Roadmap

Work continues in this order:

1. **Now**: Dynamic Programming, working through Grid / Matrix DP (Unique Paths is next)
2. **Then**: the rest of Dynamic Programming (Sequence and Advanced DP)
3. **Later**: Greedy Algorithms, Backtracking, Graph Algorithms, Branch and Bound, String Matching

## Algorithms

17 of 49 algorithms are ready.

### Ready now

Each name opens its explanation, and "Code" opens the Python file.

#### [Divide and Conquer](DivideAndConquer/README.md)

| Algorithm | What it does | Code |
|---|---|---|
| [Binary Search](DivideAndConquer/BinarySearch/README.md) | Find a value in sorted data quickly | [Code](DivideAndConquer/BinarySearch/BinarySearchAlgo.py) |
| [Merge Sort](DivideAndConquer/MergeSort/README.md) | Stable sorting with guaranteed O(n log n) | [Code](DivideAndConquer/MergeSort/MergeSortAlgo.py) |
| [Quick Sort](DivideAndConquer/QuickSort/README.md) | Fast in-place sorting | [Code](DivideAndConquer/QuickSort/QuickSortAlgo.py) |
| [Strassen's Matrix Multiplication](DivideAndConquer/StrassensMatrixMultiplication/README.md) | Multiply large matrices with fewer multiplications | [Code](DivideAndConquer/StrassensMatrixMultiplication/StrassensMatrixMultiplicationAlgo.py) |
| [Karatsuba Algorithm](DivideAndConquer/KaratsubaAlgorithm/README.md) | Multiply very large numbers | [Code](DivideAndConquer/KaratsubaAlgorithm/KaratsubaAlgorithmAlgo.py) |
| [Closest Pair of Points](DivideAndConquer/ClosestPairofPoints/README.md) | Find the two nearest points | [Code](DivideAndConquer/ClosestPairofPoints/ClosestPairofPoints.py) |

#### [Dynamic Programming](DynamicProgramming/README.md)

| Algorithm | What it does | Code |
|---|---|---|
| [Fibonacci Sequence](DynamicProgramming/BasicDP/Fibonacci/README.md) | The first example of storing results | [Code](DynamicProgramming/BasicDP/Fibonacci/FibonacciAlgo.py) |
| [Climbing Stairs](DynamicProgramming/BasicDP/ClimbingStairs/README.md) | Count the ways to reach the top | [Code](DynamicProgramming/BasicDP/ClimbingStairs/ClimbingStairsAlgo.py) |
| [House Robber](DynamicProgramming/BasicDP/HouseRobber/README.md) | Choose the best non-neighbouring values | [Code](DynamicProgramming/BasicDP/HouseRobber/HouseRobberAlgo.py) |
| [0/1 Knapsack](DynamicProgramming/KnapsackPattern/ZeroOneKnapsack/README.md) | Get the most value within a weight limit | [Code](DynamicProgramming/KnapsackPattern/ZeroOneKnapsack/ZeroOneKnapsackAlgo.py) |
| [Unbounded Knapsack](DynamicProgramming/KnapsackPattern/UnboundedKnapsack/README.md) | The same, with items that can be reused | [Code](DynamicProgramming/KnapsackPattern/UnboundedKnapsack/UnboundedKnapsackAlgo.py) |
| [Subset Sum Problem](DynamicProgramming/KnapsackPattern/SubsetSum/README.md) | Check whether some numbers add up to a target | [Code](DynamicProgramming/KnapsackPattern/SubsetSum/SubsetSumAlgo.py) |
| [Partition Equal Subset Sum](DynamicProgramming/KnapsackPattern/PartitionEqualSubsetSum/README.md) | Split numbers into two halves with equal sums | [Code](DynamicProgramming/KnapsackPattern/PartitionEqualSubsetSum/PartitionEqualSubsetSumAlgo.py) |
| [Longest Common Subsequence](DynamicProgramming/StringDP/LongestCommonSubsequence/README.md) | Find the longest sequence shared by two strings | [Code](DynamicProgramming/StringDP/LongestCommonSubsequence/LongestCommonSubsequenceAlgo.py) |
| [Longest Common Substring](DynamicProgramming/StringDP/LongestCommonSubstring/README.md) | Find the longest unbroken text shared by two strings | [Code](DynamicProgramming/StringDP/LongestCommonSubstring/LongestCommonSubstringAlgo.py) |
| [Edit Distance](DynamicProgramming/StringDP/EditDistance/README.md) | Find the fewest edits that turn one string into another | [Code](DynamicProgramming/StringDP/EditDistance/EditDistanceAlgo.py) |
| [Palindrome Partitioning](DynamicProgramming/StringDP/PalindromePartitioning/README.md) | Split a string into palindromes with the fewest cuts | [Code](DynamicProgramming/StringDP/PalindromePartitioning/PalindromePartitioningAlgo.py) |

### Coming soon

These have no code yet. Each group links to its overview page.

| Group | Algorithms |
|---|---|
| [Dynamic Programming](DynamicProgramming/README.md): Grid / Matrix DP | Unique Paths, Minimum Path Sum, Maximum Path Sum |
| [Dynamic Programming](DynamicProgramming/README.md): Sequence DP | Longest Increasing Subsequence, Maximum Subarray (Kadane’s Algorithm) |
| [Dynamic Programming](DynamicProgramming/README.md): Advanced DP | Matrix Chain Multiplication, Coin Change, Rod Cutting Problem, Longest Palindromic Subsequence |
| [Greedy Algorithms](GreedyAlgorithms/README.md) | Activity Selection, Fractional Knapsack, Huffman Coding, Job Sequencing with Deadlines |
| [Backtracking](Backtracking/README.md) | Permutations and Combinations, N-Queens, Sudoku Solver, Rat in a Maze, Graph Coloring |
| [Graph Algorithms](GraphAlgorithms/README.md) | Breadth-First Search, Depth-First Search, Topological Sort, Dijkstra's Algorithm, Bellman-Ford Algorithm, Floyd-Warshall Algorithm, Kruskal's Algorithm, Prim's Algorithm |
| [Branch and Bound](BranchAndBound/README.md) | 0/1 Knapsack (Branch and Bound), Travelling Salesman Problem, Job Assignment Problem |
| [String Matching](StringMatching/README.md) | Naive String Search, Rabin-Karp Algorithm, Knuth-Morris-Pratt (KMP) Algorithm |

## Getting started

You need Python 3. Strassen's Matrix Multiplication also needs NumPy (`pip install numpy`).

Each algorithm folder is self-contained. Run it from inside the folder:

```bash
cd DivideAndConquer/BinarySearch
python3 main.py
```

## Checks

Two GitHub workflows run on every pull request into `master`, and not again after it is merged. They check only the algorithms that were added or modified:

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

## Branches

Each group of algorithms, such as String DP, is built on its own branch and merged into `master` through a pull request. GitHub deletes the branch after the merge.

## How to study an algorithm

1. Read why it matters and try to solve the problem yourself.
2. Follow the walkthrough by hand.
3. Compare the pseudo-code with the Python code.
4. Run `main.py` with your own inputs, including unusual ones.

## License

See [LICENSE](LICENSE).
