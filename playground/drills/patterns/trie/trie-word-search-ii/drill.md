# Word search II (trie-pruned DFS)

**Hard** · Trie (prefix tree) — board DFS that walks a trie in lockstep and prunes dead branches

## Goal
Return every word from `words` that can be traced on the board through horizontally or vertically adjacent cells, using each cell at most once per word.
Practise driving a backtracking search with a trie so all words are searched at once.

## Contract
`find_words(board: List[List[str]], words: List[str]) -> List[str]`
- `board` cells are single lowercase letters; `words` are distinct. Return the found words in any order.

## Edge cases
- No word is found: return `[]`.
- A word that needs the same cell twice is not found.
- Words that are prefixes of other words.

## Examples
`board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], words = ["oath","pea","eat","rain"]` → `["eat","oath"]`.
`board = [["a","b"],["c","d"]], words = ["abcb"]` → `[]`.

## Constraints
- `1 <= rows, cols <= 6`
- `1 <= len(words) <= 60`, `1 <= len(words[i]) <= 7`

## Target complexity
Time O(R * C * 4^L), space O(total word length).
