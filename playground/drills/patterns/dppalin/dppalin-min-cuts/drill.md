# Palindrome partitioning: minimum cuts

**Hard** · Palindrome DP / expand around center — palindromes from centres feed a 1-D cut DP

## Goal
Split `s` into pieces that are all palindromes, using as few cuts as possible. Return that number of cuts.
Practise combining expand-around-centre with a prefix DP: each palindrome found is a transition.

## Contract
`min_cut(s: str) -> int`

- `k` pieces use `k - 1` cuts; a palindrome needs `0` cuts.

## Edge cases
- A single character returns `0`.
- A string that is already a palindrome returns `0`.
- All characters distinct returns `n - 1`.

## Examples
`s = "aab"` → `1` (`"aa" | "b"`).

`s = "a"` → `0`.

## Constraints
- `1 <= len(s) <= 1500` (strings of one repeated letter are at most 375 long)
- lowercase letters

## Target complexity
Time O(n^2), space O(n).
