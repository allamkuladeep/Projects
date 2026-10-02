# 269. Alien Dictionary

**Hard** · Graphs → *Topological Sort (Kahn / DFS colors)*

`words` is sorted lexicographically in an unknown alphabet. Return a string of the unique letters in a valid order (any valid order accepted), or `""` if the ordering is inconsistent (cycle, or a prefix appearing after its extension).

**Example**
```
["wrt","wrf","er","ett","rftt"] -> "wertf"
["z","x"] -> "zx"
["z","x","z"] -> ""
["abc","ab"] -> ""
```
