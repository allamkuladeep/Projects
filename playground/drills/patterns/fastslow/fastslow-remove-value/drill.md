# Remove a value in place

**Easy** · Read/Write pointers (in-place) — a write index `w` trails the read index `r`

## Goal
Remove every occurrence of `val` from `nums` in place, keeping the order of the other values, then shrink the list to the kept prefix. The mutated list is what gets checked.
Practise the read/write pointer template: overwrite instead of deleting one element at a time (which would be O(n^2)).

## Contract
`remove_element(nums: List[int], val: int) -> None`
- Mutate `nums` in place and finish with `del nums[w:]` so its length is the number of kept values. Do not rebind `nums`.

## Edge cases
- Empty list stays empty.
- Every value equals `val`: the list becomes `[]`.
- `val` does not occur: the list is unchanged.

## Examples
`nums = [3, 2, 2, 3], val = 3` becomes `[2, 2]`.
`nums = [0, 1, 2, 2, 3, 0, 4, 2], val = 2` becomes `[0, 1, 3, 0, 4]`.

## Constraints
- `0 <= len(nums) <= 20000`
- `0 <= nums[i], val <= 5`

## Target complexity
Time O(n), space O(1).
