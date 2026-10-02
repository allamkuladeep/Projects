# Remove the k-th node from the end

**Medium** · Singly linked list — fixed gap + dummy head

## Goal
Delete the k-th node from the end in one pass and return the head. The twist: you need the node *before* the target, and the target may be the head, so start both pointers at a dummy node.

## Contract
`remove_kth_from_end(head: Optional[ListNode], k: int) -> Optional[ListNode]`
- `1 <= k <= length`, the list is never empty.
- Return the head of the list after the removal (`[]` when it becomes empty).

## Edge cases
- Removing the only node returns `[]`.
- `k == length` removes the head.
- `k == 1` removes the last node.

## Examples
`head = [1,2,3,4,5], k = 2` → `[1,2,3,5]`.
`head = [1], k = 1` → `[]`.

## Constraints
- `1 <= number of nodes <= 5000`, `1 <= k <= number of nodes`
- `-10^9 <= node.val <= 10^9`

## Target complexity
Time O(n), space O(1).
