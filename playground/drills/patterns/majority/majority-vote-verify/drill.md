# Majority element or -1 (vote + verify)

**Easy** · Boyer-Moore majority vote — the second pass that confirms the candidate

## Goal
Return the value that appears more than `len(nums) // 2` times, or `-1` if there is none.
Practise the full Boyer-Moore pattern: the vote finds the only possible candidate, a second pass verifies it.

## Contract
`majority_or_minus_one(nums: List[int]) -> int`
- Values are non-negative, so `-1` is never a real answer.

## Edge cases
- Empty list returns `-1`.
- Exactly half is not a majority (`[2, 2, 1, 1]` → `-1`).
- A single value returns it.

## Examples
`nums = [1, 2, 1]` → `1`.
`nums = [1, 2, 3]` → `-1` (the vote ends on candidate 3, which the check rejects).

## Constraints
- `0 <= len(nums) <= 15000`
- `0 <= nums[i] <= 10^9`

## Target complexity
Time O(n), space O(1).
