# Regular expression matching (. and *)

**Hard** · Two-string DP — prefix table where `x*` means zero or more of `x`

## Goal
Return whether pattern `p` matches all of `s`, where `.` matches any one character and `x*` matches zero or more copies of the preceding element `x`.
Practise the regex DP: handle each `x*` pair as "skip it" or "use it once more".

## Contract
`is_match(s: str, p: str) -> bool`

- `p` is well formed: it never starts with `*` and never has two `*` in a row; every `*` follows a letter or `.`.
- The match must cover all of `s`.

## Edge cases
- Empty `s` matches patterns like `a*b*.*`.
- Empty `p` matches only empty `s`.
- `a*a*a*...c` against a long run of `a` (plain recursion is exponential).

## Examples
`s = "aa", p = "a*"` → `True` (`a*` repeats `a` twice).

`s = "aa", p = "a"` → `False`.

## Constraints
- `0 <= len(s) <= 100`, `0 <= len(p) <= 100`
- `s` has lowercase letters; `p` has lowercase letters, `.` and `*`

## Target complexity
Time O(n * m), space O(n * m).
