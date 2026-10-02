# Move zeros to the end in place

**Easy** · Two Pointers (opposite ends) — a same-direction write pointer `w` chasing a read pointer `r`

## Goal
Move every `0` in `nums` to the end while keeping the relative order of the non-zero values. Modify the list in place; the mutated list is what gets checked (the return value is ignored).
Practise the two-pointer partition: `w` marks the end of the finished prefix, `r` scans ahead.

## Contract
`move_zeros(nums: List[int]) -> None`

- Mutate `nums` in place. Do not rebind it to a new list (`nums = ...` inside the function changes nothing for the caller); use slice assignment or swaps.

## Edge cases
- Empty list stays empty.
- No zeros: the list is unchanged.
- All zeros: the list is unchanged.
- Zeros already at the end: the list is unchanged.

## Examples
`nums = [0, 1, 0, 3, 12]` becomes `[1, 3, 12, 0, 0]`.

`nums = [1, 2, 0]` stays `[1, 2, 0]`.

## Constraints
- `0 <= len(nums) <= 10000`
- `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n), space O(1).
