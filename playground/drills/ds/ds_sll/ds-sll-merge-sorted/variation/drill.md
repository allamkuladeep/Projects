# Remove duplicates from a sorted linked list

**Easy** · Singly linked list — one pointer, bypass equal neighbours

## Goal
Delete repeated values so that each value appears once, keeping the sorted order. The twist on the merge drill: one sorted list, and instead of choosing which node to attach you decide which node to skip.

## Contract
`remove_duplicates(head: Optional[ListNode]) -> Optional[ListNode]`
- The input is sorted ascending. Return the head of the de-duplicated list (reuse the nodes).

## Edge cases
- Empty list returns `[]`.
- All values equal returns a single node.
- No duplicates returns the list unchanged.

## Examples
`head = [1,1,2,3,3]` → `[1,2,3]`.
`head = [5,5,5]` → `[5]`.

## Constraints
- `0 <= number of nodes <= 5000`
- `-10^9 <= node.val <= 10^9`, sorted ascending

## Target complexity
Time O(n), space O(1).
