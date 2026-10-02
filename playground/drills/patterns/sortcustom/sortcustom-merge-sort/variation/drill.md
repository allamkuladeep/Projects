# Count inversions with merge sort
**Hard** · Sorting & custom comparators — count cross pairs during the merge
## Goal
Return the number of pairs `i < j` with `nums[i] > nums[j]`.
The twist: piggy-back on merge sort. When the merge takes from the right half, every value still
waiting in the left half forms an inversion with it.
## Contract
`count_inversions(nums: List[int]) -> int`
- Equal values are not inversions.
## Edge cases
- Empty or sorted input returns `0`.
- Reverse-sorted distinct input returns `n * (n - 1) // 2`.
## Examples
`nums = [2, 4, 1, 3, 5]` → `3` (`(2,1), (4,1), (4,3)`).
`nums = [5, 4, 3, 2, 1]` → `10`.
## Constraints
- `0 <= len(nums) <= 1500`
- `-10^9 <= nums[i] <= 10^9`
## Target complexity
Time O(n log n), space O(n).
