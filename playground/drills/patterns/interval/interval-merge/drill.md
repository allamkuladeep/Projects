# Merge overlapping intervals

**Medium** · Intervals / Sweep Line — sort by start, then extend or append

## Goal
Merge all overlapping intervals and return the result sorted by start.
Practise the core interval template: after sorting by start, only the last merged interval can overlap the next one.

## Contract
`merge(intervals: List[List[int]]) -> List[List[int]]`
- Each interval is `[start, end]` with `start <= end`, closed on both sides; the input is in any order.
- Intervals that touch (`[1, 4]` and `[4, 5]`) overlap and merge.

## Edge cases
- Empty input: `[]`.
- One interval.
- An interval nested inside another.
- Input not sorted by start.
- Point intervals (`start == end`).

## Examples
`intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]` → `[[1, 6], [8, 10], [15, 18]]`.
`intervals = [[1, 4], [4, 5]]` → `[[1, 5]]`.

## Constraints
- `0 <= len(intervals) <= 5000`
- `0 <= start <= end <= 10^6`

## Target complexity
Time O(n log n), space O(n) for the output.
