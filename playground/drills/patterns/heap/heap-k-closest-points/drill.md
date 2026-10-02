# K closest points to the origin

**Medium** · Top-K / Kth element — size-k max-heap via negated keys

## Goal
Return the `k` points closest to `(0, 0)` by Euclidean distance.
Practise the "k smallest" twin of top-k: `heapq` is a min-heap, so negate the key to keep the k best with the worst on top.

## Contract
`k_closest(points: List[List[int]], k: int) -> List[List[int]]`
- Each point is `[x, y]`; `1 <= k <= len(points)`.
- Order the result by squared distance, then `x`, then `y` (all ascending). Ties are broken the same way when choosing which points make the cut, so the answer is unique.
- The same point may appear more than once; each copy is a separate point.

## Edge cases
- `k = len(points)` returns every point, sorted.
- Several points at the same distance (for example `[1, 0]`, `[0, 1]`, `[-1, 0]`).
- Duplicate points.
- The origin itself (distance 0).

## Examples
`points = [[1, 3], [-2, 2]], k = 1` → `[[-2, 2]]` (squared distances 10 and 8).
`points = [[1, 0], [0, 1], [-1, 0]], k = 2` → `[[-1, 0], [0, 1]]` (all at distance 1, ordered by x).

## Constraints
- `1 <= len(points) <= 5000`
- `-10^4 <= x, y <= 10^4`

## Target complexity
Time O(n log k), space O(k).
