# Trie with delete and pruning

**Medium** · Trie — unmark the end flag, then prune dead branches bottom-up

## Goal
Add `delete(word)` to the trie. It returns whether the word was present, and it must remove nodes that no longer lead to any word.
The twist: clearing the end flag alone is not enough. `starts_with` would still see the dead branch, so prune childless, non-end nodes on the way back up.

## Contract
```python
class Trie:
    def __init__(self) -> None
    def insert(self, word: str) -> None
    def search(self, word: str) -> bool
    def starts_with(self, prefix: str) -> bool
    def delete(self, word: str) -> bool     # True if word was present (and is now removed)
```

- Words are sets: inserting a word twice and deleting it once removes it.
- Deleting a word must not affect longer or shorter words that share its path.

## Edge cases
- Deleting a word that was never inserted, or was already deleted, returns `False`.
- Deleting a word that is a prefix of another word (only the end flag changes).
- Deleting a word that has another word as a prefix (prune only down to that word).
- `starts_with` on the prefix of a deleted word.

## Examples
`ops = ["Trie","insert","insert","delete","search","search","starts_with","delete"]`,
`args = [[],["app"],["apple"],["app"],["app"],["apple"],["app"],["app"]]` → `[null,null,null,true,false,true,true,false]`.

`insert("ab")`, `delete("ab")` → `true`, then `starts_with("a")` → `false` (the branch was pruned).

## Constraints
- `1 <= len(ops) <= 1000`
- `1 <= len(word), len(prefix) <= 8`, lowercase letters

## Target complexity
Time O(L) per operation, space O(total characters stored).
