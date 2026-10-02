# Merge k sorted arrays with a heap of heads

**Medium** · K-way merge / scheduling with heap — a `heapq` frontier of one head per list

## Goal
Merge `k` individually sorted lists into one sorted list.
Practise the k-way merge: the heap holds the current head of each list, so the global minimum is always at the root.

## Contract
`merge_k_sorted(lists: List[List[int]]) -> List[int]`
- Every inner list is sorted ascending; some may be empty.
- Return a new list with every value from every list, sorted ascending.

## Edge cases
- No lists at all: `[]`.
- Some or all lists empty.
- A single list (the result equals it).
- Duplicates across lists.

## Examples
`lists = [[1, 4, 5], [1, 3, 4], [2, 6]]` → `[1, 1, 2, 3, 4, 4, 5, 6]`.
`lists = []` → `[]`.
`lists = [[], [0]]` → `[0]`.

## Constraints
- `0 <= k <= 50`; total number of values `N <= 10000`
- `-10^4 <= value <= 10^4`

## Target complexity
Time O(N log k), space O(k) besides the output.
