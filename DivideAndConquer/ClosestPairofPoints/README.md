[Home](../../README.md) · [Divide and Conquer](../README.md)

# Closest Pair of Points

Given a set of points on a plane, find the two that are closest to each other.

## Why it matters

Comparing every pair of n points takes O(n<sup>2</sup>) time. Divide and conquer brings this down to O(n log n), because only a few points near the dividing line need to be checked across the two halves.

**Where it is used**
- Air and sea traffic control, to find the two craft closest to each other
- Collision detection in games and simulations
- Clustering and geographic data

## How it works

*Before the algorithm starts sort the points by x-coordinate.*

- **Divide** Phase: Split the points into two halves by a vertical line L.

- **Conquer** Phase: Recursively find the closest pair in each half.

- **Combine** Phase: Find the closest pair where one point is in the left half and the other is in the right half (the "strip" case).

## Algorithm

**Algorithm ClosestPairofPoints** (Px, Py)
```bash
    if |Px| ≤ 3
        Compute and return the closest pair by brute force
    else
        Let Qx, Rx = left and right halves of Px
        Let midpoint x̄ = x-coordinate of last point in Qx
        Partition Py into Qy and Ry, where Qy has points in Qx, Ry in Rx
        (dL, pairL) = Closest-Pair(Qx, Qy)
        (dR, pairR) = Closest-Pair(Rx, Ry)
        (d, bestPair) = min((dL, pairL), (dR, pairR))
        Build Sy = all points in Py such that |x - x̄| < d
        for i = 1 to |Sy| - 1
            for j = i+1 to min(i+7, |Sy|)
                if distance(Sy[i], Sy[j]) < d
                    (d, bestPair) = (distance(Sy[i], Sy[j]), (Sy[i], Sy[j]))
    return (d, bestPair)
```

### Closest Pair of Points - Divide And Conquer phases (_Detail breakdown_)

- **Divide** Phase:
    - Split Px into Qx and Rx (left and right halves), using the median x.
    - Partition Py into Qy and Ry corresponding to Qx and Rx.

- **Conquer** Phase:
    - Recursively compute closest pairs in each half.

- **Combine** Phase:
    - Compute minimum distance d from the two halves.
    - Construct the strip S: points within d of the dividing line, sorted by y.
    - For each point in S, check at most the next 7 points in S (this is a geometric property proved in CLRS).
    - Update the minimum if a closer pair is found in the strip.

## Complexity

**Time complexity**: The time complexity of Closest pair of Points algorithm is **O(n log n)**.
- Sorting by x and y at the start is O(n log n).
- Each recursive level splits in half and merging takes O(n) (processing the strip).
- There are O(logn) levels, so overall:
    - T(n) = 2T(n/2) + O(n) ⟹ T(n) = O(n log n) (by Master Theorem).

**Space complexity**: O(n) for the sorted lists.

## Walkthrough

Points: (2,3), (12,30), (40,50), (5,1), (12,10), (3,4)

1. Sort by x: (2,3), (3,4), (5,1), (12,10), (12,30), (40,50).
2. Split into a left half (first three) and a right half (last three).
3. The closest pair on the left is (2,3) and (3,4), at distance 1.414. On the right it is (12,10) and (12,30), at distance 20.
4. So d = 1.414. Check the strip of points within d of x = 12: nothing closer is found.
5. Answer: (2,3) and (3,4).

## Things to know

- **In this code**: pass at least two points.
- The code implements the above algorithm along with python based concepts for better working and efficient code
- The algorithm and concepts are referenced from the textbook "*Introduction to Algorithms 3rd edition* by - *Cormen, Leiserson, Rivest and Stein (CLRS)*"

## Example Run

```bash
cd DivideAndConquer/ClosestPairofPoints
```

```bash
python3 main.py

Enter 'CPP' or 'exit' choice : CPP
Enter number of points : 6

Enter each point as two numbers separated by space (e.g., 1 2):
Point 1: 2 3
Point 2: 12 30
Point 3: 40 50
Point 4: 5 1
Point 5: 12 10
Point 6: 3 4

Points you provided are -  [(2.0, 3.0), (12.0, 30.0), (40.0, 50.0), (5.0, 1.0), (12.0, 10.0), (3.0, 4.0)]

The closest pair of points is: ((2.0, 3.0), (3.0, 4.0))

Distance between them: 1.414214

Enter 'CPP' or 'exit' choice : exit
```

## Example of error handling

```bash
python3 main.py

Enter 'CPP' or 'exit' choice : c

Sorry that was an incorrect input - please type 'CPP' or 'exit' to stop.

Enter 'CPP' or 'exit' choice : e

Sorry that was an incorrect input - please type 'CPP' or 'exit' to stop.

Enter 'CPP' or 'exit' choice : 12

Sorry that was an incorrect input - please type 'CPP' or 'exit' to stop.

Enter 'CPP' or 'exit' choice : 1 2

Sorry that was an incorrect input - please type 'CPP' or 'exit' to stop.

Enter 'CPP' or 'exit' choice : exit
```
