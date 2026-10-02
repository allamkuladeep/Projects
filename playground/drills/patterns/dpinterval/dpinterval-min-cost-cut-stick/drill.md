# Minimum cost to cut a stick

**Hard** · Interval / partition DP — DP over pieces between consecutive cut positions

## Goal
A stick of length `n` must be cut at every position in `cuts`, in any order. Each cut costs the length of the piece being cut. Return the minimum total cost.
Practise partition DP: the state is the piece between two cut positions, the choice is which cut inside it happens first.

## Contract
`min_cost(n: int, cuts: List[int]) -> int`

- `cuts` holds distinct positions strictly between `0` and `n`, in any order.

## Edge cases
- No cuts returns `0`.
- A single cut returns `n`.
- Cuts at adjacent positions.

## Examples
`n = 7, cuts = [1, 3, 4, 5]` → `16` (cut at 3, then 5, then 1, then 4: `7 + 4 + 3 + 2`).

`n = 9, cuts = [5, 6, 1, 4, 2]` → `22`.

## Constraints
- `2 <= n <= 10^6`
- `0 <= len(cuts) <= min(n - 1, 60)`, distinct, `1 <= cuts[i] <= n - 1`

## Target complexity
Time O(m^3), space O(m^2), where m is the number of cuts.
