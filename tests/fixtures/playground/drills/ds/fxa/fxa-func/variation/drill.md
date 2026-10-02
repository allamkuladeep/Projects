# Count values that repeat

**Easy** · Fixture group A — frequency map

## Goal
Return how many different values appear at least twice in `nums`.

## Contract
`count_repeated(nums: List[int]) -> int`

## Edge cases
- Empty list or all-unique values return `0`.

## Examples
`nums = [1, 2, 2, 3, 3, 3]` → `2` (2 and 3 repeat).

## Constraints
`0 <= len(nums) <= 2000`, `0 <= nums[i] <= 1000`.

## Target complexity
Time O(n), space O(n).
