# Combination sum with unlimited reuse

**Medium** · Subsets / Permutations / Combinations — start index that does not advance on reuse, plus sorted pruning

## Goal
Return every distinct combination of `candidates` that sums to `target`. Each candidate may be used any number of times.
Practise the reuse variant of the start-index template and the sorted early `break`.

## Contract
`combination_sum(candidates: List[int], target: int) -> List[List[int]]`
- `candidates` are distinct positive integers (not necessarily sorted).
- Two combinations are the same if they use the same values the same number of times; each appears once.
- The order of combinations, and of values inside each, does not matter.

## Edge cases
- No combination reaches the target: `[]`.
- The target equals a candidate.
- A single candidate that divides the target.

## Examples
`candidates = [2, 3, 6, 7], target = 7` → `[[2, 2, 3], [7]]`.
`candidates = [2], target = 1` → `[]`.

## Constraints
- `1 <= len(candidates) <= 30`, distinct values in `2..40`
- `1 <= target <= 30`

## Target complexity
Exponential in the worst case, O(n^(T/m)) for target T and smallest candidate m; space O(T/m) for the recursion.
