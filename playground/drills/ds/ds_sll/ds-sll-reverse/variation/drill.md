# Reverse a singly linked list (recursive)

**Easy** · Singly linked list — recursive reversal: trust the call on the rest, then fix one link

## Goal
Reverse the list using recursion instead of a loop. The twist: you never track `prev`; the recursive call reverses `head.next ...` and you only reattach `head` behind it.

## Contract
`reverse_recursive(head: Optional[ListNode]) -> Optional[ListNode]`
- Same wire format as the main drill (`[1,2,3]` is `1 -> 2 -> 3`).
- Return the head of the reversed chain, reusing the nodes.

## Edge cases
- Empty list returns `[]`.
- A single node returns itself.

## Examples
`head = [1,2,3]` → `[3,2,1]`.
`head = [4]` → `[4]`.

## Constraints
- `0 <= number of nodes <= 5000` (recursion depth stays within the runner's limit)
- `-10^9 <= node.val <= 10^9`

## Target complexity
Time O(n), space O(n) for the recursion stack.
