# Two sum: first pair by index

**Easy** · Hash Map / Set lookup — complement lookup in a value -> index map

## Goal
Find indices `i < j` with `nums[i] + nums[j] == target` in one pass.
Practise the complement-lookup template: for every `nums[j]`, look up `target - nums[j]` among the values already seen.

## Contract
`two_sum(nums: List[int], target: int) -> List[int]`
- Return `[i, j]` with `i < j` and `nums[i] + nums[j] == target`.
- If several pairs exist, return the one with the smallest `j`; among those, the smallest `i`.
- Return `[]` when no pair exists.

## Edge cases
- Empty list or a single element returns `[]`.
- Equal values at different indices form a valid pair (`[3, 3]` with target 6).
- No pair sums to `target` returns `[]`.

## Examples
`nums = [2, 7, 11, 15], target = 9` → `[0, 1]` (2 + 7).
`nums = [3, 3, 4, 3], target = 6` → `[0, 1]`: index 1 is the first `j` that completes a pair, and its partner is index 0.
`nums = [1, 2, 3], target = 10` → `[]`.

## Constraints
- `0 <= len(nums) <= 20000`
- `|nums[i]| <= max(5, len(nums))`
- `|target| <= 2 * max(5, len(nums)) + 1`

## Target complexity
Time O(n), space O(n).
