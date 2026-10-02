# Longest palindromic substring (Manacher)
**Hard** · String matching / rolling hash — mirror radii around the rightmost palindrome
## Goal
Return the length of the longest palindromic substring of `s`. Practise Manacher's algorithm, which
reuses the mirror of each position inside the rightmost palindrome found so far.
## Contract
`longest_palindrome(s: str) -> int`
- Return the length only.
## Edge cases
- Empty string returns `0`; one character returns `1`.
- Even-length palindromes (`"cbbd"` → `2`).
- The whole string is a palindrome.
## Examples
`s = "babad"` → `3` (`"bab"` or `"aba"`).
`s = "cbbd"` → `2` (`"bb"`).
## Constraints
- `0 <= len(s) <= 3000`, letters `a`–`c` or `a`–`z`
## Target complexity
Time O(n), space O(n).
