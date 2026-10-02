# Count distinct values

**Easy** · Fixture group A — hash set membership

## Goal
Return how many different values appear in `nums`.

## Contract
`count_distinct(nums: List[int]) -> int`

## Edge cases
- Empty list returns `0`.
- Duplicates count once.

## Examples
`nums = [1, 2, 2, 3]` → `3` (the values 1, 2 and 3).

## Constraints
`0 <= len(nums) <= 2000`, `0 <= nums[i] <= 1000`.

## Target complexity
Time O(n), space O(n).
