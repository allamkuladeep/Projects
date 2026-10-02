# Count palindromic substrings

**Medium** · Palindrome DP / expand around center — grow every palindrome from its centre

## Goal
Return how many substrings of `s` are palindromes. Substrings at different positions count separately.
Practise expand-around-centre over all `2n - 1` centres, an O(1)-space alternative to the `dp[i][j]` table.

## Contract
`count_substrings(s: str) -> int`

- Every single character is a palindrome.

## Edge cases
- A single character returns `1`.
- All characters equal: `n * (n + 1) // 2`.
- Even-length palindromes such as `"abba"`.

## Examples
`s = "abc"` → `3` (`"a"`, `"b"`, `"c"`).

`s = "aaa"` → `6` (three `"a"`, two `"aa"`, one `"aaa"`).

## Constraints
- `1 <= len(s) <= 2000` (strings of one repeated letter are at most 500 long)
- lowercase letters

## Target complexity
Time O(n^2), space O(1).
