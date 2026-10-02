# Decode ways (mod 10^9 + 7)

**Medium** · 1-D DP (linear sequence) — count decodings of a prefix from the two shorter prefixes

## Goal
Letters map to numbers `A = 1 ... Z = 26`. Given a digit string `s`, count the ways to split it into codes `1..26`, modulo `10^9 + 7`.
Practise a counting 1-D DP where `ways[i]` depends on a one-character and a two-character step.

## Contract
`num_decodings(s: str) -> int`

- A code is a one-digit string `"1"`..`"9"` or a two-digit string `"10"`..`"26"`; `"0"` and codes with a leading zero such as `"06"` are invalid.
- Return the count modulo `1_000_000_007` (`0` when no decoding exists).

## Edge cases
- A string starting with `'0'` returns `0`.
- A `'0'` not preceded by `'1'` or `'2'` makes the answer `0`.
- A single digit returns `1` (or `0` for `"0"`).

## Examples
`s = "226"` → `3` (`2 2 6`, `22 6`, `2 26`).

`s = "06"` → `0` (`"06"` is not a valid code and `"0"` alone is invalid).

## Constraints
- `1 <= len(s) <= 10000`
- `s` contains only digits `'0'..'9'`

## Target complexity
Time O(n), space O(1).
