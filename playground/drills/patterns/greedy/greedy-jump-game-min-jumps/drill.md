# Jump game: fewest jumps to the end

**Medium** · Greedy — grow the reachable window one jump at a time

## Goal
From index `i` you may jump forward by any distance from `1` to `nums[i]`. Starting at index `0`, return the fewest jumps needed to land on the last index, or `-1` if it cannot be reached.
Practise the greedy window: the furthest reach of the current window decides where the next window ends.

## Contract
`min_jumps(nums: List[int]) -> int`
- `nums[i] >= 0`; a `0` means you cannot move from that index.

## Edge cases
- One element: already at the end, `0` jumps.
- A zero that blocks every path: `-1`.
- `nums[0]` large enough to reach the end directly: `1`.

## Examples
`nums = [2, 3, 1, 1, 4]` → `2` (jump 0 → 1, then 1 → 4).
`nums = [3, 2, 1, 0, 4]` → `-1` (every path stops at index 3).
`nums = [0]` → `0`.

## Constraints
- `1 <= len(nums) <= 20000`
- `0 <= nums[i] <= len(nums)`

## Target complexity
Time O(n), space O(1).
