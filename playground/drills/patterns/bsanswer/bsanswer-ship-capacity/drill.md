# Least ship capacity within D days

**Medium** · Binary Search on Answer space — binary search capacity with a greedy day count

## Goal
Packages must ship in the given order; each day the ship carries a prefix of the remaining packages whose total weight is at most the capacity. Return the least capacity that ships everything within `days` days.
Practise "minimise the maximum" with binary search on the answer and a greedy O(n) feasibility check.

## Contract
`ship_within_days(weights: List[int], days: int) -> int`

- Packages cannot be split or reordered.
- `1 <= days <= len(weights)`.

## Edge cases
- `days == 1`: the answer is `sum(weights)`.
- `days == len(weights)`: the answer is `max(weights)`.
- A single package.

## Examples
`weights = [1..10], days = 5` → `15`: `[1-5] [6,7] [8] [9] [10]`.

`weights = [3, 2, 2, 4, 1, 4], days = 3` → `6`: `[3,2] [2,4] [1,4]`.

## Constraints
- `1 <= len(weights) <= 5000`
- `1 <= weights[i] <= 500`
- `1 <= days <= len(weights)`

## Target complexity
Time O(n log S) where S = sum(weights), space O(1).
