# Maximum overlap of intervals with huge coordinates

**Medium** · Coordinate compression — compress endpoints, then a difference array over ranks

## Goal
Each interval `[l, r]` covers every integer point from `l` to `r` inclusive. Return the largest number of intervals covering one point.
Practise compression before a difference array: only the `<= 2n` endpoint values matter, not the `10^9` coordinate range.

## Contract
`max_overlap(intervals: List[List[int]]) -> int`
- Each interval is `[l, r]` with `l <= r`. Intervals that share only an endpoint overlap there.

## Edge cases
- No intervals returns `0`.
- Single-point intervals (`[5, 5]`).
- Intervals touching at an endpoint count as overlapping (`[1, 2]` and `[2, 3]`).

## Examples
`intervals = [[1, 3], [2, 5], [4, 6]]` → `2`.
`intervals = [[1, 2], [2, 3], [2, 2]]` → `3` (all three cover point 2).

## Constraints
- `0 <= len(intervals) <= 6000`
- `0 <= l <= r <= 10^9`

## Target complexity
Time O(n log n), space O(n).
