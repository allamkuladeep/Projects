# Z-function
**Medium** · String matching / rolling hash — reuse the rightmost match box [l, r)
## Goal
Return the Z-array of `s`: `z[i]` is the length of the longest common prefix of `s` and `s[i:]`,
with the convention `z[0] = 0`. Practise the linear-time Z algorithm.
## Contract
`z_function(s: str) -> List[int]`
- `len(z) == len(s)`; `z[0] == 0`.
## Edge cases
- Empty string returns `[]`; one character returns `[0]`.
- A single repeated character gives `[0, n-1, n-2, ..., 1]`.
## Examples
`s = "aaaaa"` → `[0, 4, 3, 2, 1]`.
`s = "aaabaab"` → `[0, 2, 1, 0, 2, 1, 0]` (`s[4:] = "aab"` shares `"aa"` with `s`).
## Constraints
- `0 <= len(s) <= 5000`, lowercase letters
## Target complexity
Time O(n), space O(n).
