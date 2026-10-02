# Merge k sorted lists (divide and conquer)

**Hard** · Merge / sort linked lists — pairwise merging in log k rounds

## Goal
Merge `k` sorted linked lists into one sorted list and return its head.
Practise divide and conquer on lists: merge neighbours in rounds (1+2, 3+4, ...) so every node is touched only `log k` times. The two-list merge is given.

## Contract
Implement `merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]`.

- The entry point `merge_k(lists)` is test glue already in the file: it turns each inner list into a `ListNode` chain and calls your function. The returned chain is the checked output.
- `merge_two(a, b)` is provided; use it.
- Rewire nodes; do not collect values and rebuild.
- Lists use the wire format `[1, 2, 3]` for `1 -> 2 -> 3`; `[]` is `None`.

## Edge cases
- No lists at all (`[]`) returns `[]`.
- Some or all lists are empty.
- A single list is returned as is.
- Duplicates across lists.

## Examples
`lists = [[1, 4, 5], [1, 3, 4], [2, 6]]` → `[1, 1, 2, 3, 4, 4, 5, 6]`.

`lists = [[], [-1, 7], []]` → `[-1, 7]`.

## Constraints
- `0 <= k <= 300`
- total nodes `N <= 5000`
- `-10^4 <= node.val <= 10^4`, each list sorted ascending

## Target complexity
Time O(N log k), space O(1) besides the input list.
