# Merge two sorted linked lists

**Easy** · Singly linked list — dummy head + tail pointer splice

## Goal
Merge two lists that are each sorted ascending into one sorted list, reusing the nodes. Practise the dummy-head + tail pattern used by every list-merge (merge sort on lists, k-way merge).

## Contract
`merge_two(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]`
- Both inputs are sorted ascending (duplicates allowed) in the list wire format.
- Return the head of the merged sorted list. On equal values either node may go first (the values are what is checked).

## Edge cases
- Both empty returns `[]`.
- One empty returns the other list.
- All of one list smaller than the other (no interleaving).

## Examples
`l1 = [1,2,4], l2 = [1,3,4]` → `[1,1,2,3,4,4]`.
`l1 = [], l2 = []` → `[]`.

## Constraints
- `0 <= total nodes <= 5000`
- `-10^9 <= node.val <= 10^9`, each list sorted ascending

## Target complexity
Time O(n + m), space O(1).
