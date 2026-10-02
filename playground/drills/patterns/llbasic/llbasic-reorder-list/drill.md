# Reorder list L0 Ln L1 Ln-1 ...

**Medium** · Linked List manipulation — middle, reverse the second half, weave

## Goal
Reorder `L0 -> L1 -> ... -> Ln` into `L0 -> Ln -> L1 -> Ln-1 -> L2 -> ...` in place, by rewiring nodes.
Practise composing linked-list moves: split at the middle, reverse one half, and merge alternately.

## Contract
`reorder_list(head: Optional[ListNode]) -> None`

- Modify the list in place; the return value is ignored. The checked output is the list starting at the original `head`.
- Do not change node values.
- Lists use the wire format `[1, 2, 3]` for `1 -> 2 -> 3`; `[]` is `None`.

## Edge cases
- Empty list and a single node are unchanged.
- Two nodes are unchanged.
- Odd length: the middle node ends up last.

## Examples
`head = [1, 2, 3, 4]` → `[1, 4, 2, 3]`.

`head = [1, 2, 3, 4, 5]` → `[1, 5, 2, 4, 3]`.

## Constraints
- `0 <= length <= 5000`
- `-1000 <= node.val <= 1000`

## Target complexity
Time O(n), space O(1).
