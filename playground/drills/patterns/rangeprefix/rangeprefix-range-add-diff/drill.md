# Range additions with a difference array
**Medium** · Difference array & 2-D prefix sums — O(1) range update, one prefix pass at the end
## Goal
Start from an array of `n` zeros. Each update `[l, r, v]` adds `v` to every index in `l..r`
(inclusive). Return the final array. Practise the 1-D difference array.
## Contract
`range_add(n: int, updates: List[List[int]]) -> List[int]`
## Edge cases
- No updates returns all zeros.
- `l == r` (single index); `r == n - 1` (the cancel lands past the end).
- Negative `v`.
## Examples
`n = 5, updates = [[1, 3, 2], [2, 4, 3], [0, 2, -2]]` → `[-2, 0, 3, 5, 3]`.
After the first update `[0, 2, 2, 2, 0]`, after the second `[0, 2, 5, 5, 3]`, after the third `[-2, 0, 3, 5, 3]`.
`n = 3, updates = []` → `[0, 0, 0]`.
## Constraints
- `1 <= n <= 2000`, `0 <= len(updates) <= 2000`
- `0 <= l <= r < n`, `-1000 <= v <= 1000`
## Target complexity
Time O(n + q), space O(n).
