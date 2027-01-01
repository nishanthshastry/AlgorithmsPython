[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# 0/1 Knapsack

You have n items, each with a weight and a value, and a bag that holds at most a given capacity. Which items should you take to get the most value? Each item is either taken whole (1) or left behind (0).

best(i, c) = max(best(i + 1, c), values[i] + best(i + 1, c - weights[i]))

Here i is the current item and c is the capacity left. The second choice is allowed only if weights[i] <= c, and best(n, c) = 0.

## Why it matters

Trying every selection of n items means 2<sup>n</sup> possibilities. Picking by value per unit of weight does not work either. With capacity 50, weights [10, 20, 30] and values [60, 100, 120], that rule gets 160, while the best answer is 220.

**Where it is used**
- Choosing which projects to fund within a budget
- Loading cargo within a weight limit
- Selecting tasks to fit into limited time or memory

## How it works

- **Divide** Phase: For each item, split into two smaller sub-problems, taking it or leaving it.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up).
- **Store** Phase: Save the result for each pair of item and capacity so it is computed only once.
- **Combine** Phase: Keep the larger of the two choices.

## Algorithm

### Recursive Approach (without Dynamic Programming)

**Algorithm KnapsackRecursive** (weights, values, c, i)
```bash
    if i == n then
        return 0
    endif
    best = KnapsackRecursive(weights, values, c, i + 1)
    if weights[i] <= c then
        best = max(best, values[i] + KnapsackRecursive(weights, values, c - weights[i], i + 1))
    endif
    return best
```

### Memoization (Top-Down Approach)

**Algorithm KnapsackMemo** (weights, values, c, i, memo)
```bash
    if i == n then
        return 0
    endif
    if (i, c) is in memo then
        return memo[(i, c)]
    endif
    best = KnapsackMemo(weights, values, c, i + 1, memo)
    if weights[i] <= c then
        best = max(best, values[i] + KnapsackMemo(weights, values, c - weights[i], i + 1, memo))
    endif
    memo[(i, c)] = best
    return best
```

### Tabulation (Bottom-Up Approach)

Here dp[i][w] is the most value using the first i items with capacity w.

**Algorithm KnapsackTab** (weights, values, capacity)
```bash
    let dp[0 ... n][0 ... capacity] be filled with 0
    for i = 1 to n
        for w = 0 to capacity
            dp[i][w] = dp[i - 1][w]
            if weights[i - 1] <= w then
                dp[i][w] = max(dp[i][w], values[i - 1] + dp[i - 1][w - weights[i - 1]])
            endif
        endfor
    endfor
    return dp[n][capacity]
```

## Complexity

**Time and space complexity** (n items, capacity W):

| Approach | Time | Space |
|---|---|---|
| Recursive | O(2<sup>n</sup>) | O(n) call stack |
| Memoization | O(nW) at most | O(nW) at most |
| Tabulation | O(nW) | O(nW) |

## Walkthrough

Weights [1, 3, 4, 5], values [1, 4, 5, 7], capacity 7. Each row adds one more item:

| Items available (weight, value) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| none | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| + (1, 1) | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| + (3, 4) | 0 | 1 | 1 | 4 | 5 | 5 | 5 | 5 |
| + (4, 5) | 0 | 1 | 1 | 4 | 5 | 6 | 6 | 9 |
| + (5, 7) | 0 | 1 | 1 | 4 | 5 | 7 | 8 | 9 |

The answer is 9, from the items of weight 3 and 4.

## Things to know

- **O(nW) is pseudo-polynomial**: the running time grows with the size of the capacity number, so a very large capacity is expensive even with few items.
- **Saving space**: each row depends only on the row above, so one array filled from right to left would be enough.
- **In this code**: weights, values and capacity must be non-negative integers, and the functions return the best value, not the chosen items.
- **Recursion limit**: memoization goes one call deeper per item, so about 1000 items raises `RecursionError`. Use tabulation for long lists.

## Example Run

```bash
cd DynamicProgramming/KnapsackPattern/ZeroOneKnapsack
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in 0/1 Knapsack or 'exit' to stop: recu
Enter the weight of each item (space-separated): 10 20 30
Enter the value of each item (space-separated): 60 100 120
Enter the capacity of the knapsack: 50
Maximum value = 220

Enter 'recu' or 'memo' or 'tab' choice in 0/1 Knapsack or 'exit' to stop: tab
Enter the weight of each item (space-separated): 1 3 4 5
Enter the value of each item (space-separated): 1 4 5 7
Enter the capacity of the knapsack: 7
Maximum value = 9

Enter 'recu' or 'memo' or 'tab' choice in 0/1 Knapsack or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in 0/1 Knapsack or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in 0/1 Knapsack or 'exit' to stop: memo
Enter the weight of each item (space-separated): 1 2
Enter the value of each item (space-separated): 5
Enter the capacity of the knapsack: 3
Please enter the same number of weights and values.

Enter 'recu' or 'memo' or 'tab' choice in 0/1 Knapsack or 'exit' to stop: exit
```
