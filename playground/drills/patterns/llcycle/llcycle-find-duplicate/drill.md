# Find the duplicate number (Floyd on an array)

**Medium** · Floyd cycle / middle / intersection — treat i -> nums[i] as a linked list and find the cycle entry

## Goal
`nums` has `n + 1` integers, each in `[1, n]`. Exactly one value appears more than once (it may appear many times). Return it without modifying `nums` and with O(1) extra space.
Practise Floyd's tortoise and hare on an implicit linked list: the duplicate value is the entry point of the cycle reachable from index 0.

## Contract
`find_duplicate(nums: List[int]) -> int`

- Do not modify `nums`; do not use a set or a counting array (that is the exercise, the tests check only the answer).

## Edge cases
- The smallest case `[1, 1]`.
- The duplicate appears many times (`[2, 2, 2, 2, 2]`), so some values in `[1, n]` are missing.
- The duplicate is `n` or `1`.

## Examples
`nums = [1, 3, 4, 2, 2]` → `2`.
Walk: `0 -> 1 -> 3 -> 2 -> 4 -> 2 -> ...`; the cycle `2 -> 4 -> 2` is entered at index 2.

`nums = [3, 1, 3, 4, 2]` → `3`.

## Constraints
- `2 <= len(nums) <= 8000`
- `1 <= nums[i] <= len(nums) - 1`; exactly one value repeats

## Target complexity
Time O(n), space O(1).
