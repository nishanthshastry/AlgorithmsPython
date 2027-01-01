[Home](../README.md)

# Greedy Algorithms

**Status:** 0 of 4 algorithms ready. A link means the code and notes are ready; the others are planned.

A **greedy algorithm** builds an answer step by step, taking the choice that looks best right now and never undoing it.

## How it works

- **Order**: sort or rank the choices by a rule.
- **Choose**: take the best choice that is still allowed.
- **Repeat**: continue until nothing more can be added.

## When to use it

Use it when a best local choice can be shown to lead to a best overall answer. Compare with [Dynamic Programming](../DynamicProgramming/README.md), which weighs several choices before deciding.

## Algorithms

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| Activity Selection | Fit the most non-overlapping activities | Booking rooms and scheduling | - |
| Fractional Knapsack | Most value when items can be split | Shows where greedy works and 0/1 Knapsack does not | - |
| Huffman Coding | Shorter codes for frequent symbols | File compression | - |
| Job Sequencing with Deadlines | Earn the most from jobs with deadlines | Task scheduling | - |

## Study order

Start with Activity Selection, where the greedy rule is easiest to prove.
