[Home](../README.md)

# Dynamic Programming

**Status:** 11 of 20 algorithms ready. A link means the code and notes are ready; the others are planned.

**Dynamic Programming** is a problem-solving strategy that involves breaking a problem into smaller overlapping sub-problems, solving each sub-problem once, and storing their results to avoid redundant computations.

## How it works

- **Divide** Phase : Break the given problem into smaller overlapping sub-problems.
- **Conquer** Phase : Solve each sub-problem recursively or iteratively.
- **Store** Phase : Store the results of sub-problems (using memoization or tabulation) to avoid recomputation.
- **Combine** Phase : Use the stored results of sub-problems to construct the final solution.

**Key Insight** - Unlike Divide and Conquer, where sub-problems are independent, Dynamic Programming deals with overlapping sub-problems, making storage and reuse essential.

### Approaches

- Memoization (Top-Down Approach)
    - Uses recursion
    - Stores results in a cache (dictionary / array)
    - Avoids repeated calculations
- Tabulation (Bottom-Up Approach)
    - Uses iteration
    - Builds a table step-by-step
    - More efficient in terms of function call overhead

## When to use it

Use Dynamic Programming when a problem has:
- **Overlapping sub-problems**: the same smaller problem is needed many times.
- **Optimal substructure**: the best answer is built from the best answers to smaller problems.

A useful routine: define what one state means, write the recurrence, set the base cases, then decide the order in which to fill the table.

## Algorithms

### Basic / Foundation DP

Learn states, recurrences and base cases.

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| [Fibonacci Sequence](BasicDP/Fibonacci/README.md) | Compute the n-th Fibonacci number | Shows why storing results matters | O(n) |
| [Climbing Stairs](BasicDP/ClimbingStairs/README.md) | Count the ways to climb n stairs | Turns counting into a recurrence | O(n) |
| [House Robber](BasicDP/HouseRobber/README.md) | Largest sum with no two neighbours | Introduces take-or-skip choices | O(n) |

### Knapsack Pattern

Choose items under a limit.

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| [0/1 Knapsack](KnapsackPattern/ZeroOneKnapsack/README.md) | Most value within a weight limit, each item used once | Budgeting and resource allocation | O(nW) |
| [Unbounded Knapsack](KnapsackPattern/UnboundedKnapsack/README.md) | Same, with items reusable | Shows how reuse changes the recurrence | O(nW) |
| [Subset Sum Problem](KnapsackPattern/SubsetSum/README.md) | Can some numbers add up to a target? | Base for many yes/no selection problems | O(nT) |
| [Partition Equal Subset Sum](KnapsackPattern/PartitionEqualSubsetSum/README.md) | Split numbers into two equal halves | Load balancing | O(nS) |

### String DP

Compare and analyse text.

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| [Longest Common Subsequence (LCS)](StringDP/LongestCommonSubsequence/README.md) | Longest sequence shared by two strings, gaps allowed | File diff tools, DNA comparison | O(mn) |
| [Longest Common Substring](StringDP/LongestCommonSubstring/README.md) | Longest unbroken shared piece | Finding copied text | O(mn) |
| [Edit Distance (Levenshtein Distance)](StringDP/EditDistance/README.md) | Fewest edits to turn one string into another | Spell checking, fuzzy search | O(mn) |
| [Palindrome Partitioning](StringDP/PalindromePartitioning/README.md) | Fewest cuts so every piece is a palindrome | Practice with DP over intervals | O(n<sup>2</sup>) |

### Grid / Matrix DP

Move through a grid.

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| Unique Paths | Count routes across a grid | Simplest two-dimensional table | - |
| Minimum Path Sum | Cheapest route across a grid | Route and cost planning | - |
| Maximum Path Sum | Most rewarding route across a grid | Game and reward optimisation | - |

### Sequence DP

Find the best part of a sequence.

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| Longest Increasing Subsequence (LIS) | Longest rising sequence, gaps allowed | Trend analysis, patience sorting | - |
| Maximum Subarray (Kadane’s Algorithm) | Largest sum of neighbouring elements | Best period of gain in a time series | - |

### Advanced DP

Harder states and choices.

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| Matrix Chain Multiplication | Cheapest order to multiply a chain of matrices | Query and computation planning | - |
| Coin Change (Minimum Coins / Number of Ways) | Make an amount from given coins | Payment systems, counting combinations | - |
| Rod Cutting Problem | Cut a rod for the most profit | Cutting raw material with least waste | - |
| Longest Palindromic Subsequence | Longest palindrome hidden in a string | Bioinformatics | - |

## Study order

Work through the groups from top to bottom. Each one builds on the ideas before it.
