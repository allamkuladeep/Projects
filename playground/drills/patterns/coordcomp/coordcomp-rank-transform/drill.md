# Rank transform (coordinate compression)

**Easy** · Coordinate compression — sorted unique values mapped to ranks

## Goal
Replace every element by its rank: the smallest distinct value gets rank `1`, the next `2`, and equal values share a rank.
Practise the compression step itself, which shrinks sparse coordinates to `1..m` before a BIT, grid or difference array.

## Contract
`array_rank_transform(arr: List[int]) -> List[int]`
- Return a new list of the same length; ranks are consecutive with no gaps.

## Edge cases
- Empty list returns `[]`.
- All values equal: every rank is `1`.
- Negative values and values up to `10^9`.

## Examples
`arr = [40, 10, 20, 30]` → `[4, 1, 2, 3]`.
`arr = [37, 12, 28, 9, 100, 56, 80, 5, 12]` → `[5, 3, 4, 2, 8, 6, 7, 1, 3]` (both 12s get rank 3).

## Constraints
- `0 <= len(arr) <= 10000`
- `-10^9 <= arr[i] <= 10^9`

## Target complexity
Time O(n log n), space O(n).
