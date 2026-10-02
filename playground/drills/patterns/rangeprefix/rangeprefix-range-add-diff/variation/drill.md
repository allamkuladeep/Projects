# Car pooling (difference array over time)
**Medium** · Difference array & 2-D prefix sums — passengers on board as a prefix sum of events
## Goal
Each trip `[num, from, to]` picks up `num` passengers at kilometre `from` and drops them at `to`.
The car only drives forward. Return whether the car never carries more than `capacity` passengers.
The twist: a trip is a range update on the half-open interval `[from, to)`.
## Contract
`car_pooling(trips: List[List[int]], capacity: int) -> bool`
- Passengers leave at `to` before new passengers board at the same point.
## Edge cases
- No trips returns `true`.
- A drop-off and a pick-up at the same kilometre do not overlap.
## Examples
`trips = [[2, 1, 5], [3, 3, 7]], capacity = 4` → `false` (5 passengers on `[3, 5)`).
`trips = [[2, 1, 5], [3, 5, 7]], capacity = 3` → `true`.
## Constraints
- `0 <= len(trips) <= 1500`
- `1 <= num <= 100`, `0 <= from < to <= 1000`, `1 <= capacity <= 10^5`
## Target complexity
Time O(T + q) with `T = 1001`, space O(T).
