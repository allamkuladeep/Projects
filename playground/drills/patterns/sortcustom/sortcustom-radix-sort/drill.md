# LSD radix sort
**Medium** · Sorting & custom comparators — stable bucket passes from the least significant digit
## Goal
Return the non-negative integers in `nums` sorted ascending using least-significant-digit radix
sort in base 10. Practise stable digit passes.
## Contract
`radix_sort(nums: List[int]) -> List[int]`
- Do not call `sorted()` or `list.sort()`.
## Edge cases
- Empty list.
- Zeros only (no digit pass is needed).
- Values with different numbers of digits.
## Examples
`nums = [170, 45, 75, 90, 802, 24, 2, 66]` → `[2, 24, 45, 66, 75, 90, 170, 802]`.
After the ones pass: `[170, 90, 802, 2, 24, 45, 75, 66]`; after tens: `[802, 2, 24, 45, 66, 170, 75, 90]`; after hundreds: sorted.
`nums = [0, 0]` → `[0, 0]`.
## Constraints
- `0 <= len(nums) <= 3000`
- `0 <= nums[i] < 10^6`
## Target complexity
Time O(d (n + 10)) with `d <= 6` digits, space O(n).
