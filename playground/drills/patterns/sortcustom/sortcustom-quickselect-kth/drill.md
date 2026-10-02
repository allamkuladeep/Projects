# Kth largest element by randomized quickselect
**Medium** · Sorting & custom comparators — partition, then keep only the side with the target index
## Goal
Return the `k`-th largest value in `nums` (counting duplicates). Practise quickselect with a random
pivot and 3-way partition, which needs expected linear time and no full sort.
## Contract
`kth_largest(nums: List[int], k: int, rng: random.Random) -> int`
- `rng` is a seeded `random.Random` for pivot choice. The answer does not depend on the pivots.
- Do not call `sorted()`, `list.sort()` or `heapq`.
## Edge cases
- One element with `k = 1`.
- Many duplicates, including all values equal.
- `k = 1` (maximum) and `k = n` (minimum).
## Examples
`nums = [3, 2, 1, 5, 6, 4], k = 2` → `5`.
`nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4` → `4` (sorted descending: `6, 5, 5, 4, ...`).
## Constraints
- `1 <= k <= len(nums) <= 5000`
- `-10^9 <= nums[i] <= 10^9`
## Target complexity
Time O(n) expected, space O(n).
