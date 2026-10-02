# Linked-list stack

**Easy** · Stack — LIFO on a singly linked list (push/pop at the head)

## Goal
Implement an unbounded stack using `ListNode`s instead of a Python list. Practise the linked stack: the head is the top, so push and pop each rewrite a single pointer.

## Contract
`class LinkedStack` (store the items in `ListNode(val, next)` nodes)
- `LinkedStack()`: empty stack.
- `push(x: int) -> None`.
- `pop() -> Optional[int]`: remove and return the top item; `None` when empty.
- `peek() -> Optional[int]`: top item; `None` when empty.
- `size() -> int`, `is_empty() -> bool`.

## Edge cases
- `pop()` / `peek()` on an empty stack return `None`.
- Popping the last item makes the stack empty again; later pushes still work.

## Examples
`["LinkedStack","push","push","peek","pop","peek","size","pop","pop","is_empty"]`
with args `[[],[1],[2],[],[],[],[],[],[],[]]`
→ `[null,null,null,2,2,1,1,1,null,true]`.

## Constraints
- At most 1000 operations.
- `-10^9 <= x <= 10^9`.

## Target complexity
O(1) per operation; O(n) space.
