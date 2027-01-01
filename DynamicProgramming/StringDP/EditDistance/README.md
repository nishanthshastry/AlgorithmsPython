[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# Edit Distance (Levenshtein Distance)

Given two strings, what is the fewest number of edits that turns the first into the second? One edit inserts, deletes or replaces a single character.

For "CAT" and "CUTS" the answer is 2: replace A with U, then insert S.

- If first[i] == second[j]: edit(i, j) = edit(i + 1, j + 1)
- Otherwise: edit(i, j) = 1 + min(edit(i, j + 1), edit(i + 1, j), edit(i + 1, j + 1))

The three choices are insert, delete and replace. Once one string is used up, the answer is the number of characters left in the other.

## Why it matters

There are very many ways to edit one string into another. Comparing the strings position by position does not work: "ABCDE" and "BCDE" differ at every position, although deleting "A" is the only edit needed.

**Where it is used**
- Spell checkers, to suggest the closest words
- Fuzzy search and matching of names or records
- Comparing DNA sequences

## How it works

- **Divide** Phase: Compare the current character of each string. If they differ, split into three smaller sub-problems: insert, delete or replace.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up).
- **Store** Phase: Save the result for each pair of positions so it is computed only once.
- **Combine** Phase: Take the cheapest of the three choices and add 1.

## Algorithm

### Recursive Approach (without Dynamic Programming)

**Algorithm EditRecursive** (first, second, i, j)
```bash
    if i == length(first) then
        return length(second) - j
    endif
    if j == length(second) then
        return length(first) - i
    endif
    if first[i] == second[j] then
        return EditRecursive(first, second, i + 1, j + 1)
    endif
    return 1 + min(EditRecursive(first, second, i, j + 1),
                   EditRecursive(first, second, i + 1, j),
                   EditRecursive(first, second, i + 1, j + 1))
```

### Memoization (Top-Down Approach)

**Algorithm EditMemo** (first, second, i, j, memo)
```bash
    if i == length(first) then
        return length(second) - j
    endif
    if j == length(second) then
        return length(first) - i
    endif
    if (i, j) is in memo then
        return memo[(i, j)]
    endif
    if first[i] == second[j] then
        distance = EditMemo(first, second, i + 1, j + 1, memo)
    else
        distance = 1 + min(EditMemo(first, second, i, j + 1, memo),
                           EditMemo(first, second, i + 1, j, memo),
                           EditMemo(first, second, i + 1, j + 1, memo))
    endif
    memo[(i, j)] = distance
    return distance
```

### Tabulation (Bottom-Up Approach)

Here dp[i][j] is the distance between the first i characters of one string and the first j of the other.

**Algorithm EditTab** (first, second)
```bash
    let dp[0 ... m][0 ... n] be a new table
    for i = 0 to m
        dp[i][0] = i
    endfor
    for j = 0 to n
        dp[0][j] = j
    endfor
    for i = 1 to m
        for j = 1 to n
            if first[i - 1] == second[j - 1] then
                dp[i][j] = dp[i - 1][j - 1]
            else
                dp[i][j] = 1 + min(dp[i][j - 1], dp[i - 1][j], dp[i - 1][j - 1])
            endif
        endfor
    endfor
    return dp[m][n]
```

## Complexity

**Time and space complexity** (strings of length m and n):

| Approach | Time | Space |
|---|---|---|
| Recursive | O(3<sup>m + n</sup>) upper bound | O(m + n) call stack |
| Memoization | O(mn) | O(mn) |
| Tabulation | O(mn) | O(mn) |

## Walkthrough

"CAT" (rows) to "CUTS" (columns):

| | "" | C | U | T | S |
|---|---|---|---|---|---|
| "" | 0 | 1 | 2 | 3 | 4 |
| C | 1 | 0 | 1 | 2 | 3 |
| A | 2 | 1 | 1 | 2 | 3 |
| T | 3 | 2 | 2 | 1 | 2 |

The bottom right cell gives the answer, 2.

## Things to know

- **In this code**: every edit costs 1, the functions return the distance and not the list of edits, and upper and lower case letters are treated as different.
- **Saving space**: each row depends only on the row above, so two rows would be enough.
- **Recursion limit**: long strings, around 1000 characters, can make the recursive and memoized versions raise `RecursionError`. Use tabulation for long strings.

## Example Run

```bash
cd DynamicProgramming/StringDP/EditDistance
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Edit Distance or 'exit' to stop: recu
Enter the first string: CAT
Enter the second string: CUTS
Edit distance = 2

Enter 'recu' or 'memo' or 'tab' choice in Edit Distance or 'exit' to stop: tab
Enter the first string: kitten
Enter the second string: sitting
Edit distance = 3

Enter 'recu' or 'memo' or 'tab' choice in Edit Distance or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Edit Distance or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in Edit Distance or 'exit' to stop: exit
```
