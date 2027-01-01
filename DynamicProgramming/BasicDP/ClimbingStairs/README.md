[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# Climbing Stairs

You are climbing a staircase with n steps. Each move takes either 1 step or 2 steps. In how many different ways can you reach the top?

For n = 3 there are 3 ways: 1+1+1, 1+2 and 2+1.

The last move is either 1 step (from stair n - 1) or 2 steps (from stair n - 2), so:

ways(0) = 1, ways(1) = 1, ways(n) = ways(n - 1) + ways(n - 2)

This is the Fibonacci sequence shifted by one: ways(n) = F(n + 1).

## Why it matters

Climbing Stairs shows how to turn a counting question into a recurrence: look at the last move, and add up the ways of reaching each position it could have come from.

**Where the idea is used**
- Counting the ways to tile a strip with pieces of length 1 and 2
- Counting the ways to decode a message or make up a total from fixed step sizes

## Climbing Stairs - Dynamic Programming phases

- **Divide** Phase: Break ways(n) into the smaller sub-problems ways(n - 1) and ways(n - 2). These overlap, since both need ways(n - 3), ways(n - 4) and so on.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up), down to the base cases ways(0) and ways(1).
- **Store** Phase: Save each result in a dictionary (memoization) or an array (tabulation) so it is computed only once.
- **Combine** Phase: Add the two stored results to get the number of ways for the next stair.

## Algorithm

### Recursive Approach (without Dynamic Programming)

**Algorithm ClimbRecursive** (n)
```bash
    if n <= 1 then
        return 1
    endif
    return ClimbRecursive(n - 1) + ClimbRecursive(n - 2)
```

This is the baseline. It solves the same sub-problems again and again.

### Memoization (Top-Down Approach)

**Algorithm ClimbMemo** (n, memo)
```bash
    if n is in memo then
        return memo[n]
    endif
    if n <= 1 then
        return 1
    endif
    memo[n] = ClimbMemo(n - 1, memo) + ClimbMemo(n - 2, memo)
    return memo[n]
```

### Tabulation (Bottom-Up Approach)

**Algorithm ClimbTab** (n)
```bash
    if n <= 1 then
        return 1
    endif
    let dp[0 ... n] be a new array
    dp[0] = 1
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

Tabulation for n = 4:

| i | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| dp[i] | 1 | 1 | 2 | 3 | 5 |

The 5 ways to climb 4 stairs are 1+1+1+1, 1+1+2, 1+2+1, 2+1+1 and 2+2.

## Example Run

```bash
cd DynamicProgramming/BasicDP/ClimbingStairs
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Climbing Stairs or 'exit' to stop: recu
Enter the number of stairs: 3
Number of ways to climb 3 stairs = 3

Enter 'recu' or 'memo' or 'tab' choice in Climbing Stairs or 'exit' to stop: memo
Enter the number of stairs: 10
Number of ways to climb 10 stairs = 89

Enter 'recu' or 'memo' or 'tab' choice in Climbing Stairs or 'exit' to stop: tab
Enter the number of stairs: 45
Number of ways to climb 45 stairs = 1836311903

Enter 'recu' or 'memo' or 'tab' choice in Climbing Stairs or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Climbing Stairs or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in Climbing Stairs or 'exit' to stop: memo
Enter the number of stairs: abc
Please enter a valid integer.

Enter 'recu' or 'memo' or 'tab' choice in Climbing Stairs or 'exit' to stop: tab
Enter the number of stairs: -5
Please enter a non-negative integer.

Enter 'recu' or 'memo' or 'tab' choice in Climbing Stairs or 'exit' to stop: exit
```
