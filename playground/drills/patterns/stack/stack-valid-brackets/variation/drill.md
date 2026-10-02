# Longest valid parentheses substring

**Hard** · Stack (matching / simulation) — stack of indices with a moving base

## Goal
Return the length of the longest contiguous substring of `s` that is a balanced parentheses string.
The twist: the stack stores indices, and its bottom is the index just before the current valid run.

## Contract
`longest_valid(s: str) -> int`

- `s` contains only `(` and `)`.

## Edge cases
- Empty string returns `0`.
- No valid pair at all (`")))("`) returns `0`.
- Two valid runs separated by an unmatched `)` are not joined.

## Examples
`s = ")()())"` → `4`: the substring `"()()"`.

`s = "(()"` → `2`.

## Constraints
- `0 <= len(s) <= 10000`
- `s[i]` is `(` or `)`

## Target complexity
Time O(n), space O(n).
