# Sort a linked list (merge sort)

**Medium** · Merge / sort linked lists — split with slow/fast, sort halves, merge

## Goal
Sort a singly linked list in ascending order and return the new head.
Practise top-down merge sort on a list: splitting costs a slow/fast walk instead of index arithmetic, and merging needs no extra array.

## Contract
`sort_list(head: Optional[ListNode]) -> Optional[ListNode]`

- `merge_two(a, b)` is provided; use it.
- Rewire nodes; do not copy values into an array and sort it.
- Lists use the wire format `[1, 2, 3]` for `1 -> 2 -> 3`; `[]` is `None`.

## Edge cases
- Empty list and a single node.
- Already sorted and reverse sorted input.
- Many duplicates.

## Examples
`head = [4, 2, 1, 3]` → `[1, 2, 3, 4]`.

`head = [-1, 5, 3, 4, 0]` → `[-1, 0, 3, 4, 5]`.

## Constraints
- `0 <= length <= 3000`
- `-10^5 <= node.val <= 10^5`

## Target complexity
Time O(n log n), space O(log n) for the recursion.
