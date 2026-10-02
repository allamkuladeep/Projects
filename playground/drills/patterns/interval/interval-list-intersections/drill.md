# Intersections of two interval lists

**Medium** · Intervals / Sweep Line — two pointers over two sorted interval lists

## Goal
Each list is sorted and pairwise disjoint. Return the intersection of the two lists: every non-empty overlap of an interval from `first` with one from `second`, sorted.
Practise the merge-style sweep: compare the current pair, emit the overlap, drop whichever ends first.

## Contract
`interval_intersection(first: List[List[int]], second: List[List[int]]) -> List[List[int]]`
- Closed intervals `[start, end]`; a single shared point gives a point interval (`[5, 5]`).

## Edge cases
- Either list empty: `[]`.
- An interval of one list overlapping several of the other.
- Intervals that only touch at an endpoint.

## Examples
`first = [[0, 2], [5, 10], [13, 23], [24, 25]], second = [[1, 5], [8, 12], [15, 24], [25, 26]]` → `[[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]`.
`first = [[1, 3], [5, 9]], second = []` → `[]`.

## Constraints
- `0 <= len(first), len(second) <= 3000`
- `0 <= start < end <= 10^6`; within each list, `end_i < start_(i+1)`

## Target complexity
Time O(m + n), space O(1) besides the output.
