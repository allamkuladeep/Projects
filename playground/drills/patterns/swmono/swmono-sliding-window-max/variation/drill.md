# Longest subarray with max - min <= limit
**Medium** · Monotonic Deque (window max/min) — two monotonic deques inside a variable window
## Goal
Return the length of the longest contiguous subarray whose maximum minus minimum is at most `limit`.
The twist: a variable-size window needs both its max and its min in O(1), so keep two deques.
## Contract
`longest_within_limit(nums: List[int], limit: int) -> int`
## Edge cases
- One element returns `1`.
- `limit = 0` asks for the longest run of equal values.
- A large `limit` returns `len(nums)`.
## Examples
`nums = [8, 2, 4, 7], limit = 4` → `2` (`[2, 4]` or `[4, 7]`).
`nums = [10, 1, 2, 4, 7, 2], limit = 5` → `4` (`[2, 4, 7, 2]`).
## Constraints
- `1 <= len(nums) <= 2500`
- `1 <= nums[i] <= 10^4`, `0 <= limit <= 10^4`
## Target complexity
Time O(n), space O(n).
