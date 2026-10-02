# Does s contain a permutation of p?

**Medium** · Sliding Window (fixed size) — early exit on the first matching window

## Goal
Return `True` if some substring of `s` is a permutation of `p`, else `False`.
The twist: a yes/no answer, so return on the first matching window.

## Contract
`check_inclusion(p: str, s: str) -> bool`
- `p` is non-empty.

## Edge cases
- `len(p) > len(s)` (including empty `s`) returns `False`.
- The match is at the very start or the very end of `s`.

## Examples
`p = "ab", s = "eidbaooo"` → `True` (`"ba"` at index 3).
`p = "ab", s = "eidboaoo"` → `False`.

## Constraints
- `0 <= len(s) <= 20000`, `1 <= len(p) <= 10`
- lowercase letters `a`–`z`

## Target complexity
Time O(26 * n), space O(1).
