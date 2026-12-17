# Selection Sort

## Overview
`SelectionSort.py` sorts a list of numbers in ascending order using selection sort. On each pass, the function finds the smallest value in the unsorted part of the list and swaps it into the next position from the left.

## How it works
- The outer loop runs `length - 1` passes, where `length` is the length of the list.
- For pass `i`, `small_data` starts as `data[i]`, and `pos` starts as `i`.
- The inner loop checks every value to the right of `i`. Whenever it finds a smaller value, it records that value and its position.
- After the inner loop, the smallest value is swapped into position `i`, unless it is already there.
- After pass `i`, the first `i + 1` values are in their final positions.

## Methods

| Function | Purpose |
|---|---|
| `SelectionSort(data)` | Sorts the list in place and returns it |

## Example

```python
print(SelectionSort([5, 2, 9, 1]))
```

Output:

```text
[1, 2, 5, 9]
```

## Output

```text
[8, 23, 45, 54, 56, 78]
```

## Complexity

| Case | Time | Space |
|---|---|---|
| Best | O(n²) | O(1) |
| Average | O(n²) | O(1) |
| Worst | O(n²) | O(1) |

Selection sort makes at most `n - 1` swaps, which is fewer than bubble sort usually makes. It sorts in place, so it uses only a fixed amount of extra memory.

## Limitations
- Selection sort is slow on large lists. Its time grows with the square of the list length, even when the list is already sorted.
- It is not stable. A swap can move a value past an equal value, so equal values may change their order. For example, in `[2a, 2b, 1]`, the swap moves `2a` after `2b`.
- The function changes the list you pass in, not just the returned copy.
- The parameter name `data` is clear, but the inner loop's `small_data` holds a value while `pos` holds its index. Keeping both is what allows the swap at the end.