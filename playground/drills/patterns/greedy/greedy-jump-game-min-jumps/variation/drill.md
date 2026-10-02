# Jump game: can you reach the end?

**Medium** · Greedy — track only the furthest reachable index

## Goal
Same jumping rules: from index `i` you may jump forward `1..nums[i]` steps. Return whether the last index is reachable from index `0`.
The twist: you no longer count jumps, so a single running maximum is enough.

## Contract
`can_jump(nums: List[int]) -> bool`

## Edge cases
- One element: `true`.
- A zero you cannot jump over: `false`.
- A zero you can jump over: `true`.

## Examples
`nums = [2, 3, 1, 1, 4]` → `true`.
`nums = [3, 2, 1, 0, 4]` → `false`.

## Constraints
- `1 <= len(nums) <= 20000`
- `0 <= nums[i] <= len(nums)`

## Target complexity
Time O(n), space O(1).
