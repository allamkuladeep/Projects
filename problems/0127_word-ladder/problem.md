# 127. Word Ladder

**Hard** · Graphs → *BFS shortest path (unweighted / multi-source)*

Transform `beginWord` into `endWord` one letter at a time, where every intermediate word must be in `wordList`. Return the number of words in the shortest sequence (including both ends), or 0.

**Example**
```
"hit" -> "cog", ["hot","dot","dog","lot","log","cog"] -> 5   (hit-hot-dot-dog-cog)
"hit" -> "cog", ["hot","dot","dog","lot","log"] -> 0
```
