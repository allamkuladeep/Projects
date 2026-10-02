# 208. Implement Trie (Prefix Tree)

**Medium** · Trees → *Trie (prefix tree)*

Implement a prefix tree: `insert(word)`, `search(word) -> bool` (exact word), `startsWith(prefix) -> bool`.

**Example**
```
Trie(); insert("apple"); search("apple")->True; search("app")->False; startsWith("app")->True; insert("app"); search("app")->True
```
*Google (2026, round 1) asked a story problem - hierarchical strings with values summed over ancestors - whose clean solution is a Trie. The candidate had not practised tries.*
