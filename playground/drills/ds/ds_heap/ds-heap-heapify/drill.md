# Bottom-up heapify in O(n)

**Medium** · Binary heap — sift down every internal node, last to first

## Goal
Rearrange `nums` in place so it satisfies the min-heap property: `nums[(i - 1) // 2] <= nums[i]` for every `i >= 1`.
Practise Floyd's bottom-up heapify: run sift down from index `n // 2 - 1` down to `0`. Don't push values one by one, and don't use `heapq`.

## Contract
`heapify(nums: List[int]) -> None`

- Mutate `nums` in place; the mutated list is checked and the return value is ignored.
- Any arrangement that is a valid min-heap and a permutation of the input is accepted (more than one valid heap exists).

## Edge cases
- Empty list and single element: nothing to do.
- Input already a heap (for example sorted ascending).
- Input sorted descending (every internal node has to move).
- Many duplicates.

## Examples
`nums = [5, 3, 8, 1, 2]` → for example `[1, 2, 8, 3, 5]`.
Index 1 (value 3) sifts down past 1; then the root 5 sifts down past 1 and then past 2.

`nums = []` → `[]`.

## Constraints
- `0 <= len(nums) <= 5000`
- `-10^6 <= nums[i] <= 10^6`

## Target complexity
Time O(n), space O(1).
