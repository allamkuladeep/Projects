# Count inversions with merge sort

**Hard** · Divide & Conquer / Recursion — count cross-half pairs during the merge

## Goal
Count the pairs `i < j` with `nums[i] > nums[j]`.
Practise divide and conquer: the answer is (left inversions) + (right inversions) + (crossing inversions), and the merge step counts the crossing ones in linear time.

## Contract
`count_inversions(nums: List[int]) -> int`
- You may reorder `nums` or work on copies.

## Edge cases
- Empty or single-value list: `0`.
- Sorted ascending: `0`; sorted descending: `n * (n - 1) / 2`.
- Equal values are not inversions.

## Examples
`nums = [2, 4, 1, 3, 5]` → `3` (pairs `(2, 1)`, `(4, 1)`, `(4, 3)`).
`nums = [5, 4, 3, 2, 1]` → `10`.

## Constraints
- `0 <= len(nums) <= 2500`
- `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n log n), space O(n).
