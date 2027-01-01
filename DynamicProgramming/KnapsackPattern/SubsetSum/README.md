[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# Subset Sum Problem

You are given n non-negative numbers and a target. Is there a selection of the numbers, each used at most once, that adds up exactly to the target?

For numbers [3, 34, 4, 12, 5, 2] and target 9 the answer is yes, since 4 + 5 = 9.

found(i, t) = found(i + 1, t) or found(i + 1, t - numbers[i])

Here i is the current number and t is the amount still needed. The second choice is allowed only if numbers[i] <= t. found(i, 0) is true, and found(n, t) is false for t > 0.

This is [0/1 Knapsack](../ZeroOneKnapsack/README.md) with a yes-or-no answer instead of a maximum value.

## Why it matters

Trying every selection of n numbers means 2<sup>n</sup> possibilities. Taking the largest numbers first does not work: for [5, 3, 3] and target 6 it takes 5 and gets stuck, although 3 + 3 = 6.

**Where it is used**
- Checking whether payments can add up exactly to an invoice amount
- Filling a fixed amount of space or time with no waste
- A building block for partition problems, such as Partition Equal Subset Sum

## How it works

- **Divide** Phase: For each number, split into two smaller sub-problems, using it or leaving it.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up).
- **Store** Phase: Save the result for each pair of position and amount so it is computed only once.
- **Combine** Phase: The answer is yes if either choice gives yes.

## Algorithm

### Recursive Approach (without Dynamic Programming)

**Algorithm SubsetSumRecursive** (numbers, t, i)
```bash
    if t == 0 then
        return true
    endif
    if i == n then
        return false
    endif
    if SubsetSumRecursive(numbers, t, i + 1) then
        return true
    endif
    return numbers[i] <= t and SubsetSumRecursive(numbers, t - numbers[i], i + 1)
```

### Memoization (Top-Down Approach)

**Algorithm SubsetSumMemo** (numbers, t, i, memo)
```bash
    if t == 0 then
        return true
    endif
    if i == n then
        return false
    endif
    if (i, t) is in memo then
        return memo[(i, t)]
    endif
    found = SubsetSumMemo(numbers, t, i + 1, memo)
    if not found and numbers[i] <= t then
        found = SubsetSumMemo(numbers, t - numbers[i], i + 1, memo)
    endif
    memo[(i, t)] = found
    return found
```

### Tabulation (Bottom-Up Approach)

Here dp[i][s] is true if the first i numbers can make the sum s.

**Algorithm SubsetSumTab** (numbers, target)
```bash
    let dp[0 ... n][0 ... target] be filled with false
    for i = 0 to n
        dp[i][0] = true
    endfor
    for i = 1 to n
        for s = 1 to target
            dp[i][s] = dp[i - 1][s]
            if numbers[i - 1] <= s and dp[i - 1][s - numbers[i - 1]] then
                dp[i][s] = true
            endif
        endfor
    endfor
    return dp[n][target]
```

## Complexity

**Time and space complexity** (n numbers, target T):

| Approach | Time | Space |
|---|---|---|
| Recursive | O(2<sup>n</sup>) | O(n) call stack |
| Memoization | O(nT) at most | O(nT) at most |
| Tabulation | O(nT) | O(nT) |

## Walkthrough

Numbers [3, 4, 2], target 6. Each row adds one more number, and "yes" means that sum can be made:

| Numbers available | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| none | yes | | | | | | |
| + 3 | yes | | | yes | | | |
| + 4 | yes | | | yes | yes | | |
| + 2 | yes | | yes | yes | yes | yes | yes |

The answer is yes, since 4 + 2 = 6.

## Things to know

- **O(nT) is pseudo-polynomial**: the running time grows with the size of the target number. Subset Sum is NP-complete, and no polynomial time algorithm is known for it.
- **Saving space**: one row filled from right to left would be enough.
- **In this code**: numbers and target must be non-negative integers, and the functions answer yes or no without listing the chosen numbers.
- **Recursion limit**: the recursive and memoized versions go one call deeper per number, so about 1000 numbers can raise `RecursionError`. Use tabulation for long lists.

## Example Run

```bash
cd DynamicProgramming/KnapsackPattern/SubsetSum
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Subset Sum or 'exit' to stop: recu
Enter the numbers (space-separated): 3 34 4 12 5 2
Enter the target sum: 9
Can a subset add up to 9? Yes

Enter 'recu' or 'memo' or 'tab' choice in Subset Sum or 'exit' to stop: tab
Enter the numbers (space-separated): 3 34 4 12 5 2
Enter the target sum: 30
Can a subset add up to 30? No

Enter 'recu' or 'memo' or 'tab' choice in Subset Sum or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Subset Sum or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in Subset Sum or 'exit' to stop: memo
Enter the numbers (space-separated): 1 -2
Enter the target sum: 3
Please enter non-negative integers.

Enter 'recu' or 'memo' or 'tab' choice in Subset Sum or 'exit' to stop: exit
```
