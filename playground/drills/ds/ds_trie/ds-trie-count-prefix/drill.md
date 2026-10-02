# Counting trie: words equal to and starting with

**Medium** · Trie — per-node pass and end counters answer counting queries in O(L)

## Goal
Build a trie that stores a multiset of words and answers "how many copies of this word?" and "how many words start with this prefix?".
Practise maintaining counters along the insert path, and the matching decrement-and-prune on erase.

## Contract
```python
class WordCounter:
    def __init__(self) -> None
    def insert(self, word: str) -> None          # adds one more copy
    def count_equal(self, word: str) -> int      # copies of word currently stored
    def count_prefix(self, prefix: str) -> int   # stored words (with multiplicity) starting with prefix
    def erase(self, word: str) -> None           # removes one copy; does nothing if word is not stored
```

- Words and prefixes are non-empty lowercase strings.
- A word counts as starting with itself.

## Edge cases
- Counting on an empty structure returns `0`.
- `erase` of a word that isn't stored (never inserted, or all copies erased) changes nothing.
- `erase` of a word that is only a prefix of stored words changes nothing.
- Multiple copies of the same word.

## Examples
Insert `"apple"` twice and `"app"` once: `count_equal("apple")` → `2`, `count_prefix("app")` → `3`.
After `erase("apple")`: `count_equal("apple")` → `1`, `count_prefix("app")` → `2`, `count_prefix("b")` → `0`.
Full expected list: `[null,null,null,null,2,3,null,1,2,0]`.

## Constraints
- `1 <= len(ops) <= 1000`
- `1 <= len(word), len(prefix) <= 8`, lowercase letters

## Target complexity
Time O(L) per operation, space O(total characters stored).
