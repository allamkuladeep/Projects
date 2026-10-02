# Reservoir sample of k items

**Medium** · Fixture group B — reservoir sampling

## Goal
Return `min(k, len(stream))` items chosen from `stream`, using the injected `rng`.

## Contract
`sample_k(stream: List[int], k: int, rng: random.Random) -> List[int]`. Any valid sample (a sub-multiset of the stream of the right size) is accepted.

## Edge cases
- `k >= len(stream)` returns the whole stream.
- Empty stream returns `[]`.

## Examples
`stream = [1, 2, 3, 4], k = 2` → for example `[3, 1]`.

## Constraints
`0 <= len(stream) <= 5000`, `1 <= k <= 50`.

## Target complexity
Time O(n), space O(k).
