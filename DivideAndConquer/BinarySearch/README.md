[Home](../../README.md) · [Divide and Conquer](../README.md)

# Binary Search

Given a sorted list and a value, find the position of that value, or report that it is not there.

## Why it matters

Looking for a value one element at a time takes up to n comparisons. If the data is sorted, binary search needs only about log<sub>2</sub>n: around 20 for a million elements.

**Where it is used**
- Looking up a record by key in sorted data, such as a database index
- `git bisect`, which finds the commit that introduced a bug
- Finding the first or last position that satisfies a condition, through Python's `bisect` module

## How it works

- **Divide** Phase: In binary search, the "divide" step involves calculating the middle index of the current search space and comparing the target value to the element at that index.
- **Conquer** Phase: Based on the comparison, the algorithm "conquers" by narrowing the search space to either the left or right half of the array, depending on whether the target is smaller or larger than the middle element.
- **Combine** Phase: Since the search space is repeatedly halved, the algorithm quickly converges to the target value or determines that it is not present in the array.

## Algorithm

### Iterative Approach

**Algorithm BinarySearch** (Array, low, high, element)
```bash
    while low <= high
        mid = low + (high - low) // 2
        if Array[mid] == element then
            return mid
        else if Array[mid] < element then
            low = mid + 1        // ignore the left half
        else
            high = mid - 1       // ignore the right half
        endif
    endwhile
    return "Element Not Present"
```

### Recursive Approach

**Algorithm BinarySearch** (Array, low, high, element)
```bash
    if low > high then
        return "Element Not Present"
    endif
    mid = low + (high - low) // 2
    if Array[mid] == element then
        return mid
    else if Array[mid] > element then
        return BinarySearch(Array, low, mid - 1, element)     // left half
    else
        return BinarySearch(Array, mid + 1, high, element)    // right half
    endif
```

## Complexity

**Time complexity**: Binary search has a logarithmic time complexity **O(log n)** which makes it significantly faster than linear search for large datasets.

**Space complexity**: O(1) for the iterative approach, O(log n) call stack for the recursive one.

## Walkthrough

Search for 10 in `[1, 2, 4, 10, 11]`:

| Step | low | high | mid | Array[mid] | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 4 | 4 < 10, search the right half |
| 2 | 3 | 4 | 3 | 10 | Found at position 3 |

## Things to know

- **In this code**: both functions call `sorted()` first, so you can pass an unsorted list. That costs O(n log n) on every call, including every recursive call, so the O(log n) bound applies to the search itself. The returned position refers to the sorted list.
- The array must be sorted for binary search to work efficiently.

## Example Run

```bash
cd DivideAndConquer/BinarySearch
```

```bash
python3 main.py
Enter 'iter' or 'recu' choice in Binary search : iter
Enter number of elements : 5

Enter the numbers : 1 10 11 2 4

Your Array is -  [1, 10, 11, 2, 4]

Your Array when sorted is -  [1, 2, 4, 10, 11]
Enter the search number from your array : 4
Element is present and its at position 2 in the sorted array
Enter 'iter' or 'recu' choice in Binary search : recu
Enter number of elements : 5

Enter the numbers : 1 3 8 2 0

Your Array is -  [1, 3, 8, 2, 0]

Your Array when sorted is -  [0, 1, 2, 3, 8]
Enter the search number from your array : 0
Element is present and its at position 0 in the sorted array
Enter 'iter' or 'recu' choice in Binary search : exit
```

## Example of error handling

```bash
python3 main.py
Enter 'iter' or 'recu' choice in Binary search : ite

Sorry that was an incorrect input - please type 'iter' or 'recu' or 'exit' to stop.
Enter 'iter' or 'recu' choice in Binary search : rec

Sorry that was an incorrect input - please type 'iter' or 'recu' or 'exit' to stop.
Enter 'iter' or 'recu' choice in Binary search : test

Sorry that was an incorrect input - please type 'iter' or 'recu' or 'exit' to stop.
Enter 'iter' or 'recu' choice in Binary search : exit
```
