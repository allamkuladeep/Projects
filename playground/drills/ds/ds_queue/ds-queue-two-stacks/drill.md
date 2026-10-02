# Queue using two stacks

**Easy** · Queue / deque — FIFO from two LIFOs, amortised O(1)

## Goal
Implement a FIFO queue using only two stacks (Python lists used strictly with `append` / `pop()` / `[-1]` / `len`). Practise the lazy-transfer technique: items are reversed once, from the input stack to the output stack, only when the output stack runs dry.

## Contract
`class MyQueue`
- `MyQueue()`: empty queue.
- `push(x: int) -> None`: add `x` at the back.
- `pop() -> Optional[int]`: remove and return the front item; `None` when empty.
- `peek() -> Optional[int]`: front item; `None` when empty.
- `empty() -> bool`, `size() -> int`.

## Edge cases
- `pop()` / `peek()` on an empty queue return `None`.
- Pushes after a partial drain must come out after the items already in the output stack.

## Examples
`["MyQueue","push","push","peek","pop","empty","push","pop","pop","pop","empty"]`
with args `[[],[1],[2],[],[],[],[3],[],[],[],[]]`
→ `[null,null,null,1,1,false,null,2,3,null,true]`.

## Constraints
- At most 1000 operations.
- `-10^9 <= x <= 10^9`.

## Target complexity
O(1) amortised per operation; O(n) space.
