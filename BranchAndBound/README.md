[Home](../README.md)

# Branch and Bound

**Status:** 0 of 3 algorithms ready. A link means the code and notes are ready; the others are planned.

**Branch and Bound** searches all choices but skips any branch that cannot beat the best answer found so far.

## How it works

- **Branch**: split the choices into smaller sets.
- **Bound**: estimate the best result each set could give.
- **Prune**: drop sets that cannot beat the best answer found so far.

## When to use it

Use it when you need the best answer to a hard optimisation problem.

## Algorithms

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| 0/1 Knapsack (Branch and Bound) | Most value within a weight limit | Handles large capacities | - |
| Travelling Salesman Problem | Shortest tour through every city | Delivery routing | - |
| Job Assignment Problem | Give each worker one job at least cost | Resource allocation | - |

## Study order

Start with 0/1 Knapsack, which can be compared with the Dynamic Programming version.
