# Circular array loop

**Medium** · Floyd cycle / middle / intersection — fast/slow on index jumps with a direction filter

## Goal
In a circular array of non-zero integers, `nums[i]` says how far to jump from `i` (forward if positive, backward if negative, wrapping around). Return whether there is a cycle of length `> 1` whose jumps all go in the same direction.
Practise Floyd's algorithm on an implicit graph where some edges are forbidden (a sign change ends the walk), plus dead-marking to stay linear.

## Contract
`circular_array_loop(nums: List[int]) -> bool`

- Next index of `i` is `(i + nums[i]) % n` (Python's `%` already wraps negatives).
- A valid cycle repeats, has more than one element, and every element in it has the same sign.

## Edge cases
- A single element always jumps to itself: `False`.
- Self-loops (`nums[i] % n == 0`) do not count.
- A cycle that mixes directions does not count.
- Several small cycles: any valid one gives `True`.

## Examples
`nums = [2, -1, 1, 2, 2]` → `True`: `0 -> 2 -> 3 -> 0`, all forward.

`nums = [-1, -2, -3, -4, -5, 6]` → `False`: the only cycle is the self-loop at index 5.

## Constraints
- `1 <= len(nums) <= 8000`
- `-1000 <= nums[i] <= 1000`, `nums[i] != 0`

## Target complexity
Time O(n), space O(n) for the working copy.
