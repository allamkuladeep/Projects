# Odd-even list by position

**Medium** · Linked List manipulation — two interleaved chains split by index parity

## Goal
Group all nodes at odd positions (1st, 3rd, ...) followed by all nodes at even positions, keeping the relative order in both groups.
The twist: the split is by position, not value, so the two chains can be peeled off each other without dummies.

## Contract
`odd_even_list(head: Optional[ListNode]) -> Optional[ListNode]`

- Positions are 1-indexed; rewire nodes in O(1) extra space.
- Lists use the wire format `[1, 2, 3]` for `1 -> 2 -> 3`; `[]` is `None`.

## Edge cases
- Empty list, one node, or two nodes: unchanged.
- Odd and even lengths.

## Examples
`head = [1, 2, 3, 4, 5]` → `[1, 3, 5, 2, 4]`.

`head = [2, 1, 3, 5, 6, 4, 7]` → `[2, 3, 6, 7, 1, 5, 4]`.

## Constraints
- `0 <= length <= 5000`
- `-10^6 <= node.val <= 10^6`

## Target complexity
Time O(n), space O(1).
