# Maximum alternating subsequence sum

**Medium** · State-machine DP — add / subtract states switch with each pick

## Goal
The alternating sum of a sequence `a` is `a[0] - a[1] + a[2] - a[3] + ...`. Choose a non-empty subsequence of `nums` (keeping order) with the largest alternating sum and return that sum.
Practise a two-state machine where each element either is skipped or flips the sign state.

## Contract
`max_alternating_sum(nums: List[int]) -> int`

- Index parity is taken inside the chosen subsequence, not in `nums`.

## Edge cases
- A single element returns that element.
- An increasing list returns its last (largest) element.
- Equal values.

## Examples
`nums = [4, 2, 5, 3]` → `7` (choose `4, 2, 5`: `4 - 2 + 5`).

`nums = [5, 6, 7, 8]` → `8`.

## Constraints
- `1 <= len(nums) <= 20000`
- `1 <= nums[i] <= 10^5`

## Target complexity
Time O(n), space O(1).
