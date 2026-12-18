# Insertion Sort

## Overview
`InsertionSort.py` sorts a list of numbers in ascending order using insertion sort. The list is treated as a sorted part on the left and an unsorted part on the right. Each new value is taken from the unsorted part and inserted into its correct place in the sorted part.

## How it works
- The outer loop starts at index `1`, so the first value counts as already sorted.
- `key` holds the value being inserted, and `j` starts at the last index of the sorted part.
- The while loop shifts every larger value one position to the right until it finds the place for `key`.
- After the loop, `key` is placed at `j + 1`.
- After pass `i`, the first `i + 1` values are sorted.

## Methods

| Function | Purpose |
|---|---|
| `InsertionSort(data)` | Sorts the list in place and returns it |

## Example

```python
print(InsertionSort([5, 2, 9, 1]))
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
| Best | O(n) | O(1) |
| Average | O(n²) | O(1) |
| Worst | O(n²) | O(1) |

The best case happens when the list is already sorted, because the while loop never shifts anything. The sort is stable, since the comparison is strict (`key < data[j]`), so equal values are never moved past each other.

## Limitations
- On large or mostly unsorted lists, the time grows with the square of the list length.
- The function changes the list you pass in, not just the returned copy.
- The function depends on the `data` parameter. An earlier version used the global name `list` by mistake, which only worked when the caller passed that same name.