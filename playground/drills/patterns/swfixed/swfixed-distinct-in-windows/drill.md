# Distinct count in every window

**Medium** · Sliding Window (fixed size) — frequency map with key removal

## Goal
For every window of `k` consecutive values, report how many distinct values it contains.
Practise maintaining a frequency map across slides, including deleting keys whose count reaches zero.

## Contract
`count_distinct_windows(nums: List[int], k: int) -> List[int]`
- `1 <= k <= len(nums)`. The result has `len(nums) - k + 1` entries, window by window from the left.

## Edge cases
- `k == 1`: every entry is `1`.
- `k == len(nums)`: a single entry.
- All values equal.

## Examples
`nums = [1, 2, 1, 3, 4, 2, 3], k = 4` → `[3, 4, 4, 3]`.
`nums = [1, 1, 1], k = 2` → `[1, 1]`.

## Constraints
- `1 <= len(nums) <= 10000`
- `1 <= k <= len(nums)`
- `0 <= nums[i] <= 10^6`

## Target complexity
Time O(n), space O(k).
