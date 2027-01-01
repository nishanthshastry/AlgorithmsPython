[Home](../README.md)

# Graph Algorithms

**Status:** 0 of 8 algorithms ready. A link means the code and notes are ready; the others are planned.

**Graph algorithms** work on points (vertices) joined by connections (edges).

## How it works

- **Model**: represent the problem as vertices and edges.
- **Traverse**: visit vertices in an order that suits the question.
- **Record**: keep what is known about each vertex, such as visited or shortest distance.

## When to use it

Use it when the problem is about things and the links between them, such as roads, networks or dependencies.

## Algorithms

| Algorithm | Problem it solves | Why you need it | Time |
|---|---|---|---|
| Breadth-First Search | Visit a graph level by level | Fewest-step paths | - |
| Depth-First Search | Explore one path fully before the next | Cycle detection, connectivity | - |
| Topological Sort | Order tasks after their prerequisites | Build systems, course planning | - |
| Dijkstra's Algorithm | Shortest paths with non-negative weights | Maps and network routing | - |
| Bellman-Ford Algorithm | Shortest paths with negative weights | Detecting negative cycles | - |
| Floyd-Warshall Algorithm | Shortest paths between every pair | Distance tables | - |
| Kruskal's Algorithm | Cheapest way to connect all points | Network design | - |
| Prim's Algorithm | The same, grown from one vertex | Cabling and pipeline layout | - |

## Study order

Start with the two searches, then shortest paths, then spanning trees.
