# Word ladder

**Hard** · BFS shortest path (unweighted / multi-source) — BFS on an implicit graph built from wildcard buckets

## Goal
Return the number of words in the shortest transformation sequence from `begin_word` to `end_word`, changing one letter at a time, where every intermediate word (and `end_word`) is in `word_list`. Return `0` if impossible.
Practise BFS on an implicit graph whose edges you generate on the fly.

## Contract
`ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int`
- All words have the same length and use lowercase letters; `begin_word != end_word`.
- `begin_word` need not be in `word_list`; `end_word` must be, or the answer is `0`.
- The count includes both `begin_word` and `end_word`.

## Edge cases
- `end_word` not in `word_list` returns `0`.
- `begin_word` one letter away from `end_word` returns `2`.

## Examples
`begin_word = "hit", end_word = "cog", word_list = ["hot","dot","dog","lot","log","cog"]` → `5` (`hit → hot → dot → dog → cog`).
`begin_word = "hit", end_word = "cog", word_list = ["hot","dot","dog","lot","log"]` → `0`.

## Constraints
- `1 <= len(word_list) <= 600`, words of length 1..4, distinct

## Target complexity
Time O(N * L^2), space O(N * L^2).
