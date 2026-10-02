# Decode a k[encoded] string

**Medium** · Stack (matching / simulation) — push (prefix, k) on '[' and expand on ']'

## Goal
Decode a string where `k[inner]` means `inner` repeated `k` times. Brackets nest.
Practise the decode stack: each `[` saves the partial result and its repeat count, each `]` folds the inner result back into the saved prefix.

## Contract
`decode_string(s: str) -> str`

- `s` is well formed: digits only appear as a repeat count directly before `[`, brackets are balanced, letters are lowercase.
- `1 <= k <= 9` in generated tests; multi-digit counts are also legal and must work.

## Edge cases
- Empty string returns `""`.
- No brackets at all returns `s` unchanged.
- `1[x]` is legal and returns `x`.
- Nesting depth up to 4.

## Examples
`s = "3[a2[c]]"` → `"accaccacc"`: `2[c]` is `cc`, so the outer group is `acc` three times.

`s = "2[abc]3[cd]ef"` → `"abcabccdcdcdef"`.

## Constraints
- `0 <= len(s) <= 3050`
- decoded length `<= 100000`

## Target complexity
Time O(n + output), space O(n + output).
