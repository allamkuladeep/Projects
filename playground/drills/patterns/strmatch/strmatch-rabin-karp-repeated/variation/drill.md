# First occurrence by Rabin-Karp (hash + verify)
**Medium** · String matching / rolling hash — polynomial hash mod a prime, verify on a hit
## Goal
Return the smallest index where `pattern` occurs in `text`, or `-1`.
The twist: with a modular hash, equal hashes do not guarantee equal strings, so confirm every hash
hit with a direct comparison.
## Contract
`rk_search(text: str, pattern: str) -> int`
- `pattern` is non-empty. Do not use `str.find` / `str.index` / `in`.
## Edge cases
- `pattern` longer than `text` returns `-1`.
- A match at index `0` or at the very end.
## Examples
`text = "hello", pattern = "ll"` → `2`.
`text = "aaaaa", pattern = "bba"` → `-1`.
## Constraints
- `0 <= len(text) <= 5000`, `1 <= len(pattern) <= 100`, lowercase letters
## Target complexity
Time O(n + m) expected, space O(1).
