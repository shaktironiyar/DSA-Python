# CircularQueue

## Overview
`CircularQueue.py` implements a fixed-size queue that treats its array as a circle. When `rear` reaches the end of the array, it wraps back to index 0, so slots freed at the front can be reused. Values are removed in first-in, first-out order.

## Why a circular queue instead of a linear queue
In a linear queue, `rear` only moves forward. Once it reaches the last index, the queue reports full, even if `dequeue` has freed slots at the front. Those slots are never reused until the whole queue is empty.

A circular queue fixes this by wrapping the indices around the array:

- The next position is calculated with the modulo operator: `rear = (rear + 1) % size`.
- When `rear` is at index 4 of a 5-slot array, the next position is `(4 + 1) % 5 = 0`, so it wraps to the start.
- This lets the queue use all of its space before reporting full.

The trade-off is slightly more complex full and empty checks.

## How it works
- `enqueue(value)` adds a value at the rear. If the rear is at the last index, it wraps to the start.
- `dequeue()` removes and prints the value at the front. The front also wraps to the start.
- The queue is full when the next rear position would land on the front.
- The queue is empty when no items remain. The message "queue is empty" is printed.

## Example

```python
Q = CircularQueue(5)
Q.enqueue(10)
Q.enqueue(20)
Q.dequeue()
Q.enqueue(30)
```

## Output

![Output of CircularQueue.py](images/circular_queue_output.png)



The `110` value is enqueued after `10` is dequeued. It goes into the slot that `10` freed at the front, which a linear queue cannot reuse.

## Limitations
- The size is fixed when the queue is created.
- The full and empty checks must be written carefully, because a front and rear that meet can mean either full or empty.