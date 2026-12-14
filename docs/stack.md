# Stack

## Overview
`stack.py` implements a stack, a last-in, first-out (LIFO) structure. The most recently pushed element is the first one popped. The stack has a fixed capacity of 5 elements.

## How it works
- Pushing adds an element to the top.
- Popping removes the element at the top.
- The stack is full after 5 pushes and empty when nothing is left to pop.

## Output

![Output of stack.py](images/stack_output.png)

```text
stack is empty
pushed element:10
pushed element:20
pushed element:30
pushed element:60
pushed element:100
stack is full
popped element:100
popped element:60
popped element:30
popped element:20
popped element:10
stack is empty
```

## Limitations
- The capacity is fixed when the stack is created, so it cannot grow.