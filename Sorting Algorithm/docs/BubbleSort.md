# Bubble Sort

## Overview
`BubbleSort.py` sorts a list of numbers in ascending order using bubble sort. The function repeatedly compares neighboring values and swaps them when they are out of order. After each pass, the largest remaining value has moved to the end of the list.

## How it works
- The outer loop runs `n - 1` passes, where `n` is the length of the list.
- Each pass compares `list[j]` with `list[j + 1]` for every index up to the unsorted part of the list.
- If `list[j]` is greater than `list[j + 1]`, the two values are swapped.
- After pass `i`, the last `i + 1` values are in their final positions.

## Methods

| Function | Purpose |
|---|---|
| `BubbleSort(list)` | Sorts the list in place and returns it |

## Example

```python
print(BubbleSort([5, 2, 9, 1]))
```

Output:

```text
[1, 2, 5, 9]
```

## Output

```text
[12, 23, 43, 56, 89, 90]
```

## Complexity

| Case | Time | Space |
|---|---|---|
| Best | O(n²) | O(1) |
| Average | O(n²) | O(1) |
| Worst | O(n²) | O(1) |

The sort is stable, so equal values keep their original order. It also sorts in place, which means it uses only a fixed amount of extra memory.

## Limitations
- Bubble sort is slow on large lists. Its time grows with the square of the list length.
- The function always runs every pass, even when the list is already sorted. Adding an early exit that stops when a pass makes no swaps would make sorted input take O(n) time.
- The function changes the list you pass in, not just the returned copy.
- The parameter name `list` hides Python's built-in `list` type inside the function. Renaming it to `arr` avoids confusion.