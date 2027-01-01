[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# Longest Common Substring

Given two strings, how long is the longest piece of text that appears in both? The characters must be next to each other.

For "XABC" and "ABCY" the answer is 3, from "ABC".

run(i, j) = 1 + run(i + 1, j + 1) if first[i] == second[j], otherwise 0

run(i, j) is the length of the matching piece that starts at position i of one string and position j of the other. The answer is the largest run(i, j).

This differs from [Longest Common Subsequence](../LongestCommonSubsequence/README.md), which allows gaps. For "ABCD" and "ACBD" the longest subsequence has length 3, but the longest substring has length 1.

## Why it matters

Comparing every piece of one string with every piece of the other repeats the same character checks many times. Keeping the first match found does not work either: for "ABXABCD" and "ABCD" the first match is "AB", although "ABCD" is longer.

**Where it is used**
- Finding copied passages in documents
- Finding shared segments in DNA sequences
- Spotting repeated blocks of code

## How it works

- **Divide** Phase: For each pair of positions, reduce the question to the pair one character further on.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up).
- **Store** Phase: Save the length for each pair of positions so it is computed only once.
- **Combine** Phase: Keep the largest length seen over all pairs.

## Algorithm

### Recursive Approach (without Dynamic Programming)

**Algorithm Run** (first, second, i, j)
```bash
    if i == length(first) or j == length(second) or first[i] != second[j] then
        return 0
    endif
    return 1 + Run(first, second, i + 1, j + 1)
```

The answer is the largest value of Run over every i and j. The same pairs are visited again and again.

### Memoization (Top-Down Approach)

**Algorithm RunMemo** (first, second, i, j, memo)
```bash
    if i == length(first) or j == length(second) or first[i] != second[j] then
        return 0
    endif
    if (i, j) is not in memo then
        memo[(i, j)] = 1 + RunMemo(first, second, i + 1, j + 1, memo)
    endif
    return memo[(i, j)]
```

### Tabulation (Bottom-Up Approach)

Here dp[i][j] is the length of the matching piece that **ends** at character i of one string and character j of the other.

**Algorithm SubstringTab** (first, second)
```bash
    let dp[0 ... m][0 ... n] be filled with 0
    best = 0
    for i = 1 to m
        for j = 1 to n
            if first[i - 1] == second[j - 1] then
                dp[i][j] = 1 + dp[i - 1][j - 1]
                best = max(best, dp[i][j])
            endif
        endfor
    endfor
    return best
```

## Complexity

**Time and space complexity** (strings of length m and n):

| Approach | Time | Space |
|---|---|---|
| Recursive | O(mn min(m, n)) | O(min(m, n)) call stack |
| Memoization | O(mn) | O(mn) |
| Tabulation | O(mn) | O(mn) |

## Walkthrough

"XABC" (rows) and "ABCY" (columns):

| | "" | A | B | C | Y |
|---|---|---|---|---|---|
| "" | 0 | 0 | 0 | 0 | 0 |
| X | 0 | 0 | 0 | 0 | 0 |
| A | 0 | 1 | 0 | 0 | 0 |
| B | 0 | 0 | 2 | 0 | 0 |
| C | 0 | 0 | 0 | 3 | 0 |

The largest cell gives the answer, 3. A match grows along a diagonal, and a mismatch resets it to 0.

## Things to know

- **In this code**: the functions return the length, not the substring itself, and upper and lower case letters are treated as different.
- **Saving space**: each row depends only on the row above, so two rows would be enough.
- **Recursion limit**: a common piece of about 1000 characters makes the recursive and memoized versions raise `RecursionError`. Use tabulation for long strings.

## Example Run

```bash
cd DynamicProgramming/StringDP/LongestCommonSubstring
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Longest Common Substring or 'exit' to stop: recu
Enter the first string: XABC
Enter the second string: ABCY
Length of the longest common substring = 3

Enter 'recu' or 'memo' or 'tab' choice in Longest Common Substring or 'exit' to stop: tab
Enter the first string: ABXABCD
Enter the second string: ABCD
Length of the longest common substring = 4

Enter 'recu' or 'memo' or 'tab' choice in Longest Common Substring or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Longest Common Substring or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in Longest Common Substring or 'exit' to stop: exit
```
