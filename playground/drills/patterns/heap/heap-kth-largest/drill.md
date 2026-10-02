# Kth largest element with a size-k min-heap

**Medium** · Top-K / Kth element — keep the k largest values in a `heapq` min-heap

## Goal
Return the `k`-th largest value of `nums` (counting duplicates, so it is the value at index `k - 1` after sorting in descending order).
Practise the top-k heap: a min-heap that never grows past `k` entries, whose root is the answer.

## Contract
`kth_largest(nums: List[int], k: int) -> int`
- `1 <= k <= len(nums)`.
- Use `heapq`; do not sort the whole list.

## Edge cases
- A single value with `k = 1` returns that value.
- `k = len(nums)` returns the minimum.
- Duplicates count separately: `[5, 5, 1]` with `k = 2` returns `5`.
- Negative values.

## Examples
`nums = [3, 2, 1, 5, 6, 4], k = 2` → `5` (descending order is 6, 5, 4, ...).
`nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4` → `4`.

## Constraints
- `1 <= len(nums) <= 20000`
- `-10^4 <= nums[i] <= 10^4`
- `1 <= k <= len(nums)`

## Target complexity
Time O(n log k), space O(k).
