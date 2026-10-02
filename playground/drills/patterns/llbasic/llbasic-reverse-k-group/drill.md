# Reverse nodes in k-groups

**Hard** · Linked List manipulation — dummy head + per-group reversal with boundary pointers

## Goal
Reverse the nodes of the list `k` at a time and return the new head. A final group with fewer than `k` nodes stays in its original order.
Practise prev/curr/next rewiring inside a window while keeping pointers to the node before the window and the node after it.

## Contract
`reverse_k_group(head: Optional[ListNode], k: int) -> Optional[ListNode]`

- Rewire nodes; do not just swap values.
- `k >= 1`; `k` may exceed the list length (then nothing changes).
- Lists use the wire format `[1, 2, 3]` for `1 -> 2 -> 3`; `[]` is `None`.

## Edge cases
- Empty list returns `[]`.
- `k == 1` returns the list unchanged.
- Length divisible by `k`: every group is reversed.
- `k` larger than the length: unchanged.

## Examples
`head = [1, 2, 3, 4, 5], k = 2` → `[2, 1, 4, 3, 5]`.

`head = [1, 2, 3, 4, 5], k = 3` → `[3, 2, 1, 4, 5]`: the trailing `4, 5` is shorter than `k`.

## Constraints
- `0 <= length <= 5000`
- `1 <= k <= 5001`
- `-100 <= node.val <= 100`

## Target complexity
Time O(n), space O(1).
