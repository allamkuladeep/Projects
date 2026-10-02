# Single number (XOR cancels pairs)
**Easy** · Bit Manipulation — fold everything with XOR so pairs cancel
## Goal
Every value in `nums` appears exactly twice except one value that appears once. Return that value
using O(1) extra space. Practise the XOR cancellation trick.
## Contract
`single_number(nums: List[int]) -> int`
- `len(nums)` is odd; exactly one value occurs once, every other value occurs exactly twice.
- The pairs can be anywhere in the list (not adjacent).
## Edge cases
- A single-element list returns that element.
- Negative values and `0` can appear (as the single value or in pairs).
## Examples
`nums = [4, 1, 2, 1, 2]` → `4`. `4 ^ 1 ^ 2 ^ 1 ^ 2 = 4 ^ (1 ^ 1) ^ (2 ^ 2) = 4`.
`nums = [7]` → `7`.
## Constraints
- `1 <= len(nums) <= 4001`
- `-10^9 <= nums[i] <= 10^9`
## Target complexity
Time O(n), space O(1).
