# Merge Sort

## Overview
`MergeSort.py` sorts a list of numbers in ascending order using merge sort. The `Divide` function splits the list into halves, sorts each half recursively, and then calls `merge` to combine two sorted halves into one sorted section. The list is changed in place, so `Divide` returns nothing and the sorted result is read from `arr`.

## Divide and conquer
Merge sort follows the divide and conquer method, which solves a problem in three steps:

1. **Divide:** Split the problem into smaller subproblems of the same kind. Here, `m = (l + r) // 2` splits the section `arr[l..r]` into `arr[l..m]` and `arr[m+1..r]`.
2. **Conquer:** Solve each subproblem. Here, the two recursive calls `Divide(arr, l, m)` and `Divide(arr, m+1, r)` sort each half. A section with one element is already sorted, so the recursion stops when `l < r` is false.
3. **Combine:** Join the solutions into one. Here, `merge(arr, l, m, r)` combines two sorted halves into one sorted section.

For the input `[78, 43, 23, 56, 87, 34, 10]`, the splitting looks like this:

```text
[78, 43, 23, 56, 87, 34, 10]
├── [78, 43, 23, 56]
│   ├── [78, 43]  → sorted → [43, 78]
│   └── [23, 56]  → sorted → [23, 56]
│   merge → [23, 43, 56, 78]
└── [87, 34, 10]
    ├── [87, 34]  → sorted → [34, 87]
    └── [10]      → already sorted
    merge → [10, 34, 87]
final merge → [10, 23, 34, 43, 56, 78, 87]
```

## How it works
- `Divide(arr, l, r)` does nothing when `l >= r`, because a section with zero or one element is already sorted.
- Otherwise, it finds the middle index `m`, sorts the left half, sorts the right half, and merges them.
- `merge(arr, l, m, r)` copies the left half into `L` and the right half into `R`.
- Two pointers, `i` for `L` and `j` for `R`, walk through both halves. The smaller value goes into `arr[k]`, and the pointer for that half moves forward.
- When one half is used up, the remaining values from the other half are copied into `arr`.

## Methods

| Function | Purpose |
|---|---|
| `Divide(arr, l, r)` | Recursively sorts `arr[l..r]` in place |
| `merge(arr, l, m, r)` | Merges two sorted sections `arr[l..m]` and `arr[m+1..r]` |

## Dry run

Input: `arr = [78, 43, 23, 56, 87, 34, 10]`, called as `Divide(arr, 0, 6)`.

**Step 1: `Divide(0, 6)`**, `m = 3`. Sort the left half `0..3`, then the right half `4..6`, then merge.

**Step 2: `Divide(0, 3)`**, `m = 1`.
- `Divide(0, 1)`, `m = 0`. Then `merge(0, 0, 1)` compares `78` and `43`. `43` is smaller, so it goes first. The array becomes `[43, 78, 23, 56, 87, 34, 10]`.
- `Divide(2, 3)`, `m = 2`. Then `merge(2, 2, 3)` compares `23` and `56`. `23` is already first, so the array is unchanged.
- `merge(0, 1, 3)`: `L = [43, 78]`, `R = [23, 56]`.
  - `43` vs `23` → place `23`
  - `43` vs `56` → place `43`
  - `78` vs `56` → place `56`
  - Left has `78` left → place `78`
  - Array: `[23, 43, 56, 78, 87, 34, 10]`

**Step 3: `Divide(4, 6)`**, `m = 5`.
- `Divide(4, 5)`, `m = 4`. Then `merge(4, 4, 5)` compares `87` and `34`. `34` goes first. Array: `[..., 34, 87, 10]`.
- `Divide(6, 6)` does nothing.
- `merge(4, 5, 6)`: `L = [34, 87]`, `R = [10]`.
  - `34` vs `10` → place `10`
  - Right is empty, so copy the rest of `L`: `34`, `87`
  - Array: `[23, 43, 56, 78, 10, 34, 87]`

**Step 4: `merge(0, 3, 6)`**: `L = [23, 43, 56, 78]`, `R = [10, 34, 87]`.
- `23` vs `10` → place `10`
- `23` vs `34` → place `23`
- `43` vs `34` → place `34`
- `43` vs `87` → place `43`
- `56` vs `87` → place `56`
- `78` vs `87` → place `78`
- Left is empty, so copy the rest of `R`: `87`

Final array: `[10, 23, 34, 43, 56, 78, 87]`

## Example

```python
arr = [5, 2, 9, 1]
Divide(arr, 0, len(arr) - 1)
print(arr)
```

Output:

```text
[1, 2, 5, 9]
```

## Output

```text
[10, 23, 34, 43, 56, 78, 87]
```

## Complexity

| Case | Time | Space |
|---|---|---|
| Best | O(n log n) | O(n) |
| Average | O(n log n) | O(n) |
| Worst | O(n log n) | O(n) |

**Time:** The list is halved about log₂(n) times. At each level, `merge` processes every element once, which takes O(n) work. That gives O(n log n) in every case, because the splitting always happens regardless of the input order.

**Space:** `merge` creates the arrays `L` and `R`, which together hold up to `n` values at the top level. The recursion also uses O(log n) stack frames. The total extra space is O(n).

## Limitations
- It uses O(n) extra memory for `L` and `R`, so it is not an in-place sort.
- It is not stable with the current comparison. When `L[i]` equals `R[j]`, the `else` branch takes the value from `R` first, so equal values can change their order. Changing `L[i] < R[j]` to `L[i] <= R[j]` makes it stable.
- The function name `Divide` describes only the first step. A name such as `merge_sort` would be clearer.
- Recursion depth grows with log n, so it is safe for normal list sizes in Python.