# Singly linked list: insert, delete, search

**Medium** · Singly linked list — dummy head + prev pointer rewiring

## Goal
Implement a singly linked list from `ListNode`s with every basic operation. Practise the dummy-head technique: with a sentinel before the first node, every insert/delete is "find the node before position i, then rewire one or two `next` pointers".

## Contract
`class SinglyLinkedList` (build it from `ListNode(val, next)`; do not store the items in a Python list)
- `SinglyLinkedList()`: empty list.
- `insert_head(x: int) -> None`: new first node.
- `insert_tail(x: int) -> None`: new last node.
- `insert_at(i: int, x: int) -> bool`: insert so that `x` ends up at index `i`, valid for `0 <= i <= size`; returns `True`. Invalid `i` returns `False` and changes nothing.
- `delete_value(x: int) -> bool`: remove the first node whose value is `x`; `False` if there is none.
- `delete_index(i: int) -> Optional[int]`: remove the node at `0 <= i < size` and return its value; otherwise `None`.
- `search(x: int) -> int`: index of the first node with value `x`, or `-1`.
- `to_list() -> List[int]`: values from head to tail.
- `size() -> int`: number of nodes.

## Edge cases
- Deleting from an empty list: `delete_index` returns `None`, `delete_value` returns `False`.
- Deleting the last node must keep `insert_tail` working (update the tail pointer).
- `insert_at(size, x)` appends; negative indices are invalid.
- Duplicate values are allowed; `search` and `delete_value` use the first occurrence.

## Examples
`["SinglyLinkedList","insert_head","insert_head","insert_tail","insert_at","to_list","search","delete_value","delete_index","to_list","size","search"]`
with args `[[],[2],[1],[4],[2,3],[],[3],[2],[0],[],[],[9]]`
→ `[null,null,null,null,true,[1,2,3,4],2,true,1,[3,4],2,-1]`.

## Constraints
- At most 1000 operations.
- `-10^9 <= x <= 10^9`, `-1 <= i <= size + 1`.

## Target complexity
O(1) `insert_head` / `insert_tail` / `size`, O(n) for the index and value operations; O(n) space.
