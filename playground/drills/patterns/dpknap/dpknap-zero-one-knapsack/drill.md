# 0/1 knapsack: best value

**Medium** · Knapsack / Unbounded — one-row DP over capacity, iterated in reverse for 0/1 items

## Goal
Pick a subset of items with total weight at most `capacity` and the largest total value.
Practise the space-optimised 0/1 knapsack: a single `best[0..W]` row updated from high capacity to low.

## Contract
`knapsack(weights: List[int], values: List[int], capacity: int) -> int`

- Item `i` has weight `weights[i]` and value `values[i]`; each item is taken at most once.
- Returns the maximum total value (`0` when nothing fits).

## Edge cases
- No items returns `0`.
- Every item heavier than `capacity` returns `0`.
- `capacity == 0`.

## Examples
`weights = [1, 3, 4, 5], values = [1, 4, 5, 7], capacity = 7` → `9` (items of weight 3 and 4).

`weights = [], values = [], capacity = 10` → `0`.

## Constraints
- `0 <= n <= 100`, `len(weights) == len(values) == n`
- `1 <= weights[i] <= 30`, `0 <= values[i] <= 1000`
- `0 <= capacity <= 5 * n`

## Target complexity
Time O(n * W), space O(W), where W is the capacity.
