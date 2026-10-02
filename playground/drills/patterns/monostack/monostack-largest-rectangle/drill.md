# Largest rectangle in a histogram

**Hard** · Monotonic Stack — increasing stack; pop gives each bar its widest span

## Goal
Bars of width 1 have the given heights. Return the area of the largest axis-aligned rectangle that fits inside the histogram.
Practise the increasing monotonic stack: when a bar is popped, you know both the first lower bar to its right and to its left.

## Contract
`largest_rectangle(heights: List[int]) -> int`

- Heights are non-negative integers.

## Edge cases
- Empty input returns `0`.
- All zeros return `0`.
- Equal heights spanning the whole array: `n * h`.
- A single tall bar can beat a wide low rectangle, and vice versa.

## Examples
`heights = [2, 1, 5, 6, 2, 3]` → `10`: the bars `5, 6` give a 2-wide rectangle of height 5.

`heights = [2, 4]` → `4`.

## Constraints
- `0 <= len(heights) <= 10000`
- `0 <= heights[i] <= 10^4`

## Target complexity
Time O(n), space O(n).
