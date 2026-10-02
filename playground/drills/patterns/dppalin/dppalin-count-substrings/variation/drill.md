# Longest palindromic substring (leftmost)

**Medium** · Palindrome DP / expand around center — keep the best centre instead of counting

## Goal
Return the longest palindromic substring of `s`. If several have the maximum length, return the one that starts first.
The twist: the same expansion loop tracks the best span instead of a count.

## Contract
`longest_palindrome(s: str) -> str`

- Ties on length are broken by the smallest start index.

## Edge cases
- A single character returns itself.
- No palindrome longer than 1: return `s[0]`.
- The whole string is a palindrome.

## Examples
`s = "babad"` → `"bab"` (`"aba"` is as long but starts later).

`s = "cbbd"` → `"bb"`.

## Constraints
- `1 <= len(s) <= 2000` (strings of one repeated letter are at most 500 long)
- lowercase letters

## Target complexity
Time O(n^2), space O(1).
