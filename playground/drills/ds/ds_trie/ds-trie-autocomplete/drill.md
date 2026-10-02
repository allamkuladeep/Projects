# Autocomplete: top-k suggestions by frequency

**Hard** · Trie — walk to the prefix node, DFS its subtree, rank by count then alphabet

## Goal
Build a search-box autocomplete: record typed words, and for a prefix return the `k` most frequent stored words that start with it.
Practise the trie "walk then collect" pattern behind autocomplete and suggestion features.

## Contract
```python
class Autocomplete:
    def __init__(self) -> None
    def insert(self, word: str) -> None              # one more occurrence of word
    def suggest(self, prefix: str, k: int) -> List[str]
```

- `suggest` returns at most `k` words that start with `prefix` (a word counts as starting with itself).
- Fixed ordering: higher insert count first; equal counts in lexicographic (alphabetical) order.
- Fewer than `k` matches returns all of them; no match returns `[]`.

## Edge cases
- `suggest` on an empty structure, or for a prefix with no stored word, returns `[]`.
- Ties on count, broken alphabetically (`"car"` before `"cart"` before `"cat"`).
- The prefix itself is a stored word.
- `k` larger than the number of matches.

## Examples
Insert `car, cat, car, cart, dog`. Counts: car 2, cat 1, cart 1, dog 1.
`suggest("ca", 2)` → `["car", "cart"]` (car has the highest count; cart beats cat alphabetically).
`suggest("d", 3)` → `["dog"]`; `suggest("x", 3)` → `[]`.

## Constraints
- `1 <= len(ops) <= 1000`
- `1 <= len(word), len(prefix) <= 8`, lowercase letters
- `1 <= k <= 5`

## Target complexity
Time O(L) per insert; O(L + m log k) per suggest for m stored words under the prefix. Space O(total characters inserted).
