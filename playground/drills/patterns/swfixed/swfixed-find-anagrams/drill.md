# Find all anagram windows

**Medium** · Sliding Window (fixed size) — frequency-count compare on a window of `len(p)`

## Goal
Return the start indices of every substring of `s` that is an anagram of `p`, in ascending order.
Practise the fixed window with a frequency map: add the entering character, remove the leaving one, compare counts.

## Contract
`find_anagrams(s: str, p: str) -> List[int]`
- `p` is non-empty. Return indices in ascending order.

## Edge cases
- `len(p) > len(s)` (including empty `s`) returns `[]`.
- Overlapping matches (`"abab"`, `"ab"` → `[0, 1, 2]`).
- `s == p` returns `[0]`.

## Examples
`s = "cbaebabacd", p = "abc"` → `[0, 6]` (`"cba"` and `"bac"`).
`s = "abab", p = "ab"` → `[0, 1, 2]`.

## Constraints
- `0 <= len(s) <= 10000`, `1 <= len(p) <= 10`
- lowercase letters `a`–`c`

## Target complexity
Time O(26 * n), space O(1).
