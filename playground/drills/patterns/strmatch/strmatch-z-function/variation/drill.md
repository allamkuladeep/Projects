# Smallest period of a string with the Z-function
**Medium** · String matching / rolling hash — p is a period iff p + z[p] == n
## Goal
Return the smallest `p >= 1` such that `s[i] == s[i + p]` for every valid `i`.
The twist: the Z-array answers "is `s[p:]` a prefix of `s`?" for every `p` at once.
## Contract
`smallest_period(s: str) -> int`
- The period need not divide `len(s)` (`"abcabcab"` has period 3).
## Edge cases
- One character returns `1`.
- No shorter period returns `len(s)`.
## Examples
`s = "abcabcab"` → `3`.
`s = "abcd"` → `4`.
## Constraints
- `1 <= len(s) <= 5000`, lowercase letters
## Target complexity
Time O(n), space O(n).
