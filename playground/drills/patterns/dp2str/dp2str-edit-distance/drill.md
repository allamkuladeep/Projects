# Edit distance

**Medium** · Two-string DP — `dp[i][j]` over prefixes with insert / delete / replace transitions

## Goal
Return the minimum number of single-character inserts, deletes and replacements that turn `a` into `b`.
Practise the two-string prefix table and its three transitions, kept to two rows.

## Contract
`min_distance(a: str, b: str) -> int`

- Each operation costs 1.

## Edge cases
- Either string empty: the answer is the other string's length.
- Equal strings return `0`.
- Strings with no common characters.

## Examples
`a = "horse", b = "ros"` → `3` (replace `h` with `r`, delete `r`, delete `e`).

`a = "intention", b = "execution"` → `5`.

## Constraints
- `0 <= len(a), len(b) <= 200`
- lowercase letters

## Target complexity
Time O(n * m), space O(m).
