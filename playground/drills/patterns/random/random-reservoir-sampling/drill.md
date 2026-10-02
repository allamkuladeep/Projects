# Reservoir sampling (k items from a stream)
**Medium** · Randomized / sampling — keep item i with probability k / (i + 1)
## Goal
Choose `k` items uniformly at random from `stream` in one left-to-right pass with O(k) memory, as
if the stream's length were unknown. Practise Algorithm R reservoir sampling.
## Contract
`reservoir_sample(stream: List[int], k: int, rng: random.Random) -> List[int]`
- `rng` is a seeded `random.Random`; use it for every random choice (no global `random`, no `rng.sample`).
- Return `min(k, len(stream))` values taken from distinct positions of `stream`, in any order.
- The checker verifies that the sample is valid; uniformity is the point of the technique but is not machine-checked.
## Edge cases
- `k >= len(stream)` returns every item.
- Empty stream returns `[]`.
- Duplicate values in the stream may each be sampled once per occurrence.
## Examples
`stream = [1, 2, 3, 4, 5], k = 2` → for example `[1, 4]` (any two items from distinct positions).
`stream = [7, 7, 8], k = 5` → `[7, 7, 8]` in any order.
## Constraints
- `0 <= len(stream) <= 2000`, `1 <= k <= 50`
- `-10^6 <= stream[i] <= 10^6`
## Target complexity
Time O(n), space O(k).
