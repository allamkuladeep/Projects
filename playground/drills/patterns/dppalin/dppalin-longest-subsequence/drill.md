# Longest palindromic subsequence

**Medium** · Palindrome DP / expand around center — `dp[i][j]` over ranges of one string

## Goal
Return the length of the longest subsequence of `s` that reads the same forwards and backwards.
Practise the range table `dp[i][j]`, where matching ends wrap the inner range.

## Contract
`longest_palindrome_subseq(s: str) -> int`

- A subsequence keeps order but may skip characters.

## Edge cases
- A single character returns `1`.
- All characters distinct returns `1`.
- A string that is already a palindrome returns its length.

## Examples
`s = "bbbab"` → `4` (`"bbbb"`).

`s = "cbbd"` → `2` (`"bb"`).

## Constraints
- `1 <= len(s) <= 300`
- lowercase letters

## Target complexity
Time O(n^2), space O(n).
