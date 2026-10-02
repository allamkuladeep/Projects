# Sum of subarray minimums

**Medium** · Monotonic Stack — contribution counting with previous/next smaller

## Goal
Return the sum of `min(sub)` over every contiguous non-empty subarray `sub` of `arr`, modulo `10^9 + 7`.
Practise contribution counting: one monotonic stack pass gives every element the span in which it is the minimum.

## Contract
`sum_subarray_mins(arr: List[int]) -> int`

- Return the sum modulo `1_000_000_007`.

## Edge cases
- Empty input returns `0`.
- Duplicates: each subarray is counted exactly once even when its minimum appears several times.
- A single element returns that element.

## Examples
`arr = [3, 1, 2, 4]` → `17`.
Subarray minimums: `3, 1, 2, 4, 1, 1, 2, 1, 1, 1` sum to 17.

`arr = [2, 2]` → `6` (`2 + 2 + 2`).

## Constraints
- `0 <= len(arr) <= 8000`
- `1 <= arr[i] <= 30000`

## Target complexity
Time O(n), space O(n).
