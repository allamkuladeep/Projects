# Boats to save people

**Medium** · Greedy — sort, then pair the heaviest with the lightest when possible

## Goal
Each boat carries at most two people with total weight at most `limit`. Return the fewest boats needed for everyone.
Practise the sort-plus-two-pointers greedy and its exchange argument: pairing the heaviest with the lightest is never worse.

## Contract
`num_rescue_boats(people: List[int], limit: int) -> int`
- Every `people[i] <= limit`, so everyone fits in some boat. You may sort `people` in place.

## Edge cases
- One person: `1`.
- Nobody can share (every pair is too heavy): `n` boats.
- Everyone can pair: `ceil(n / 2)` boats.

## Examples
`people = [1, 2], limit = 3` → `1`.
`people = [3, 2, 2, 1], limit = 3` → `3` (boats `(1, 2)`, `(2)`, `(3)`).

## Constraints
- `1 <= len(people) <= 20000`
- `1 <= people[i] <= limit <= 30000`

## Target complexity
Time O(n log n), space O(1) besides sorting.
