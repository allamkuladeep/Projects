# Two single numbers (XOR + lowest set bit)
**Medium** · Bit Manipulation — split by the lowest bit where the two singles differ
## Goal
Exactly two values in `nums` appear once; every other value appears exactly twice. Return the two
singles in ascending order using O(1) extra space.
The twist: XOR of all values gives `a ^ b`; its lowest set bit separates `a` from `b`.
## Contract
`two_singles(nums: List[int]) -> List[int]`
- Return `[a, b]` with `a < b`.
## Edge cases
- `nums` holds only the two singles.
- Negative values and `0` can be singles.
## Examples
`nums = [1, 2, 1, 3, 2, 5]` → `[3, 5]`. `3 ^ 5 = 6 = 0b110`, lowest set bit `2`: `{2, 3, 2}` vs `{1, 1, 5}`.
`nums = [0, -1]` → `[-1, 0]`.
## Constraints
- `2 <= len(nums) <= 4002`
- `-10^9 <= nums[i] <= 10^9`
## Target complexity
Time O(n), space O(1).
