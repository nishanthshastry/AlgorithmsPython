[Home](../../../README.md) · [Dynamic Programming](../../README.md)

# Palindrome Partitioning

A palindrome reads the same forwards and backwards, such as "ABA". Given a string, what is the fewest number of cuts that splits it so that every piece is a palindrome?

For "AABCB" the answer is 1: "AA" | "BCB".

cuts(i) = 0 if text[i ... n - 1] is a palindrome, otherwise the smallest 1 + cuts(j), over every j where text[i ... j - 1] is a palindrome

cuts(i) is the answer for the part of the string that starts at position i.

## Why it matters

A string of n characters can be cut in 2<sup>n - 1</sup> ways. Taking the longest palindrome first does not work: for "AAABAA" it gives "AAA" | "B" | "AA" with 2 cuts, while "A" | "AABAA" needs only 1.

**Where it is used**
- Practice for DP over intervals, where a table records facts about every piece of a string
- The same cut-into-valid-pieces pattern splits text into words from a dictionary
- Studying palindromic structure in DNA sequences

## How it works

- **Divide** Phase: Choose a palindrome at the start, which leaves a smaller string to split.
- **Conquer** Phase: Solve each sub-problem, either recursively (top-down) or iteratively (bottom-up).
- **Store** Phase: Save the answer for each position so it is computed only once.
- **Combine** Phase: Keep the choice that needs the fewest cuts.

## Algorithm

### Recursive Approach (without Dynamic Programming)

**Algorithm CutsRecursive** (text, i)
```bash
    if text[i ... n - 1] is a palindrome then
        return 0
    endif
    best = n
    for j = i + 1 to n - 1
        if text[i ... j - 1] is a palindrome then
            best = min(best, 1 + CutsRecursive(text, j))
        endif
    endfor
    return best
```

### Memoization (Top-Down Approach)

**Algorithm CutsMemo** (text, i, memo)
```bash
    if i is in memo then
        return memo[i]
    endif
    if text[i ... n - 1] is a palindrome then
        return 0
    endif
    best = n
    for j = i + 1 to n - 1
        if text[i ... j - 1] is a palindrome then
            best = min(best, 1 + CutsMemo(text, j, memo))
        endif
    endfor
    memo[i] = best
    return best
```

### Tabulation (Bottom-Up Approach)

Here cuts[end] is the answer for text[0 ... end], and palindrome[start][end] records whether text[start ... end] is a palindrome.

**Algorithm CutsTab** (text)
```bash
    for end = 0 to n - 1
        best = end
        for start = 0 to end
            if text[start] == text[end] and (end - start < 2 or palindrome[start + 1][end - 1]) then
                palindrome[start][end] = true
                if start == 0 then
                    best = 0
                else
                    best = min(best, cuts[start - 1] + 1)
                endif
            endif
        endfor
        cuts[end] = best
    endfor
    return cuts[n - 1]
```

## Complexity

**Time and space complexity** (string of length n):

| Approach | Time | Space |
|---|---|---|
| Recursive | O(n 2<sup>n</sup>) upper bound | O(n<sup>2</sup>) for slices on the call stack |
| Memoization | O(n<sup>3</sup>) upper bound | O(n<sup>2</sup>) for slices on the call stack |
| Tabulation | O(n<sup>2</sup>) | O(n<sup>2</sup>) |

Tabulation is faster than memoization here because it reuses the palindrome results instead of reversing each piece again.

## Walkthrough

Tabulation for "AABCB":

| end | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Text so far | A | AA | AAB | AABC | AABCB |
| Best split | A | AA | AA, B | AA, B, C | AA, BCB |
| cuts[end] | 0 | 0 | 1 | 2 | 1 |

The last column gives the answer, 1.

## Things to know

- **In this code**: the functions return the number of cuts, not the pieces, and upper and lower case letters are treated as different.
- **Recursion limit**: long strings, around 1000 characters, can make the recursive and memoized versions raise `RecursionError`. Use tabulation for long strings.

## Example Run

```bash
cd DynamicProgramming/StringDP/PalindromePartitioning
```

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Palindrome Partitioning or 'exit' to stop: recu
Enter the string: AABCB
Minimum number of cuts = 1

Enter 'recu' or 'memo' or 'tab' choice in Palindrome Partitioning or 'exit' to stop: tab
Enter the string: AAABAA
Minimum number of cuts = 1

Enter 'recu' or 'memo' or 'tab' choice in Palindrome Partitioning or 'exit' to stop: exit
```

## Example of error handling

```bash
python3 main.py

Enter 'recu' or 'memo' or 'tab' choice in Palindrome Partitioning or 'exit' to stop: rec
Sorry that was an incorrect input - please type 'recu' or 'memo' or 'tab' or 'exit' to stop.

Enter 'recu' or 'memo' or 'tab' choice in Palindrome Partitioning or 'exit' to stop: exit
```
