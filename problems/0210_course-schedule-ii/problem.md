# 210. Course Schedule II

**Medium** · Graphs → *Topological Sort (Kahn / DFS colors)*

Same setup as Course Schedule; return **any** valid order to take all courses, or `[]` if impossible.

**Example**
```
numCourses=4, prerequisites=[[1,0],[2,0],[3,1],[3,2]] -> [0,1,2,3] or [0,2,1,3]
```
The checker validates any topological order.
