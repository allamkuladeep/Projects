# Find all occurrences with KMP
**Medium** · String matching / rolling hash — scan the text once, fall back through the pattern's borders
## Goal
Return every index `i` with `text[i:i + len(pattern)] == pattern`, in increasing order, including
overlapping occurrences. Practise the KMP search loop on top of the prefix function.
## Contract
`find_all(text: str, pattern: str) -> List[int]`
- `pattern` is non-empty. Do not use `str.find` / `str.index` / regex.
## Edge cases
- `pattern` longer than `text` returns `[]`.
- Overlapping matches (`"aaaa"` in `"aaaaa"`) are all reported.
- Empty `text` returns `[]`.
## Examples
`text = "abababa", pattern = "aba"` → `[0, 2, 4]`.
`text = "aaaa", pattern = "b"` → `[]`.
## Constraints
- `0 <= len(text) <= 5000`, `1 <= len(pattern) <= 200`, letters `a`–`c`
## Target complexity
Time O(n + m), space O(m).
