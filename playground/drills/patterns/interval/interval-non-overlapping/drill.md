# Fewest removals to make intervals disjoint

**Medium** · Intervals / Sweep Line — sort by end, keep greedily

## Goal
Return the fewest intervals to remove so the rest do not overlap.
Practise interval scheduling: sorting by end time and keeping every compatible interval maximises how many you keep.

## Contract
`erase_overlap_intervals(intervals: List[List[int]]) -> int`
- Intervals are half-open `[start, end)`: `[1, 2]` and `[2, 3]` do not overlap.
- `start < end` for every interval.

## Edge cases
- One interval: `0`.
- All identical: `n - 1`.
- Already disjoint: `0`.
- One long interval covering many short ones (remove the long one).

## Examples
`intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]` → `1` (remove `[1, 3]`).
`intervals = [[1, 2], [1, 2], [1, 2]]` → `2`.

## Constraints
- `1 <= len(intervals) <= 5000`
- `-5 * 10^4 <= start < end <= 5 * 10^4`

## Target complexity
Time O(n log n), space O(1) besides sorting.
