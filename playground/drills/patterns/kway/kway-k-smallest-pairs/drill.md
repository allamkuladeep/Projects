# K pairs with the smallest sums

**Medium** · K-way merge / scheduling with heap — lazy frontier over an implicit sorted matrix

## Goal
Given two sorted lists, return the `k` index pairs `(i, j)` with the smallest `nums1[i] + nums2[j]`, as value pairs `[nums1[i], nums2[j]]`.
Practise k-way merge over rows you never build: row `i` is `nums1[i] + nums2[*]`, and the heap only ever holds one candidate per row.

## Contract
`k_smallest_pairs(nums1: List[int], nums2: List[int], k: int) -> List[List[int]]`
- Both lists are sorted ascending and non-empty; `1 <= k <= len(nums1) * len(nums2)`.
- Pairs are ordered by `(sum, i, j)` ascending, where `i`, `j` are indices. The same order decides ties at the k-th place, so the answer is unique.

## Edge cases
- Duplicate values give equal-looking pairs from different indices; each counts.
- `k` equal to all pairs.
- A list of length 1.
- Negative values.

## Examples
`nums1 = [1, 7, 11], nums2 = [2, 4, 6], k = 3` → `[[1, 2], [1, 4], [1, 6]]`.
`nums1 = [1, 1, 2], nums2 = [1, 2, 3], k = 2` → `[[1, 1], [1, 1]]` (indices (0, 0) then (1, 0), both with sum 2).

## Constraints
- `1 <= len(nums1), len(nums2) <= 10000`
- `-10^4 <= values <= 10^4`, both sorted ascending
- `1 <= k <= min(2000, len(nums1) * len(nums2))`

## Target complexity
Time O(k log k), space O(k).
