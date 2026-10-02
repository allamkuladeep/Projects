# All elements appearing more than n/k times

**Medium** · Boyer-Moore majority vote — Misra-Gries with k - 1 counters

## Goal
Return every value that appears more than `len(nums) // k` times.
The twist: generalise the two-candidate vote to `k - 1` candidates kept in a dict.

## Contract
`majority_k(nums: List[int], k: int) -> List[int]`
- `k >= 2`. At most `k - 1` values qualify. The order of the result does not matter.

## Edge cases
- Empty list returns `[]`.
- `k == 2` is the classic majority question (result has at most one value).
- No value qualifies returns `[]`.

## Examples
`nums = [3, 1, 2, 2, 1, 2, 3, 3], k = 4` → `[2, 3]` (n // k = 2; 2 and 3 appear 3 times, 1 appears twice).
`nums = [5, 5], k = 3` → `[5]`.

## Constraints
- `0 <= len(nums) <= 8000`
- `2 <= k <= 10`
- `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n * k), space O(k).
