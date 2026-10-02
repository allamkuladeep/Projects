# 994. Rotting Oranges

**Medium** · Graphs → *BFS shortest path (unweighted / multi-source)*

Cells: 0 empty, 1 fresh orange, 2 rotten. Every minute, rotten oranges rot their 4 neighbours. Return the minutes until no fresh orange remains, or -1 if impossible.

**Example**
```
[[2,1,1],[1,1,0],[0,1,1]] -> 4
[[2,1,1],[0,1,1],[1,0,1]] -> -1
[[0,2]] -> 0
```
