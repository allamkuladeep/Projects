# Detect a cycle in a singly linked list

**Easy** · Singly linked list — Floyd's tortoise and hare

## Goal
Return whether following `next` pointers from `head` ever revisits a node. Practise Floyd's fast/slow pointers, which need O(1) memory instead of a visited set.

## Contract
`has_cycle(head: Optional[ListNode]) -> bool`
- The input is `{"values": [...], "pos": p}`: a chain of `values` whose tail links back to the node at index `p`. `p == -1` means no cycle (LeetCode convention). `pos` is not passed to your function.
- Return `True` or `False`. Do not modify the list.

## Edge cases
- Empty list (`values == []`) has no cycle.
- One node linking to itself (`pos == 0`) is a cycle.
- The tail may link to any node, including the head.

## Examples
`head = {"values": [3,2,0,-4], "pos": 1}` → `true` (the tail `-4` links back to `2`).
`head = {"values": [1,2], "pos": -1}` → `false`.

## Constraints
- `0 <= len(values) <= 5000`
- `-10^5 <= values[i] <= 10^5`, `pos == -1` or `0 <= pos < len(values)`

## Target complexity
Time O(n), space O(1).
