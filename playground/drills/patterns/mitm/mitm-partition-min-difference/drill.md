# Split 2n numbers into equal halves with minimum difference

**Hard** · Meet in the middle — half-sums grouped by subset size, combined with binary search

## Goal
`nums` has `2n` integers. Split them into two groups of exactly `n` each and return the minimum possible `abs(sum1 - sum2)`.
Practise meet in the middle with a size constraint: index the half-sums by how many elements they use.

## Contract
`minimum_difference(nums: List[int]) -> int`

- `len(nums)` is even; both groups must have `len(nums) // 2` elements.

## Edge cases
- `n == 1`: the answer is `abs(nums[0] - nums[1])`.
- Negative numbers.
- A perfect split (answer `0`).

## Examples
`nums = [3, 9, 7, 3]` → `2` (`[3, 9]` and `[7, 3]`: `12 - 10`).

`nums = [-36, 36]` → `72`.

## Constraints
- `1 <= n <= 13`, `len(nums) == 2 * n` (C(26, 13) splits is too many to try)
- `-10^7 <= nums[i] <= 10^7`

## Target complexity
Time O(2^n * n), space O(2^n).
