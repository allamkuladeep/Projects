# KMP prefix function
**Medium** · String matching / rolling hash — borders and the fallback chain k = pi[k - 1]
## Goal
Return the prefix function `pi` of `s`: `pi[i]` is the length of the longest proper prefix of
`s[:i + 1]` that is also a suffix of it. This table is the heart of Knuth–Morris–Pratt.
## Contract
`prefix_function(s: str) -> List[int]`
- `len(pi) == len(s)` and `pi[0] == 0`.
## Edge cases
- Empty string returns `[]`.
- All-distinct characters give all zeros.
- A single repeated character gives `[0, 1, 2, ...]`.
## Examples
`s = "aabaaab"` → `[0, 1, 0, 1, 2, 2, 3]`. At `i = 5` the border `"aa"` cannot be extended by `"a"` vs `"b"`, so fall back to `"a"` and extend it to `"aa"`.
`s = "abcd"` → `[0, 0, 0, 0]`.
## Constraints
- `0 <= len(s) <= 5000`, lowercase letters
## Target complexity
Time O(n), space O(n).
