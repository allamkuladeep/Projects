# Trie: insert, search, starts_with

**Medium** · Trie — char-keyed children plus an end-of-word flag

## Goal
Implement a prefix tree over lowercase words.
Practise the trie walk shared by every trie operation: follow `children[ch]` one character at a time, creating nodes on insert and stopping early on lookups.

## Contract
```python
class Trie:
    def __init__(self) -> None
    def insert(self, word: str) -> None
    def search(self, word: str) -> bool        # word was inserted
    def starts_with(self, prefix: str) -> bool # some inserted word starts with prefix
```

- Words and prefixes are non-empty strings of lowercase letters.
- Inserting the same word twice is the same as inserting it once.

## Edge cases
- Queries on an empty trie return `False`.
- A prefix of an inserted word is not itself a word until it is inserted (`search("app")` after `insert("apple")` is `False`).
- A query longer than every inserted word.
- Tiny alphabets (`"ab"`), which make long shared prefixes.

## Examples
`ops = ["Trie","insert","search","search","starts_with","insert","search"]`,
`args = [[],["apple"],["apple"],["app"],["app"],["app"],["app"]]` → `[null,null,true,false,true,null,true]`.

## Constraints
- `1 <= len(ops) <= 1000`
- `1 <= len(word), len(prefix) <= 8`, lowercase letters

## Target complexity
Time O(L) per operation for a word of length L; space O(total characters inserted).
