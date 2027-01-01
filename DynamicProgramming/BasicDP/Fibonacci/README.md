[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# Fibonacci Sequence

The Fibonacci sequence starts with 0 and 1, and every later number is the sum of the two before it:

F(0) = 0, F(1) = 1, F(n) = F(n - 1) + F(n - 2)

0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ...

## Why it matters

Fibonacci is the usual first example of dynamic programming. The plain recursion repeats the same work: computing F(30) that way takes about 2.7 million calls, while storing the results needs only 31 different values.

**Where the idea is used**
- The same pattern of reusing earlier results appears in most DP problems
- Fibonacci numbers appear in Fibonacci heaps, Fibonacci search and the analysis of the Euclidean algorithm

## Fibonacci - Dynamic Programming phases

- **Divide** Phase: Break F(n) into the smaller sub-problems F(n - 1) and F(n - 2). These overlap, since both need F(n - 3), F(n - 4) and so on.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up), down to the base cases F(0) and F(1).
- **Store** Phase: Save each result in a dictionary (memoization) or an array (tabulation) so it is computed only once.
- **Combine** Phase: Add the two stored results to get the next Fibonacci number.

## Algorithm

### Recursive Approach (without Dynamic Programming)

**Algorithm FibRecursive** (n)
```bash
    if n <= 1 then
        return n
    endif
    return FibRecursive(n - 1) + FibRecursive(n - 2)
```

This is the baseline. It solves the same sub-problems again and again.

### Memoization (Top-Down Approach)

**Algorithm FibMemo** (n, memo)
```bash
    if n is in memo then
        return memo[n]
    endif
    if n <= 1 then
        return n
    endif
    memo[n] = FibMemo(n - 1, memo) + FibMemo(n - 2, memo)
    return memo[n]
```

### Tabulation (Bottom-Up Approach)

**Algorithm FibTab** (n)
```bash
    if n <= 1 then
        return n
    endif
    let dp[0 ... n] be a new array
    dp[0] = 0
    dp[1] = 1
    for i = 2 to n
        dp[i] = dp[i - 1] + dp[i - 2]
    endfor
    return dp[n]
```

**Time and space complexity**:

| Approach | Time | Space |
|---|---|---|
| Recursive | O(2<sup>n</sup>) upper bound, about O(1.618<sup>n</sup>) | O(n) call stack |
| Memoization | O(n) | O(n) |
| Tabulation | O(n) | O(n) |

These count each addition as one step.

### NOTE 1 - The recursive approach becomes very slow as n grows, so use it only for small values of n

### NOTE 2 - Memoization is limited by Python's recursion limit (1000 by default), so n = 1000 raises `RecursionError`. Use tabulation for large values of n

## Walkthrough

Plain recursion for F(5) makes 15 calls, computing F(3) twice and F(2) three times:

```text
F(5)
├── F(4)
│   ├── F(3)
│   └── F(2)
└── F(3)
    ├── F(2)
    └── F(1)
```

Tabulation fills the table once, from left to right:

| i | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| dp[i] | 0 | 1 | 1 | 2 | 3 | 5 |

## Example Run

```bash
cd DynamicProgramming/BasicDP/Fibonacci
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Fibonacci or 'exit' to stop: recu
Enter the value of n: 10
Fibonacci(10) = 55

Enter 'recu' or 'memo' or 'tab' choice in Fibonacci or 'exit' to stop: memo
Enter the value of n: 50
Fibonacci(50) = 12586269025

Enter 'recu' or 'memo' or 'tab' choice in Fibonacci or 'exit' to stop: tab
Enter the value of n: 90
Fibonacci(90) = 2880067194370816120

Enter 'recu' or 'memo' or 'tab' choice in Fibonacci or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Fibonacci or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in Fibonacci or 'exit' to stop: memo
Enter the value of n: abc
Please enter a valid integer.

Enter 'recu' or 'memo' or 'tab' choice in Fibonacci or 'exit' to stop: tab
Enter the value of n: -5
Please enter a non-negative integer.

Enter 'recu' or 'memo' or 'tab' choice in Fibonacci or 'exit' to stop: exit
```
