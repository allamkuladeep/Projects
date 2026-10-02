# Reverse a singly linked list (iterative)

**Easy** · Singly linked list — prev / cur / next pointer rewiring

## Goal
Reverse the list in place and return the new head. Practise the three-pointer loop that every linked-list rewiring problem builds on.

## Contract
`reverse_list(head: Optional[ListNode]) -> Optional[ListNode]`
- Input and output use the list wire format: `[1,2,3]` is `1 -> 2 -> 3`; `[]` is `None`.
- Reuse the existing nodes (O(1) extra space); return the head of the reversed chain.

## Edge cases
- Empty list returns `None` (`[]`).
- A single node is returned unchanged.
- Duplicate values are fine; order is by position.

## Examples
`head = [1,2,3,4,5]` → `[5,4,3,2,1]`.
`head = []` → `[]`.

## Constraints
- `0 <= number of nodes <= 5000`
- `-10^9 <= node.val <= 10^9`

## Target complexity
Time O(n), space O(1).
