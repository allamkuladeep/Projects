# Partition a list around x (stable)

**Medium** · Linked List manipulation — two dummy-headed chains, then concatenate

## Goal
Rearrange the list so all nodes with value `< x` come before nodes with value `>= x`, keeping the original relative order inside each part.
Practise building output chains with dummy heads and tails, which removes every "first node" special case.

## Contract
`partition(head: Optional[ListNode], x: int) -> Optional[ListNode]`

- Rewire the existing nodes; the order within each part is preserved.
- Lists use the wire format `[1, 2, 3]` for `1 -> 2 -> 3`; `[]` is `None`.

## Edge cases
- Empty list returns `[]`.
- Every value `< x`, or every value `>= x`: unchanged.
- Values equal to `x` go to the second part.

## Examples
`head = [1, 4, 3, 2, 5, 2], x = 3` → `[1, 2, 2, 4, 3, 5]`.

`head = [2, 1], x = 2` → `[1, 2]`.

## Constraints
- `0 <= length <= 5000`
- `-100 <= node.val, x <= 100`

## Target complexity
Time O(n), space O(1).
