# Trie wildcard search with '.'

**Medium** · Trie — DFS that branches into every child on a wildcard

## Goal
Store words and answer pattern searches where `.` matches any single letter.
Practise the trie DFS: a fixed letter follows one edge, a wildcard fans out over all children, and the search succeeds only on an end-of-word node at the end of the pattern.

## Contract
```python
class WordDictionary:
    def __init__(self) -> None
    def add_word(self, word: str) -> None
    def search(self, pattern: str) -> bool   # some stored word matches pattern exactly (same length)
```

- Words are non-empty lowercase strings. Patterns are non-empty strings of lowercase letters and `.`.
- `.` matches exactly one letter, never zero.

## Edge cases
- Searching an empty dictionary returns `False`.
- All-dot patterns match any word of that exact length.
- A pattern that matches a prefix of a stored word but is shorter returns `False`.
- A pattern longer than every stored word returns `False`.

## Examples
After adding `"bad"`, `"dad"`, `"mad"`: `search("pad")` → `false`, `search("bad")` → `true`, `search(".ad")` → `true`, `search("b..")` → `true`.
Expected list: `[null,null,null,null,false,true,true,true]`.

After adding only `"ab"`: `search(".")` → `false`, `search("..")` → `true`, `search("...")` → `false`.

## Constraints
- `1 <= len(ops) <= 700`
- `1 <= len(word), len(pattern) <= 8`

## Target complexity
Time O(L) per `add_word`; `search` is O(L) without dots and O(26^d * L) in the worst case with `d` dots. Space O(total characters added).
