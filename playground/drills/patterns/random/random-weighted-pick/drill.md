# Weighted random index (prefix sums + binary search)
**Medium** · Randomized / sampling — map a uniform integer onto prefix-sum ranges
## Goal
Return index `i` with probability `weights[i] / sum(weights)`. Practise turning a weighted choice
into a uniform draw plus a binary search over prefix sums.
## Contract
`WeightedPicker(weights: List[int], rng: random.Random)`; store `rng` and use it for every draw.
- `pick_index() -> int` returns a random index. An index with weight `0` must never be returned.
- The checker accepts any index with positive weight; the distribution is the point of the technique but is not machine-checked.
## Edge cases
- Zero weights anywhere, including the first and last positions.
- A single positive weight: always that index.
## Examples
`weights = [1, 3]`: `pick_index()` returns `1` about 75% of the time and `0` about 25%.
`weights = [0, 5, 0]`: `pick_index()` always returns `1`.
## Constraints
- `1 <= len(weights) <= 1000`, `0 <= weights[i] <= 10^5`, at least one weight positive
- At most 1000 ops per case
## Target complexity
Time O(n) build, O(log n) pick; space O(n).
