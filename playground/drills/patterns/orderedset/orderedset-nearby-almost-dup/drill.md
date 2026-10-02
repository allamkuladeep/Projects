# Nearby almost-duplicate in a window

**Hard** · Ordered set via bisect (sorted list) — sliding window kept as a sorted list; one bisect per step

## Goal
Return whether there are indices `i != j` with `|i - j| <= index_diff` and `|nums[i] - nums[j]| <= value_diff`.
Practise a sorted sliding window: the window answers "is there a value in `[x - value_diff, x + value_diff]`?" with a single `bisect`.

## Contract
`contains_nearby_almost_duplicate(nums: List[int], index_diff: int, value_diff: int) -> bool`

- `index_diff >= 1`, `value_diff >= 0`.

## Edge cases
- Empty list or a single element returns `False`.
- `value_diff == 0` means an exact duplicate inside the window.
- A close value just outside the window does not count.
- Negative values.

## Examples
`nums = [1, 2, 3, 1], index_diff = 3, value_diff = 0` → `True` (indices 0 and 3).

`nums = [1, 5, 9, 1, 5, 9], index_diff = 2, value_diff = 3` → `False`.

## Constraints
- `0 <= len(nums) <= 5000`
- `-10^9 <= nums[i] <= 10^9`
- `1 <= index_diff <= 10000`, `0 <= value_diff <= 10^9`

## Target complexity
Time O(n log k) searches plus O(k) list shifts, space O(k).
