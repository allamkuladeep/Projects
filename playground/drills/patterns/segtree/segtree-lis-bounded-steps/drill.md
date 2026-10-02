# Longest increasing subsequence with step <= k

**Hard** · Segment Tree / Fenwick (BIT) — DP over values with segment-tree range max

## Goal
Return the length of the longest strictly increasing subsequence of `nums` in which every two neighbours differ by at most `k`.
Practise a segment tree as a DP accelerator: the transition is a max over a value window, so each element is one range query and one point update.

## Contract
`length_of_lis(nums: List[int], k: int) -> int`
- A subsequence keeps the original order; "strictly increasing" means each value is larger than the previous one.

## Edge cases
- One value: `1`.
- `k` too small for any step (every neighbour differs by more than `k`): `1`.
- Repeated values never extend each other.
- Strictly increasing input with small gaps: `len(nums)`.

## Examples
`nums = [4, 2, 1, 4, 3, 4, 5, 8, 15], k = 3` → `5` (`1, 3, 4, 5, 8`).
`nums = [1, 5], k = 1` → `1`.

## Constraints
- `1 <= len(nums) <= 2000`
- `1 <= nums[i] <= 10^4`, `1 <= k <= 10^4`

## Target complexity
Time O(n log M) with M the largest value, space O(M).
