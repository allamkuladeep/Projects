# Longest substring with at most k distinct characters

**Medium** · Sliding Window (variable size) — validity measured by a frequency map

## Goal
Return the length of the longest substring of `s` that contains at most `k` distinct characters.
The twist: the window is invalid when the frequency map has more than `k` keys.

## Contract
`longest_k_distinct(s: str, k: int) -> int`
- `k >= 1`.

## Edge cases
- Empty string returns `0`.
- `k` at least the number of distinct characters: returns `len(s)`.
- `k == 1`: the longest run of one character.

## Examples
`s = "eceba", k = 2` → `3` (`"ece"`).
`s = "aa", k = 1` → `2`.

## Constraints
- `0 <= len(s) <= 8000`, lowercase letters
- `1 <= k <= 26`

## Target complexity
Time O(n), space O(k).
