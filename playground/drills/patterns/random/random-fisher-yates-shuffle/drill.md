# Shuffle an array (Fisher-Yates) with reset
**Medium** · Randomized / sampling — swap each position with a random earlier-or-equal one
## Goal
Implement a shuffler that returns uniformly random permutations of an array and can reset to the
original order. Practise the Fisher-Yates (Knuth) shuffle.
## Contract
`Shuffler(nums: List[int], rng: random.Random)`; store `rng` and use it for every random choice (no `random.shuffle`).
- `shuffle() -> List[int]` returns a random permutation of the original values.
- `reset() -> List[int]` returns the original array, in the original order.
- The checker verifies that every shuffle is a permutation and every reset is the original; uniformity is not machine-checked.
## Edge cases
- An empty or single-element array.
- Duplicate values.
- `reset()` after several shuffles still returns the original order.
## Examples
`nums = [1, 2, 3]`: `shuffle()` → for example `[3, 1, 2]`; `reset()` → `[1, 2, 3]`.
## Constraints
- `0 <= len(nums) <= 50`; at most 300 ops per case
## Target complexity
Time O(n) per shuffle, space O(n).
