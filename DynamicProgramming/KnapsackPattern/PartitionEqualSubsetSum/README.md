[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# Partition Equal Subset Sum

You are given a list of non-negative numbers. Can you split it into two groups that have the same sum?

For [1, 5, 11, 5] the answer is yes: [11] and [1, 5, 5] both add up to 11.

Let total be the sum of all the numbers:

- If total is odd, the answer is no.
- If total is even, the question becomes: can some of the numbers add up to total / 2? The numbers left over then add up to total / 2 as well.

That second question is the [Subset Sum Problem](../SubsetSum/README.md).

## Why it matters

Putting each number, largest first, into the group with the smaller sum does not always work. For [3, 3, 2, 2, 2] that gives sums of 7 and 5, although [3, 3] and [2, 2, 2] are both 6.

**Where it is used**
- Sharing jobs between two machines so that both finish together
- Splitting items into two loads of equal weight
- A first example of reducing a new problem to one you have already solved

## How it works

- **Divide** Phase: For each number, split into two smaller sub-problems, putting it in the first group or not.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up).
- **Store** Phase: Save which amounts can be made so they are computed only once.
- **Combine** Phase: The answer is yes if either choice gives yes.

## Algorithm

In each approach, half = total / 2, and the answer is false straight away if total is odd.

### Recursive Approach (without Dynamic Programming)

**Algorithm Find** (numbers, i, t), first called as Find(numbers, 0, half)
```bash
    if t == 0 then
        return true
    endif
    if i == n then
        return false
    endif
    if Find(numbers, i + 1, t) then
        return true
    endif
    return numbers[i] <= t and Find(numbers, i + 1, t - numbers[i])
```

### Memoization (Top-Down Approach)

**Algorithm FindMemo** (numbers, i, t, memo)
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
    found = FindMemo(numbers, i + 1, t, memo)
    if not found and numbers[i] <= t then
        found = FindMemo(numbers, i + 1, t - numbers[i], memo)
    endif
    memo[(i, t)] = found
    return found
```

### Tabulation (Bottom-Up Approach)

Here dp[s] is true if some of the numbers seen so far can make the sum s. One row is enough.

**Algorithm CanPartition** (numbers)
```bash
    let dp[0 ... half] be filled with false
    dp[0] = true
    for each number in numbers
        for s = half down to number
            if dp[s - number] then
                dp[s] = true
            endif
        endfor
    endfor
    return dp[half]
```

The inner loop goes from right to left. Going left to right would use the same number more than once.

## Complexity

**Time and space complexity** (n numbers, total S):

| Approach | Time | Space |
|---|---|---|
| Recursive | O(2<sup>n</sup>) | O(n) call stack |
| Memoization | O(nS) at most | O(nS) at most |
| Tabulation | O(nS) | O(S) |

## Walkthrough

For [1, 5, 11, 5] the total is 22, so half is 11. The sums that can be made grow with each number:

| Number added | Sums up to 11 that can be made |
|---|---|
| none | 0 |
| 1 | 0, 1 |
| 5 | 0, 1, 5, 6 |
| 11 | 0, 1, 5, 6, 11 |
| 5 | 0, 1, 5, 6, 10, 11 |

11 can be made, so the answer is yes.

## Things to know

- **O(nS) is pseudo-polynomial**: the running time grows with the size of the numbers, not only with how many there are.
- **In this code**: numbers must be non-negative integers, and the functions answer yes or no without listing the two groups.
- **Recursion limit**: the recursive and memoized versions go one call deeper per number, so about 1000 numbers can raise `RecursionError`. Use tabulation for long lists.

## Example Run

```bash
cd DynamicProgramming/KnapsackPattern/PartitionEqualSubsetSum
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Partition Equal Subset Sum or 'exit' to stop: recu
Enter the numbers (space-separated): 1 5 11 5
Can the numbers be split into two equal halves? Yes

Enter 'recu' or 'memo' or 'tab' choice in Partition Equal Subset Sum or 'exit' to stop: tab
Enter the numbers (space-separated): 1 2 3 5
Can the numbers be split into two equal halves? No

Enter 'recu' or 'memo' or 'tab' choice in Partition Equal Subset Sum or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Partition Equal Subset Sum or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in Partition Equal Subset Sum or 'exit' to stop: memo
Enter the numbers (space-separated): 1 -1
Please enter non-negative integers.

Enter 'recu' or 'memo' or 'tab' choice in Partition Equal Subset Sum or 'exit' to stop: exit
```
