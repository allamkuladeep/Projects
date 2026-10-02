# Doubly linked list with head/tail sentinels

**Easy** · Doubly linked list — sentinels make every insert/unlink branch-free

## Goal
Implement a doubly linked list of unique integer keys with O(1) insert at either end and O(1) delete by key. Practise the sentinel technique: two dummy nodes bracket the list so insert and unlink never special-case an empty list, the head, or the tail.

## Contract
`class DoublyLinkedList` (use your own node class with `prev`/`next`; keep a `dict` from key to node)
- `DoublyLinkedList()`: empty list.
- `insert_head(key: int) -> bool`: add `key` at the front. If `key` is already in the list, change nothing and return `False`; otherwise `True`.
- `insert_tail(key: int) -> bool`: same, at the back.
- `delete(key: int) -> bool`: unlink the node holding `key`; `False` if absent.
- `to_list() -> List[int]`: keys front to back (walk `next`).
- `to_list_reverse() -> List[int]`: keys back to front (walk `prev`). This checks your `prev` pointers.
- `size() -> int`.

## Edge cases
- Operations on an empty list: `delete` returns `False`, both lists are `[]`.
- Inserting a duplicate key returns `False` and does not move the existing node.
- Deleting the only node leaves an empty list that still accepts inserts.

## Examples
`["DoublyLinkedList","insert_head","insert_head","insert_tail","insert_tail","to_list","delete","to_list","to_list_reverse","size","delete"]`
with args `[[],[2],[1],[3],[2],[],[2],[],[],[],[9]]`
→ `[null,true,true,true,false,[1,2,3],true,[1,3],[3,1],2,false]`.

## Constraints
- At most 1000 operations.
- `0 <= key <= 10^6`.

## Target complexity
O(1) insert/delete/size, O(n) for the two list dumps; O(n) space.
