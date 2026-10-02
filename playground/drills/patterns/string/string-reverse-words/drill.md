# Reverse the words of a sentence
**Medium** · String processing & simulation — right-to-left word scan
## Goal
Return the words of `s` in reverse order, separated by single spaces, with no leading or trailing
spaces. Practise index-based word scanning instead of relying on `split()`.
## Contract
`reverse_words(s: str) -> str`
- A word is a maximal run of non-space characters. Only the space character `" "` separates words.
## Edge cases
- Leading, trailing and repeated spaces disappear.
- A string of only spaces (or empty) returns `""`.
- A single word is returned unchanged.
## Examples
`s = "the sky is blue"` → `"blue is sky the"`.
`s = "  hello world  "` → `"world hello"`.
## Constraints
- `0 <= len(s) <= 10000`; at most 1000 words of lowercase letters
## Target complexity
Time O(n), space O(n).
