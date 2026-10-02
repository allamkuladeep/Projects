# Count subsets with sum at most a limit

**Hard** · Meet in the middle — sorted half-sums plus an upper-bound binary search

## Goal
Count the subsets of `weights` (by index, including the empty subset) whose total is `<= limit`.
Practise the counting form of meet in the middle: each left-half sum pairs with a prefix of the sorted right-half sums.

## Contract
`count_subsets_at_most(weights: List[int], limit: int) -> int`

- Subsets are counted by index set; the empty subset (sum 0) always counts.

## Edge cases
- Empty `weights` returns `1`.
- Every weight larger than `limit` returns `1`.
- A limit at least the total returns `2^n`.

## Examples
`weights = [1, 2, 3], limit = 3` → `5` (`{}`, `{1}`, `{2}`, `{3}`, `{1, 2}`).

`weights = [4, 4, 4], limit = 8` → `7` (the empty set, three singles and three pairs).

## Constraints
- `0 <= len(weights) <= 30` (2^30 subsets is too many to enumerate)
- `1 <= weights[i] <= 10^9`, `0 <= limit <= 3 * 10^10`

## Target complexity
Time O(2^(n/2) * n), space O(2^(n/2)).
