# Wildcard matching (? and *)

**Hard** · Two-string DP — prefix-match table where `*` absorbs zero or more characters

## Goal
Return whether pattern `p` matches the whole string `s`, where `?` matches any one character and `*` matches any sequence (including empty).
Practise a boolean two-string DP; naive backtracking on many `*` is exponential.

## Contract
`is_match(s: str, p: str) -> bool`

- The match must cover all of `s` and all of `p`.
- `p` may contain consecutive `*`.

## Edge cases
- Empty `s` matches only a pattern made of `*` (or the empty pattern).
- Empty `p` matches only empty `s`.
- Patterns like `*a*a*a*b` against a long run of `a` (backtracking blows up here).

## Examples
`s = "adceb", p = "*a*b"` → `True` (first `*` matches empty, second matches `"dce"`).

`s = "aa", p = "a"` → `False`.

## Constraints
- `0 <= len(s) <= 200`, `0 <= len(p) <= 100`
- `s` has lowercase letters; `p` has lowercase letters, `?` and `*`

## Target complexity
Time O(n * m), space O(m).
