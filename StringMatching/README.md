[Home](../README.md)

# String Matching

**Status:** 0 of 3 algorithms ready. A link means the code and notes are ready; the others are planned.

**String matching** finds where a pattern occurs inside a longer text.

## How it works

- **Align**: place the pattern at a position in the text.
- **Compare**: check the characters or a hash of them.
- **Shift**: move the pattern forward and repeat.

## When to use it

Use it when you search text, logs or sequences.

## Algorithms

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| Naive String Search | Check every starting position | The baseline | - |
| Rabin-Karp Algorithm | Compare hashes before characters | Searching for many patterns | - |
| Knuth-Morris-Pratt (KMP) Algorithm | Never re-read matched text | Fast single-pattern search | - |

## Study order

Start with the naive search, then see what the other two avoid repeating.
