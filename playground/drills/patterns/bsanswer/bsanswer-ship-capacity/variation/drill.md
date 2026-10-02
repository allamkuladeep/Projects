# Maximise the minimum distance between balls

**Medium** · Binary Search on Answer space — binary search the largest feasible gap

## Goal
Place `m` balls into baskets at the given positions so that the minimum distance between any two balls is as large as possible. Return that distance.
The twist: this is "maximise the minimum", so the search keeps the largest feasible value and needs the upper middle.

## Contract
`max_min_distance(position: List[int], m: int) -> int`

- Positions are distinct but not sorted.
- `2 <= m <= len(position)`.

## Edge cases
- `m == 2`: the answer is `max - min`.
- `m == len(position)`: the answer is the smallest adjacent gap after sorting.
- Unsorted input.

## Examples
`position = [1, 2, 3, 4, 7], m = 3` → `3`: balls at `1, 4, 7`.

`position = [5, 4, 3, 2, 1, 1000000000], m = 2` → `999999999`.

## Constraints
- `2 <= len(position) <= 5000`, distinct
- `1 <= position[i] <= 10^9`
- `2 <= m <= len(position)`

## Target complexity
Time O(n log n + n log R) where R is the position range, space O(n).
