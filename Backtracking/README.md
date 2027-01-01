[Home](../README.md)

# Backtracking

**Status:** 0 of 5 algorithms ready. A link means the code and notes are ready; the others are planned.

**Backtracking** builds a solution one choice at a time and steps back as soon as a choice cannot lead to a valid answer.

## How it works

- **Choose**: add one choice to the partial solution.
- **Check**: see whether the rules still hold.
- **Explore**: continue with the next choice.
- **Undo**: remove the choice and try another.

## When to use it

Use it when you need to find one or all arrangements that satisfy a set of rules.

## Algorithms

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| Permutations and Combinations | List every ordering or selection | The base pattern for the others | - |
| N-Queens | Place N queens so none attack each other | Classic constraint search | - |
| Sudoku Solver | Fill a grid that follows the rules | Puzzle and constraint solving | - |
| Rat in a Maze | Find paths through a grid with walls | Path finding | - |
| Graph Coloring | Colour neighbours differently | Timetabling | - |

## Study order

Start with Permutations and Combinations, which gives the basic pattern.
