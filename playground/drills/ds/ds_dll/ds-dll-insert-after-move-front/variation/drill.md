# Doubly linked list: insert before, move to back, pop front

**Medium** · Doubly linked list — the mirror-image splices plus removal from the front

## Goal
Same primitives as the main drill, pointed the other way: insert before a node, move a node to the back, and remove from the front. Together these give a queue whose items can be re-prioritised in O(1).

## Contract
`class DoublyLinkedList` (unique integer keys)
- `insert_tail(key: int) -> bool`: append; `False` if `key` is present.
- `insert_before(target: int, key: int) -> bool`: insert `key` immediately before `target`; `False` (no change) if `target` is absent or `key` is present.
- `move_to_back(key: int) -> bool`: move the node to the back; `False` if absent.
- `pop_front() -> Optional[int]`: remove and return the front key; `None` when empty.
- `to_list() -> List[int]`, `to_list_reverse() -> List[int]`.

## Edge cases
- `pop_front()` on an empty list returns `None`.
- A popped key can be inserted again later.
- `insert_before` on the front node makes `key` the new front.

## Examples
`["DoublyLinkedList","insert_tail","insert_tail","insert_before","insert_before","move_to_back","to_list","pop_front","pop_front","to_list_reverse","insert_before"]`
with args `[[],[1],[2],[1,0],[2,5],[0],[],[],[],[],[1,3]]`
→ `[null,true,true,true,true,true,[1,5,2,0],1,5,[0,2],false]`.

## Constraints
- At most 1000 operations.
- `0 <= key, target <= 10^6`.

## Target complexity
O(1) per insert/move/pop, O(n) for the list dumps; O(n) space.
