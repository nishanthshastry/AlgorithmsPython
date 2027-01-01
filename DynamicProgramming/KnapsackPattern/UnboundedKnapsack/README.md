[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# Unbounded Knapsack

You have n kinds of items, each with a weight and a value, and a bag that holds at most a given capacity. You may take **any number** of each kind. What is the most value you can carry?

best(i, c) = max(best(i + 1, c), values[i] + best(i, c - weights[i]))

Here i is the current item and c is the capacity left. The second choice is allowed only if weights[i] <= c, and best(n, c) = 0.

The only change from [0/1 Knapsack](../ZeroOneKnapsack/README.md) is that after taking item i we stay on i instead of moving to i + 1.

## Why it matters

The number of possible combinations grows very fast with the capacity. Picking the item with the best value per unit of weight does not always work: with capacity 10, weights [6, 5] and values [13, 10], that rule gets 13, while taking the second item twice gets 20.

**Where it is used**
- Cutting raw material into pieces that can be repeated, as in the Rod Cutting problem
- Filling a container with goods that are in unlimited supply
- Making an amount from coins that can be reused, as in the Coin Change problem

## How it works

- **Divide** Phase: For the current item, split into two smaller sub-problems, taking one more of it or moving past it.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up).
- **Store** Phase: Save each result so it is computed only once.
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
        best = max(best, values[i] + KnapsackRecursive(weights, values, c - weights[i], i))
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
        best = max(best, values[i] + KnapsackMemo(weights, values, c - weights[i], i, memo))
    endif
    memo[(i, c)] = best
    return best
```

### Tabulation (Bottom-Up Approach)

Because items can be reused, one row is enough: dp[w] is the most value with capacity w.

**Algorithm KnapsackTab** (weights, values, capacity)
```bash
    let dp[0 ... capacity] be filled with 0
    for w = 1 to capacity
        for i = 0 to n - 1
            if weights[i] <= w then
                dp[w] = max(dp[w], values[i] + dp[w - weights[i]])
            endif
        endfor
    endfor
    return dp[capacity]
```

## Complexity

**Time and space complexity** (n items, capacity W):

| Approach | Time | Space |
|---|---|---|
| Recursive | Exponential in n and W | O(n + W) call stack at most |
| Memoization | O(nW) at most | O(nW) at most |
| Tabulation | O(nW) | O(W) |

## Walkthrough

Weights [2, 3, 5], values [3, 5, 7], capacity 9:

| w | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| dp[w] | 0 | 0 | 3 | 5 | 6 | 8 | 10 | 11 | 13 | 15 |

The answer is 15, from taking the item of weight 3 three times. If each item could be taken only once, the best would be 12.

## Things to know

- **O(nW) is pseudo-polynomial**: the running time grows with the size of the capacity number.
- **In this code**: weights must be greater than 0, and the functions return the best value, not the chosen items.
- **Recursion limit**: memoization goes deeper as the capacity divided by the weight grows, so a capacity of 1000 with an item of weight 1 raises `RecursionError`. Use tabulation for large capacities.

## Example Run

```bash
cd DynamicProgramming/KnapsackPattern/UnboundedKnapsack
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Unbounded Knapsack or 'exit' to stop: recu
Enter the weight of each item (space-separated): 6 5
Enter the value of each item (space-separated): 13 10
Enter the capacity of the knapsack: 10
Maximum value = 20

Enter 'recu' or 'memo' or 'tab' choice in Unbounded Knapsack or 'exit' to stop: tab
Enter the weight of each item (space-separated): 2 3 5
Enter the value of each item (space-separated): 3 5 7
Enter the capacity of the knapsack: 9
Maximum value = 15

Enter 'recu' or 'memo' or 'tab' choice in Unbounded Knapsack or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Unbounded Knapsack or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in Unbounded Knapsack or 'exit' to stop: memo
Enter the weight of each item (space-separated): 0 2
Enter the value of each item (space-separated): 5 6
Enter the capacity of the knapsack: 3
Please enter weights greater than 0.

Enter 'recu' or 'memo' or 'tab' choice in Unbounded Knapsack or 'exit' to stop: exit
```
