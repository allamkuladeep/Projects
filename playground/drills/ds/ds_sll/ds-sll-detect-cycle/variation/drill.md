# Find where the cycle starts

**Medium** · Singly linked list — Floyd phase 2: reset one pointer to head

## Goal
Return the first node of the cycle, or `None` when there is no cycle. The twist on cycle detection: after slow and fast meet, the distance from `head` to the cycle start equals the distance from the meeting point to the cycle start (mod the cycle length).

## Contract
`cycle_start(head: Optional[ListNode]) -> Optional[ListNode]`
- Input format as in the main drill: `{"values": [...], "pos": p}`, `p == -1` for no cycle.
- Return the node itself. The checker reports it as its 0-based index in `values`; `None` is `-1`.
- Do not modify the list.

## Edge cases
- No cycle (including an empty list) returns `None` (`-1`).
- A cycle through the head returns the head (`0`).
- A single node pointing to itself returns that node (`0`).

## Examples
`head = {"values": [3,2,0,-4], "pos": 1}` → `1`.
`head = {"values": [1,2], "pos": 0}` → `0`.

## Constraints
- `0 <= len(values) <= 5000`
- `-10^5 <= values[i] <= 10^5`

## Target complexity
Time O(n), space O(1).
