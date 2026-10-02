# Run-length compress a string
**Easy** · String processing & simulation — group consecutive equal characters with two pointers
## Goal
Replace each run of equal consecutive characters by the character followed by the run length; omit
the length when it is `1`. Practise the run-grouping scan that many string problems reuse.
## Contract
`compress(s: str) -> str`
- Counts are written in decimal and may have several digits.
## Edge cases
- Empty string returns `""`.
- No repeats returns `s` unchanged.
- Runs of 10 or more characters produce multi-digit counts.
## Examples
`s = "aabcccccaaa"` → `"a2bc5a3"`.
`s = "zzzzzzzzzzzz"` → `"z12"`.
## Constraints
- `0 <= len(s) <= 5000`, lowercase letters
## Target complexity
Time O(n), space O(n).
