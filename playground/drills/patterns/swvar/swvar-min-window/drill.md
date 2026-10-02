# Minimum window containing all of t

**Hard** · Sliding Window (variable size) — need-counts plus a `missing` counter

## Goal
Return the shortest substring of `s` that contains every character of `t` with multiplicity, or `""` if none exists.
Practise the hardest variable-window form: track what is still missing, and shrink the left edge while the window stays valid.

## Contract
`min_window(s: str, t: str) -> str`
- `t` is non-empty. Characters are case-sensitive.
- If several shortest windows exist, return the leftmost one.

## Edge cases
- Empty `s` returns `""`.
- `t` longer than `s`, or a character of `t` missing from `s`, returns `""`.
- Repeated characters in `t` (`t = "aa"` needs two `a`s).

## Examples
`s = "ADOBECODEBANC", t = "ABC"` → `"BANC"`.
`s = "a", t = "aa"` → `""`.
`s = "abab", t = "ab"` → `"ab"` (the leftmost of three shortest windows).

## Constraints
- `0 <= len(s) <= 8000`, `1 <= len(t) <= 8`
- letters `a`–`e` and `A`–`E`

## Target complexity
Time O(len(s) + len(t)), space O(alphabet).
