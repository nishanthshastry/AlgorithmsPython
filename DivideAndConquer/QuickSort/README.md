[Home](../../README.md) · [Divide and Conquer](../README.md)

# Quick Sort

Given a list of numbers, put them in ascending order, in place, by splitting them around a pivot value.

## Why it matters

Quick Sort sorts inside the original array, without the extra arrays Merge Sort needs, and is usually very fast in practice. Its partition step is also useful on its own.

**Where it is used**
- General-purpose sorting in many language libraries, usually in a hybrid form such as introsort
- Quickselect, which finds the k-th smallest element without sorting everything

## How it works

- **Divide** Phase: Choose a pivot and partition the array into two sub-arrays elements <= pivot and elements > pivot, placing the pivot in its correct position.
- **Conquer** Phase: Recursively apply Quick Sort to the left and right sub-arrays.
- **Merge** Phase: No explicit merge; the sorted sub-arrays and pivot naturally form the sorted array as recursion unwinds.

## Algorithm

**Algorithm QuickSort** (A, p, r)
```bash
    if p < r then
        q = Partition(A, p, r)
        QuickSort(A, p, q-1)
        QuickSort(A, q+1, r)
    endif
```

**Algorithm Partition** (A, p, r)
```bash
    x = A[r]
    i = p - 1
    for j = p to r - 1
        if A[j] <= x then
            i = i + 1
            exchange A[i] with A[j]
        endif
    endfor
    exchange A[i+1] with A[r]
    return i + 1
```

## Complexity

**Time complexity**: The time complexity of Quick Sort,
- Average Case: **O(n log n)**
- Worst Case: **O(n<sup>2</sup>)**

**Space complexity**: O(log n) call stack on average, O(n) in the worst case.

## Walkthrough

Partition `[3, 7, 1, 9, 4]` with the last element, 4, as the pivot:

```text
[3, 7, 1, 9, 4]     pivot = 4
[3, 1, 7, 9, 4]     the values smaller than 4 are moved to the front
[3, 1, 4, 9, 7]     the pivot is swapped into its final position
```

Then sort `[3, 1]` and `[9, 7]` the same way, which gives `[1, 3, 4, 7, 9]`.

## Things to know

- **Worst case**: this code always picks the last element as the pivot, so already sorted input is the worst case. With Python's default recursion limit, sorting 1000 already sorted numbers raises `RecursionError`. Choosing a random pivot makes this very unlikely.
- The code implements the above algorithm along with python based concepts for better working and efficient code

## Example Run

```bash
cd DivideAndConquer/QuickSort
```

```bash
python3 main.py

Enter 'Qsort' or 'exit' choice : Qsort
Enter number of elements : 6

Enter array elements : 100 23 30 98 1 0

Your Array is -  [100, 23, 30, 98, 1, 0]

Array when sorted with 'Quick Sort' is -  [0, 1, 23, 30, 98, 100]

Enter 'Qsort' or 'exit' choice : Qsort
Enter number of elements : 5     

Enter array elements : 12 3 4 55 9

Your Array is -  [12, 3, 4, 55, 9]

Array when sorted with 'Quick Sort' is -  [3, 4, 9, 12, 55]

Enter 'Qsort' or 'exit' choice : exit
```

## Example of error handling

```bash
python3 main.py

Enter 'Qsort' or 'exit' choice : eer

Sorry that was an incorrect input - please type 'Qsort' or 'exit' to stop.

Enter 'Qsort' or 'exit' choice : 112

Sorry that was an incorrect input - please type 'Qsort' or 'exit' to stop.

Enter 'Qsort' or 'exit' choice : qsort

Sorry that was an incorrect input - please type 'Qsort' or 'exit' to stop.

Enter 'Qsort' or 'exit' choice : sort

Sorry that was an incorrect input - please type 'Qsort' or 'exit' to stop.

Enter 'Qsort' or 'exit' choice : exit
```

## References

- (_Ref geeksforgeeks link_ - _[https://www.geeksforgeeks.org/quick-sort-algorithm/](https://www.geeksforgeeks.org/quick-sort-algorithm/)_)
