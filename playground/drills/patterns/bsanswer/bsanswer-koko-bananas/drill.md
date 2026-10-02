# Minimum eating speed (Koko)

**Medium** · Binary Search on Answer space — binary search the smallest feasible speed

## Goal
Koko eats from one pile per hour at `k` bananas per hour (a pile with fewer than `k` takes the whole hour). Return the minimum integer `k` that lets her finish all piles within `h` hours.
Practise binary search on the answer: search the value range, not the indices, with a monotonic feasibility check.

## Contract
`min_eating_speed(piles: List[int], h: int) -> int`

- `len(piles) <= h`, so an answer always exists (at most `max(piles)`).

## Edge cases
- `h == len(piles)`: the answer is `max(piles)`.
- Very large `h`: the answer can be `1`.
- A single pile.

## Examples
`piles = [3, 6, 7, 11], h = 8` → `4`: hours are `1 + 2 + 2 + 3 = 8`; at speed 3 they would be 10.

`piles = [30, 11, 23, 4, 20], h = 5` → `30`.

## Constraints
- `1 <= len(piles) <= 3000`
- `1 <= piles[i] <= 10^9`
- `len(piles) <= h <= 10^9`

## Target complexity
Time O(n log M) where M = max(piles), space O(1).
