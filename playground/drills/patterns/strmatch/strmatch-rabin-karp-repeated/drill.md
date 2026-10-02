# Repeated DNA substrings with a rolling hash
**Medium** · String matching / rolling hash — Rabin–Karp window hash updated in O(1)
## Goal
Return every distinct substring of length `k` that occurs at least twice in `s` (occurrences may
overlap), sorted lexicographically. Practise the Rabin–Karp rolling update: remove the leading
character, shift, add the new one.
## Contract
`repeated_substrings(s: str, k: int) -> List[str]`
- `s` uses only `A`, `C`, `G`, `T`. Each repeated substring appears once in the result.
## Edge cases
- `k > len(s)` returns `[]`.
- Overlapping repeats count (`"AAAAAAAAAAA"` with `k = 10`).
- `k = 1` reports every letter that appears twice.
## Examples
`s = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT", k = 10` → `["AAAAACCCCC", "CCCCCAAAAA"]`.
`s = "ACGT", k = 5` → `[]`.
## Constraints
- `0 <= len(s) <= 5000`
- `1 <= k <= 20`
## Target complexity
Time O(n), space O(n).
