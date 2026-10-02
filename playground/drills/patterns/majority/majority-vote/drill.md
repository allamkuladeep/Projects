# Majority element (Boyer-Moore vote)

**Easy** · Boyer-Moore majority vote — candidate + count, cancel pairs of different values

## Goal
`nums` is guaranteed to contain a value that appears more than `len(nums) // 2` times. Return it using O(1) extra space.
Practise the Boyer-Moore voting template: every non-majority value can cancel at most one majority value.

## Contract
`majority_element(nums: List[int]) -> int`
- A majority value always exists, so no verification pass is needed here.

## Edge cases
- A single value returns it.
- The majority value is not the last value (`[4, 4, 1, 4, 2]` → `4`).
- All values equal.

## Examples
`nums = [3, 2, 3]` → `3`.
`nums = [2, 2, 1, 1, 1, 2, 2]` → `2`.

## Constraints
- `1 <= len(nums) <= 15000`
- `-10^9 <= nums[i] <= 10^9`; one value appears more than `len(nums) // 2` times

## Target complexity
Time O(n), space O(1).
