# Doubly linked list: insert after a node and move to front

**Medium** · Doubly linked list — O(1) splicing at an arbitrary node

## Goal
Support inserting a new key right after an existing key, and moving an existing key to the front, both in O(1). Practise reusing two primitives (insert-between and unlink) on top of head/tail sentinels and a key -> node map. This is the core of an LRU cache.

## Contract
`class DoublyLinkedList` (unique integer keys)
- `DoublyLinkedList()`: empty list.
- `insert_tail(key: int) -> bool`: append `key`; `False` (no change) if `key` is already present.
- `insert_after(target: int, key: int) -> bool`: insert `key` immediately after `target`. Returns `False` and changes nothing if `target` is absent or `key` is already present.
- `move_to_front(key: int) -> bool`: move the node to the front; `False` if absent. Moving the current front node returns `True` and changes nothing.
- `to_list() -> List[int]`: keys front to back.
- `to_list_reverse() -> List[int]`: keys back to front via `prev`.

## Edge cases
- `insert_after` where `target` is the last node makes `key` the new last node.
- `insert_after(x, x)` returns `False` (the key already exists).
- `move_to_front` on an empty list returns `False`.

## Examples
`["DoublyLinkedList","insert_tail","insert_tail","insert_after","insert_after","insert_after","move_to_front","to_list","to_list_reverse","move_to_front","move_to_front","insert_after"]`
with args `[[],[1],[2],[1,5],[2,6],[9,7],[6],[],[],[6],[4],[6,1]]`
→ `[null,true,true,true,true,false,true,[6,1,5,2],[2,5,1,6],true,false,false]`.

## Constraints
- At most 1000 operations.
- `0 <= key, target <= 10^6`.

## Target complexity
O(1) per insert/move, O(n) for the list dumps; O(n) space.
