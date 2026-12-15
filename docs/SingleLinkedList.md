# SingleLinkedList

## Overview
`SingleLinkedList.py` implements a singly linked list. Each `Node` stores a value in `info` and a reference to the next node in `next`. The list is traversed from `head` to the last node, which points to `None`.

## How it works
- `InsertAtEnd(value)` walks to the last node and attaches a new node after it.
- `InsertAtBeginning(value)` makes a new node point to the current head, then makes it the new head.
- `InsertAtSpecificPosition(index, value)` inserts a node at a 0-based index. Index `0` inserts at the beginning. Negative indexes and indexes past the end are rejected.
- `DeleteLL(value)` removes the first node whose `info` matches the value.
- `DisplayLinkedList()` prints every value in order, separated by `<-->`, and ends with `None`.

## Methods

| Method | Purpose |
|---|---|
| `InsertAtEnd(value)` | Adds a value to the end of the list |
| `InsertAtBeginning(value)` | Adds a value to the start of the list |
| `InsertAtSpecificPosition(index, value)` | Adds a value at the given position |
| `DeleteLL(value)` | Removes the first node with the given value |
| `DisplayLinkedList()` | Prints the list from head to end |

## Example

```python
obj = SingleLinkedList()
obj.InsertAtEnd(10)
obj.InsertAtEnd(20)
obj.InsertAtBeginning(5)
obj.DisplayLinkedList()
```



## Output

![Output of SingleLinkedList.py](images/single_linked_list_output.png)



## Limitations
- `DeleteLL` removes only the first match. Duplicate values stay in the list.
- Traversal starts at the head, so reaching a node near the end takes time proportional to the list's length.
- Deleting a value that is not in the list does nothing and prints nothing.