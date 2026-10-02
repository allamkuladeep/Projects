# Middle node of a singly linked list

**Easy** · Singly linked list — fast/slow pointers

## Goal
Return the middle node of the list in one pass. Practise the fast/slow pointer template: `fast` moves two nodes for every one `slow` moves, so `slow` is halfway when `fast` reaches the end.

## Contract
`middle_node(head: Optional[ListNode]) -> Optional[ListNode]`
- Return the node itself (not its value). The checker reports it as its 0-based position in the input list; `None` is reported as `-1`.
- For an even number of nodes return the second of the two middle nodes.

## Edge cases
- Empty list returns `None` (reported as `-1`).
- One node returns that node (`0`).
- Two nodes return the second (`1`).

## Examples
`head = [1,2,3,4,5]` → `2` (the node with value 3).
`head = [1,2,3,4,5,6]` → `3` (the node with value 4, the second middle).

## Constraints
- `0 <= number of nodes <= 5000`
- `-10^9 <= node.val <= 10^9`

## Target complexity
Time O(n), space O(1).
