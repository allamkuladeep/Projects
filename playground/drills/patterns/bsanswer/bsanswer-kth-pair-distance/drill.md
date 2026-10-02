# K-th smallest pair distance

**Hard** · Binary Search on Answer space — binary search the distance, count pairs with two pointers

## Goal
The distance of a pair `(i, j)`, `i < j`, is `|nums[i] - nums[j]|`. Return the `k`-th smallest distance among all pairs.
Practise binary search on the answer when the count of "candidates <= x" is cheap even though listing them is not.

## Contract
`kth_smallest_distance(nums: List[int], k: int) -> int`

- `1 <= k <= n * (n - 1) / 2`.
- Duplicates are allowed; pairs are counted by index.

## Edge cases
- Two elements: the only distance.
- All values equal: every distance is `0`.
- `k` equal to the number of pairs returns `max - min`.

## Examples
`nums = [1, 3, 1], k = 1` → `0`: the distances are `2, 0, 2`.

`nums = [9, 4, 1, 7], k = 4` → `5`: sorted distances are `2, 3, 3, 5, 6, 8`.

## Constraints
- `2 <= len(nums) <= 3000`
- `0 <= nums[i] <= 10^6`

## Target complexity
Time O(n log n + n log W) where W = max - min, space O(n).
