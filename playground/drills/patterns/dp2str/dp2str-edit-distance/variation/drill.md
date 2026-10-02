# Longest common subsequence

**Medium** · Two-string DP — the same prefix table with match / skip transitions

## Goal
Return the length of the longest subsequence that appears in both `a` and `b`.
The twist: the transitions change to "match extends the diagonal" and "otherwise skip a char from either string".

## Contract
`lcs_length(a: str, b: str) -> int`

- A subsequence keeps order but may skip characters.

## Edge cases
- Either string empty returns `0`.
- No common characters returns `0`.
- Equal strings return their length.

## Examples
`a = "abcde", b = "ace"` → `3` (`"ace"`).

`a = "abc", b = "def"` → `0`.

## Constraints
- `0 <= len(a), len(b) <= 200`
- lowercase letters

## Target complexity
Time O(n * m), space O(m).
