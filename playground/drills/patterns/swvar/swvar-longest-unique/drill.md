# Longest substring without repeats

**Medium** · Sliding Window (variable size) — expand right, shrink left while invalid

## Goal
Return the length of the longest substring of `s` with no repeated character.
Practise the variable-window template: grow `r`, and move `l` forward until the window is valid again.

## Contract
`length_of_longest_substring(s: str) -> int`

## Edge cases
- Empty string returns `0`.
- All characters equal returns `1`.
- All characters distinct returns `len(s)`.

## Examples
`s = "abcabcbb"` → `3` (`"abc"`).
`s = "pwwkew"` → `3` (`"wke"`; `"pwke"` is not a substring).

## Constraints
- `0 <= len(s) <= 12000`
- lowercase letters

## Target complexity
Time O(n), space O(alphabet).
