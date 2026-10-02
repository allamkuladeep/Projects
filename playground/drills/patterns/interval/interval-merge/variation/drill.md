# Insert an interval into a sorted disjoint list

**Medium** · Intervals / Sweep Line — three-phase linear scan, no sort

## Goal
`intervals` is sorted by start and pairwise non-overlapping. Insert `new_interval`, merging where needed, and return the new sorted, disjoint list.
The twist: the input is already sorted, so the whole job is one O(n) pass.

## Contract
`insert(intervals: List[List[int]], new_interval: List[int]) -> List[List[int]]`
- Closed intervals; touching intervals merge (as in the main drill).

## Edge cases
- Empty `intervals`: `[new_interval]`.
- `new_interval` before all, after all, or between two intervals without touching them.
- `new_interval` covering every interval.
- `new_interval` touching a neighbour at one endpoint.

## Examples
`intervals = [[1, 3], [6, 9]], new_interval = [2, 5]` → `[[1, 5], [6, 9]]`.
`intervals = [], new_interval = [5, 7]` → `[[5, 7]]`.

## Constraints
- `0 <= len(intervals) <= 5000`
- `0 <= start <= end <= 10^6`

## Target complexity
Time O(n), space O(n) for the output.
