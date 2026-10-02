# Counting sort for a small value range
**Easy** · Sorting & custom comparators — histogram the values, then replay the histogram
## Goal
Return `nums` sorted ascending. Every value lies in `[-1000, 1000]`, so a counting array of
`K = 2001` slots sorts in linear time. Practise counting sort with an offset for negatives.
## Contract
`counting_sort(nums: List[int]) -> List[int]`
- Do not call `sorted()` or `list.sort()`.
## Edge cases
- Empty list.
- Negative values and the range ends `-1000` and `1000`.
- All values equal.
## Examples
`nums = [3, -1, 2, -1, 0]` → `[-1, -1, 0, 2, 3]`.
`nums = [1000, -1000]` → `[-1000, 1000]`.
## Constraints
- `0 <= len(nums) <= 5000`
- `-1000 <= nums[i] <= 1000`
## Target complexity
Time O(n + K), space O(K) with `K = 2001`.
