# Median of two sorted arrays

**Hard** · Binary Search in 2D / partition — binary search the partition of the shorter array

## Goal
Return the median of the union of two sorted arrays without merging them.
Practise binary search on a partition: choose how many elements each array puts in the left half so every left value is `<=` every right value.

## Contract
`find_median(a: List[int], b: List[int]) -> float`

- Both lists are sorted ascending; at least one is non-empty.
- Even total length: the mean of the two middle values. The result is compared as a float (tolerance `1e-6`).

## Edge cases
- One array empty.
- All values of one array smaller than all of the other.
- Duplicates across both arrays.
- Very different lengths.

## Examples
`a = [1, 3], b = [2]` → `2.0`.

`a = [1, 2], b = [3, 4]` → `2.5`.

## Constraints
- `1 <= len(a) + len(b) <= 10000`
- `-10^6 <= a[i], b[i] <= 10^6`

## Target complexity
Time O(log min(m, n)), space O(1).
