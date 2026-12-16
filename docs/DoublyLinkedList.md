# DoublyLinkedList

## Overview
`DoublyLinkedList.py` implements a doubly linked list. Each `Node` stores a value in `data`, a reference to the next node in `next`, and a reference to the previous node in `prev`. The list is traversed from `head` to the last node, which points to `None`.

## How it works
- `InsertAtEnd(value)` walks to the last node and attaches a new node after it, setting the new node's `prev`.
- `InsertAtBeginning(value)` makes a new node point to the current head, updates the old head's `prev`, then makes the new node the head.
- `InsertAfterValue(value, x)` finds the first node whose `data` is `x` and inserts `value` after it. It returns `True` on success and `False` if `x` is not found.
- `deleteLL(value)` removes the first node whose `data` matches the value, relinking both neighbors. It returns `True` on success and `False` if the value is not found.
- `PrintLL()` prints every value in order, separated by `<-->`, and ends with `None`.

## Methods

| Method | Purpose |
|---|---|
| `InsertAtEnd(value)` | Adds a value to the end of the list |
| `InsertAtBeginning(value)` | Adds a value to the start of the list |
| `InsertAfterValue(value, x)` | Inserts a value after the first node holding `x` |
| `deleteLL(value)` | Removes the first node with the given value |
| `PrintLL()` | Prints the list from head to end |

## Example

```python
obj = DoublyLL()
obj.InsertAtEnd(10)
obj.InsertAtEnd(20)
obj.InsertAtBeginning(5)
obj.PrintLL()
```

Output:

```text
5 <--> 10 <--> 20 <--> None
```

## Output

![Output of DoublyLinkedList.py](images/doubly_linked_list_output.png)

```text
10 <--> 20 <--> 30 <--> None
59 <--> 10 <--> 20 <--> 30 <--> None
59 <--> 10 <--> 20 <--> 30 <--> None
59 <--> 10 <--> 20 <--> 30 <--> 67 <--> 500 <--> None
10 <--> 30 <--> 500 <--> None
```

The second `InsertAfterValue(20, 67)` call does nothing, because no node holds `67` at that point. The list is unchanged, which is why the first two lines of output after `InsertAfterValue` match.

## Limitations
- `deleteLL` removes only the first match. Duplicate values stay in the list.
- The class keeps only a `head` reference, so `InsertAtEnd` walks the whole list. This takes time proportional to the list's length.
- `InsertAfterValue` and `deleteLL` return `False` silently when the value is not found. Nothing is printed, so check the return value if you need to know.
- The argument order in `InsertAfterValue(value, x)` is easy to reverse. The new value comes first, and the existing value it is placed after comes second.