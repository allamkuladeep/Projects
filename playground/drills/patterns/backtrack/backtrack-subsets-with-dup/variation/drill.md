# All k-combinations of 1..n

**Medium** · Subsets / Permutations / Combinations — start-index backtracking with a size cut-off

## Goal
Return every combination of `k` distinct numbers chosen from `1..n`.
The twist on the subset template: only full-size paths are answers, and the loop can stop early when too few numbers remain.

## Contract
`combine(n: int, k: int) -> List[List[int]]`
- `1 <= k <= n`.
- The order of the combinations, and of values inside each, does not matter.

## Edge cases
- `k = n`: one combination, `[1, ..., n]`.
- `k = 1`: `n` single-value combinations.
- `n = 1, k = 1`: `[[1]]`.

## Examples
`n = 4, k = 2` → `[[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]`.
`n = 1, k = 1` → `[[1]]`.

## Constraints
- `1 <= k <= n <= 12`

## Target complexity
Time O(k * C(n, k)), space O(k) besides the output.
