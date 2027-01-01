[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# House Robber

Houses stand in a row, and each holds some money. A robber cannot rob two houses that are next to each other. What is the most money the robber can take?

For houses [2, 7, 9, 3, 1] the answer is 12, by robbing the houses holding 2, 9 and 1.

At house i there are two choices: rob it and move on to house i + 2, or skip it and move on to house i + 1.

best(i) = max(houses[i] + best(i + 2), best(i + 1)), and best(i) = 0 once i is past the last house

## Why it matters

House Robber introduces choosing: at every step you either take an item or skip it, and taking it rules out its neighbour. Picking the largest house each time does not work. For [2, 3, 2] it takes 3, while the best answer is 4.

**Where the idea is used**
- Scheduling jobs when two neighbouring time slots cannot both be booked
- A first step toward the take-or-skip choice in the Knapsack problems

## House Robber - Dynamic Programming phases

- **Divide** Phase: Break the choice at each house into two smaller sub-problems, robbing it or skipping it. These overlap, since different choices lead to the same later house.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up).
- **Store** Phase: Save each result in a dictionary (memoization) or an array (tabulation) so it is computed only once.
- **Combine** Phase: Keep the larger of the two choices.

## Algorithm

### Recursive Approach (without Dynamic Programming)

**Algorithm RobRecursive** (houses, i)
```bash
    if i >= length(houses) then
        return 0
    endif
    return max(houses[i] + RobRecursive(houses, i + 2), RobRecursive(houses, i + 1))
```

This is the baseline. It solves the same sub-problems again and again.

### Memoization (Top-Down Approach)

**Algorithm RobMemo** (houses, i, memo)
```bash
    if i >= length(houses) then
        return 0
    endif
    if i is in memo then
        return memo[i]
    endif
    memo[i] = max(houses[i] + RobMemo(houses, i + 2, memo), RobMemo(houses, i + 1, memo))
    return memo[i]
```

### Tabulation (Bottom-Up Approach)

Here dp[i] is the most money that can be taken from the first i houses.

**Algorithm RobTab** (houses)
```bash
    n = length(houses)
    if n == 0 then
        return 0
    endif
    let dp[0 ... n] be a new array
    dp[0] = 0
    dp[1] = houses[0]
    for i = 2 to n
        dp[i] = max(dp[i - 1], dp[i - 2] + houses[i - 1])
    endfor
    return dp[n]
```

**Time and space complexity** (n = number of houses):

| Approach | Time | Space |
|---|---|---|
| Recursive | O(2<sup>n</sup>) upper bound, about O(1.618<sup>n</sup>) | O(n) call stack |
| Memoization | O(n) | O(n) |
| Tabulation | O(n) | O(n) |

### NOTE 1 - The recursive approach becomes very slow as the number of houses grows, so use it only for short lists

### NOTE 2 - Memoization is limited by Python's recursion limit (1000 by default), and a list of about 2000 houses raises `RecursionError`. Use tabulation for long lists

## Walkthrough

Tabulation for houses [2, 7, 9, 3, 1], where dp[i] is the best total for the first i houses:

| i | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| House money | | 2 | 7 | 9 | 3 | 1 |
| dp[i] | 0 | 2 | 7 | 11 | 11 | 12 |

## Example Run

```bash
cd DynamicProgramming/BasicDP/HouseRobber
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in House Robber or 'exit' to stop: recu
Enter the money in each house (space-separated): 1 2 3 1
Maximum money that can be robbed = 4

Enter 'recu' or 'memo' or 'tab' choice in House Robber or 'exit' to stop: memo
Enter the money in each house (space-separated): 2 7 9 3 1
Maximum money that can be robbed = 12

Enter 'recu' or 'memo' or 'tab' choice in House Robber or 'exit' to stop: tab
Enter the money in each house (space-separated): 2 1 1 2
Maximum money that can be robbed = 4

Enter 'recu' or 'memo' or 'tab' choice in House Robber or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in House Robber or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in House Robber or 'exit' to stop: memo
Enter the money in each house (space-separated): 1 a 3
Please enter valid integers.

Enter 'recu' or 'memo' or 'tab' choice in House Robber or 'exit' to stop: tab
Enter the money in each house (space-separated): 4 -5
Please enter non-negative integers.

Enter 'recu' or 'memo' or 'tab' choice in House Robber or 'exit' to stop: exit
```
