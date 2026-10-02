# Total Hamming distance over all pairs
**Medium** · Bit Manipulation — count set bits per position instead of per pair
## Goal
Return the sum of `popcount(nums[i] ^ nums[j])` over all pairs `i < j`.
The twist: comparing every pair is O(n^2); counting ones per bit position is O(30 n).
## Contract
`total_hamming(nums: List[int]) -> int`
## Edge cases
- Empty list or a single value returns `0`.
- Duplicate values contribute `0` with each other.
## Examples
`nums = [4, 14, 2]` → `6`. `4 = 0100, 14 = 1110, 2 = 0010`: distances `2 + 2 + 2`.
`nums = [1]` → `0`.
## Constraints
- `0 <= len(nums) <= 1000`
- `0 <= nums[i] < 2^30`
## Target complexity
Time O(30 n), space O(1).
