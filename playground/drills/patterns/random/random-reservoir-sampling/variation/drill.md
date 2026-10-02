# Random index of a target value (reservoir of size 1)
**Medium** · Randomized / sampling — reservoir sampling over the matching positions
## Goal
Return a uniformly random index `i` with `nums[i] == target`, scanning once with O(1) memory.
The twist: this is reservoir sampling with `k = 1` over only the positions that match.
## Contract
`pick_index(nums: List[int], target: int, rng: random.Random) -> int`
- `target` occurs in `nums` at least once. Use `rng` for every random choice.
- Any index holding `target` is accepted; uniformity is not machine-checked.
## Edge cases
- `target` occurs once: that index is the only answer.
- Every value equals `target`.
## Examples
`nums = [1, 2, 3, 3, 3], target = 3` → `2`, `3` or `4`.
`nums = [5], target = 5` → `0`.
## Constraints
- `1 <= len(nums) <= 2000`, `-1000 <= nums[i] <= 1000`
## Target complexity
Time O(n), space O(1).
