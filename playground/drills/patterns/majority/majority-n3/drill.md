# All elements appearing more than n/3 times

**Medium** · Boyer-Moore majority vote — the n/3 variant with two candidates

## Goal
Return every value that appears more than `len(nums) // 3` times, using O(1) extra space.
Practise the extended vote: two candidates, and a third distinct value cancels one vote from each.

## Contract
`majority_elements(nums: List[int]) -> List[int]`
- At most two values qualify. The order of the result does not matter.

## Edge cases
- Empty list returns `[]`.
- One or two values: each appears more than `n // 3` times.
- No value qualifies returns `[]`.

## Examples
`nums = [3, 2, 3]` → `[3]`.
`nums = [1, 1, 1, 3, 3, 2, 2, 2]` → `[1, 2]` (n // 3 = 2; value 3 appears exactly twice).

## Constraints
- `0 <= len(nums) <= 15000`
- `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n), space O(1).
