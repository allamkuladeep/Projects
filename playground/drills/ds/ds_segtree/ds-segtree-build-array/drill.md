# Build the segment tree array

**Easy** · Segment tree — heap-style array layout: node `k` has children `2k` and `2k+1`

## Goal
Build a sum segment tree and return its raw array, so the layout itself is checked: which node covers which range, and where the leaves land.

## Contract
`build_segment_tree(nums: List[int]) -> List[int]`

- Return `tree`, a list of length `4 * n` (`n = len(nums)`), initialised to `0`.
- Node `1` covers `[0, n-1]`. A node covering `[lo, hi]` with `lo < hi` splits at `mid = (lo + hi) // 2`: child `2k` covers `[lo, mid]`, child `2k+1` covers `[mid+1, hi]`.
- A leaf (`lo == hi`) stores `nums[lo]`; an internal node stores the sum of its children.
- Slots that no node uses (including index `0`) stay `0`.

## Edge cases
- `nums == []` returns `[]`.
- A single element: `[0, nums[0], 0, 0]`.
- Odd lengths leave gaps in the array.
- Negative values.

## Examples
`nums = [2, 4, 5, 7]` → `[0, 18, 6, 12, 2, 4, 5, 7, 0, 0, 0, 0, 0, 0, 0, 0]`.
The root (index 1) holds 18; index 2 covers `[0, 1]` = 6, index 3 covers `[2, 3]` = 12, and the four leaves sit at 4..7.

`nums = [1, 2, 3]` → `[0, 6, 3, 3, 1, 2, 0, 0, 0, 0, 0, 0]`: index 3 is already the leaf for `nums[2]`.

## Constraints
- `0 <= n <= 3000`, `-10^4 <= nums[i] <= 10^4`

## Target complexity
Time O(n), space O(n).
