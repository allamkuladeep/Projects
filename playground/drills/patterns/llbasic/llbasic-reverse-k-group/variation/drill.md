# Reverse a sub-list between two positions

**Medium** · Linked List manipulation — head-insertion inside a fixed window

## Goal
Reverse the nodes from position `left` to position `right` (1-indexed, inclusive) in one pass and return the head.
The twist: instead of reversing and reconnecting, repeatedly move the node after the window's original first node to the window's front.

## Contract
`reverse_between(head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]`

- `1 <= left <= right <= length`.
- Lists use the wire format `[1, 2, 3]` for `1 -> 2 -> 3`; `[]` is `None`.

## Edge cases
- `left == right` changes nothing.
- `left == 1` changes the head.
- `right == length` reverses through the tail.

## Examples
`head = [1, 2, 3, 4, 5], left = 2, right = 4` → `[1, 4, 3, 2, 5]`.

`head = [3, 5], left = 1, right = 2` → `[5, 3]`.

## Constraints
- `1 <= length <= 5000`
- `-100 <= node.val <= 100`

## Target complexity
Time O(n), space O(1).
