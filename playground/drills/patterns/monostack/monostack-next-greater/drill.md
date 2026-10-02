# Next greater element to the right

**Medium** · Monotonic Stack — decreasing stack of unresolved indices

## Goal
For every index `i`, return the first value to the right of `i` that is strictly greater than `nums[i]`, or `-1` if there is none.
Practise the monotonic-stack template: each element is pushed once and popped once, at the moment its answer arrives.

## Contract
`next_greater(nums: List[int]) -> List[int]`

- Returns a list of the same length as `nums`.
- "Greater" is strict: an equal value does not count.

## Edge cases
- Empty input returns `[]`.
- The last element is always `-1`.
- Equal neighbours (`[5, 5]`) do not answer each other.
- A strictly decreasing array returns all `-1`.

## Examples
`nums = [2, 1, 2, 4, 3]` → `[4, 2, 4, -1, -1]`.
Index 0 (value 2) skips the 1 and the equal 2, and finds 4.

`nums = []` → `[]`.

## Constraints
- `0 <= len(nums) <= 10000`
- `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n), space O(n).
