# Find a peak element

**Medium** · Classic Binary Search on index — binary search on the slope direction

## Goal
A peak is an element strictly greater than its neighbours. Treat `nums[-1]` and `nums[n]` as minus infinity. Return the index of any peak.
Practise binary search without a sorted array: the comparison `nums[mid]` vs `nums[mid + 1]` tells you which side is guaranteed to contain a peak.

## Contract
`find_peak(nums: List[int]) -> int`

- `nums[i] != nums[i + 1]` for every valid `i`.
- Any peak index is accepted (the checker verifies the peak property).

## Edge cases
- A single element is a peak (index `0`).
- Strictly increasing: the last index is the only peak.
- Strictly decreasing: index `0` is the only peak.
- Several peaks: any of them is fine.

## Examples
`nums = [1, 2, 3, 1]` → `2`.

`nums = [1, 2, 1, 3, 5, 6, 4]` → `1` or `5` (both are peaks).

## Constraints
- `1 <= len(nums) <= 10000`
- `-10^9 <= nums[i] <= 10^9`, adjacent values differ

## Target complexity
Time O(log n), space O(1).
