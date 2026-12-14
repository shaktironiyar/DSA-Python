# LinearQueue

## Overview
`LinearQueue.py` implements a fixed-size queue using a Python list. Values are added at the rear and removed from the front, in first-in, first-out order.

## How it works
- `enqueue(value)` adds a value at the rear.
- `dequeue()` removes and prints the value at the front.
- When the last item is removed, `front` and `rear` reset to `-1` so the queue can be reused from the start.
- The queue is full when `rear` reaches the last index.

## Methods

| Method | Purpose |
|---|---|
| `__init__(size)` | Creates a queue with a fixed size |
| `enqueue(value)` | Adds a value to the rear, or reports that the queue is full |
| `dequeue()` | Removes the front value, or reports that the queue is empty |

## Example

```python
Q = LinearQueue(5)
Q.dequeue()
Q.enqueue(100)
Q.enqueue(10)
```

## Output

![Output of LinearQueue.py](images/linear_queue_output.png)

```text
Linear queue is empty
100 is enqueued
10 is enqueued
70 is enqueued
90 is enqueued
19 is enqueued
linear queue is full
100 is dequeued
10 is dequeued
70 is dequeued
90 is dequeued
19 is dequeued
Linear queue is empty
```

## Limitations
- After items are removed from the front, the freed space at the front is not reused. The queue reports full once `rear` reaches the last index. A circular queue solves this.