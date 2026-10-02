# k-th node from the end

**Easy** · Singly linked list — two pointers with a fixed gap

## Goal
Return the k-th node counted from the end (k = 1 is the last node) in a single pass. Practise the fixed-gap two-pointer technique: open a gap of k nodes, then slide both pointers together.

## Contract
`kth_from_end(head: Optional[ListNode], k: int) -> Optional[ListNode]`
- `1 <= k <= length`, and the list is never empty.
- Return the node itself; the checker reports it as its 0-based index in the input list.

## Edge cases
- `k == 1` returns the last node.
- `k == length` returns the head (`0`).
- A one-node list with `k == 1` returns that node.

## Examples
`head = [1,2,3,4,5], k = 2` → `3` (the node with value 4).
`head = [7], k = 1` → `0`.

## Constraints
- `1 <= number of nodes <= 5000`, `1 <= k <= number of nodes`
- `-10^9 <= node.val <= 10^9`

## Target complexity
Time O(n), space O(1).
