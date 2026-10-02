# Count subsets with an exact sum (meet in the middle)

**Hard** · Meet in the middle — combine the halves with a hash map instead of a binary search

## Goal
Count the subsets of `nums` (by index, including the empty subset) whose sum is exactly `target`.
The twist: exact matches only, so a counter of the right half's sums replaces the sorted list.

## Contract
`count_subsets_with_sum(nums: List[int], target: int) -> int`

- Subsets are counted by index set; equal values at different indices give different subsets.

## Edge cases
- Empty `nums`: `1` if `target == 0`, else `0`.
- Zeros double the count (`[0, 0]` with target `0` has 4 subsets).
- Negative numbers.

## Examples
`nums = [1, 2, 3, 4], target = 5` → `2` (`{1, 4}` and `{2, 3}`).

`nums = [0, 0], target = 0` → `4`.

## Constraints
- `0 <= len(nums) <= 30`
- `-10^6 <= nums[i] <= 10^6`, `-3 * 10^7 <= target <= 3 * 10^7`

## Target complexity
Time O(2^(n/2)), space O(2^(n/2)).
