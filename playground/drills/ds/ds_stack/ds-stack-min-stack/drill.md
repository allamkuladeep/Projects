# Min stack

**Medium** · Stack — auxiliary stack tracks the running minimum

## Goal
A stack that also reports its minimum in O(1). Practise the auxiliary-stack technique: alongside every pushed value, record the minimum of the stack at that moment, so popping restores the previous minimum for free.

## Contract
`class MinStack`
- `MinStack()`: empty stack.
- `push(x: int) -> None`.
- `pop() -> Optional[int]`: remove and return the top item; `None` when empty.
- `top() -> Optional[int]`: top item; `None` when empty.
- `get_min() -> Optional[int]`: smallest item currently in the stack; `None` when empty.
- `size() -> int`.

## Edge cases
- `pop()`, `top()` and `get_min()` on an empty stack return `None`.
- Duplicate minimums: popping one copy keeps the other as the minimum.
- Negative values and large magnitudes occur.

## Examples
`["MinStack","push","push","get_min","pop","get_min","pop","pop"]`
with args `[[],[3],[1],[],[],[],[],[]]`
→ `[null,null,null,1,1,3,3,null]`.
After popping 1 the minimum is back to 3; the last `pop()` is on an empty stack.

## Constraints
- At most 1000 operations.
- `-10^9 <= x <= 10^9`.

## Target complexity
O(1) per operation; O(n) space.
