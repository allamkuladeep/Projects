# Cycle start node

**Medium** · Fixture group B — Floyd's tortoise and hare

## Goal
Return the node where the cycle begins, or `None` when the list has no cycle.

## Contract
`cycle_start(head: Optional[ListNode]) -> Optional[ListNode]`. Input wire format: `{"values": [...], "pos": p}`; the tail links to node `p`, and `p = -1` means no cycle. The returned node is reported by its index (`None` is `-1`).

## Edge cases
- Empty list or `pos = -1` returns `None`.
- A single node pointing to itself returns that node.

## Examples
`values = [3, 2, 0, -4], pos = 1` → node at index `1`.

## Constraints
`0 <= len(values) <= 20000`.

## Target complexity
Time O(n), space O(1).
