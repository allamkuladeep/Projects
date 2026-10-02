# Word break

**Medium** · 1-D DP (linear sequence) — reachability over prefix lengths

## Goal
Return whether `s` can be split into a sequence of one or more dictionary words (words may be reused).
Practise a boolean 1-D DP over prefix lengths, where each step looks back by every word length.

## Contract
`word_break(s: str, words: List[str]) -> bool`

- `words` holds distinct non-empty lowercase words; each may be used any number of times.
- Return `True` if `s` is a concatenation of dictionary words, else `False`.

## Edge cases
- A dictionary of single letters that covers every character of `s`.
- Overlapping words such as `"a"`, `"aa"`, `"aaa"` with a final character no word ends with (plain recursion explodes here).
- A single-character `s`.

## Examples
`s = "leetcode", words = ["leet", "code"]` → `True` (`"leet" + "code"`).

`s = "catsandog", words = ["cats", "dog", "sand", "and", "cat"]` → `False`.

## Constraints
- `1 <= len(s) <= 2000`
- `1 <= len(words) <= 12`, `1 <= len(words[i]) <= 6`
- lowercase letters `'a'..'c'` in generated cases

## Target complexity
Time O(n * L), space O(n), where L is the number of distinct word lengths (substring checks against a set).
