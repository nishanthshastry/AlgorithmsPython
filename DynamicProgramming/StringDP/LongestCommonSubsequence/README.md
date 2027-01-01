[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# Longest Common Subsequence

Given two strings, how long is the longest sequence of characters that appears in both, in the same order? The characters do not need to be next to each other.

For "ABCD" and "ACBD" the answer is 3, for example "ABD".

lcs(i, j) = 1 + lcs(i + 1, j + 1) if first[i] == second[j], otherwise max(lcs(i + 1, j), lcs(i, j + 1))

Here i and j are positions in the two strings, and lcs(i, j) = 0 once either position is past the end.

## Why it matters

A string of n characters has 2<sup>n</sup> subsequences, so checking them all is not practical. Matching characters as soon as they appear does not work either: for "CAB" and "ABC", taking C first leaves a common length of 1, although "AB" has length 2.

**Where it is used**
- File comparison tools, which show the lines two versions share
- Comparing DNA and protein sequences
- Finding what changed between two versions of a document

## How it works

- **Divide** Phase: Compare the current character of each string. If they differ, split into two smaller sub-problems by skipping one character or the other.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up).
- **Store** Phase: Save the result for each pair of positions so it is computed only once.
- **Combine** Phase: Add 1 for a match, otherwise keep the longer of the two results.

## Algorithm

### Recursive Approach (without Dynamic Programming)

**Algorithm LcsRecursive** (first, second, i, j)
```bash
    if i == length(first) or j == length(second) then
        return 0
    endif
    if first[i] == second[j] then
        return 1 + LcsRecursive(first, second, i + 1, j + 1)
    endif
    return max(LcsRecursive(first, second, i + 1, j), LcsRecursive(first, second, i, j + 1))
```

### Memoization (Top-Down Approach)

**Algorithm LcsMemo** (first, second, i, j, memo)
```bash
    if i == length(first) or j == length(second) then
        return 0
    endif
    if (i, j) is in memo then
        return memo[(i, j)]
    endif
    if first[i] == second[j] then
        length = 1 + LcsMemo(first, second, i + 1, j + 1, memo)
    else
        length = max(LcsMemo(first, second, i + 1, j, memo), LcsMemo(first, second, i, j + 1, memo))
    endif
    memo[(i, j)] = length
    return length
```

### Tabulation (Bottom-Up Approach)

Here dp[i][j] is the answer for the first i characters of one string and the first j of the other.

**Algorithm LcsTab** (first, second)
```bash
    let dp[0 ... m][0 ... n] be filled with 0
    for i = 1 to m
        for j = 1 to n
            if first[i - 1] == second[j - 1] then
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
            endif
        endfor
    endfor
    return dp[m][n]
```

## Complexity

**Time and space complexity** (strings of length m and n):

| Approach | Time | Space |
|---|---|---|
| Recursive | O(2<sup>m + n</sup>) upper bound | O(m + n) call stack |
| Memoization | O(mn) | O(mn) |
| Tabulation | O(mn) | O(mn) |

## Walkthrough

"ABCD" (rows) and "ACBD" (columns):

| | "" | A | C | B | D |
|---|---|---|---|---|---|
| "" | 0 | 0 | 0 | 0 | 0 |
| A | 0 | 1 | 1 | 1 | 1 |
| B | 0 | 1 | 1 | 2 | 2 |
| C | 0 | 1 | 2 | 2 | 2 |
| D | 0 | 1 | 2 | 2 | 3 |

The bottom right cell gives the answer, 3.

## Things to know

- **In this code**: the functions return the length, not the subsequence itself, and upper and lower case letters are treated as different.
- **Saving space**: each row depends only on the row above, so two rows would be enough to find the length.
- **Recursion limit**: long strings, around 1000 characters in total, can make the recursive and memoized versions raise `RecursionError`. Use tabulation for long strings.

## Example Run

```bash
cd DynamicProgramming/StringDP/LongestCommonSubsequence
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Longest Common Subsequence or 'exit' to stop: recu
Enter the first string: ABCD
Enter the second string: ACBD
Length of the longest common subsequence = 3

Enter 'recu' or 'memo' or 'tab' choice in Longest Common Subsequence or 'exit' to stop: tab
Enter the first string: AGGTAB
Enter the second string: GXTXAYB
Length of the longest common subsequence = 4

Enter 'recu' or 'memo' or 'tab' choice in Longest Common Subsequence or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Longest Common Subsequence or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in Longest Common Subsequence or 'exit' to stop: exit
```
