# Longest consecutive run

**Medium** · Hash Map / Set lookup — set membership, start only at run heads

## Goal
Return the length of the longest run of consecutive integers (`x, x+1, ..., x+k`) whose values all appear in `nums`, in any order.
Practise the "start only at a run head" set trick that turns an O(n log n) sort into O(n).

## Contract
`longest_consecutive(nums: List[int]) -> int`
- Duplicates count once.

## Edge cases
- Empty list returns `0`.
- A single value returns `1`.
- Duplicates (`[1, 1, 2]` → `2`) and negative values.

## Examples
`nums = [100, 4, 200, 1, 3, 2]` → `4` (the run `1, 2, 3, 4`).
`nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]` → `9`.

## Constraints
- `0 <= len(nums) <= 20000`
- `|nums[i]| <= 2 * len(nums) + 5`

## Target complexity
Time O(n), space O(n).
