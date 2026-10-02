# 207. Course Schedule

**Medium** · Graphs → *Topological Sort (Kahn / DFS colors)*

There are `numCourses` courses labelled 0..n-1 and prerequisite pairs `[a, b]` meaning "take b before a". Return whether it is possible to finish all courses (i.e. the graph is acyclic).

**Example**
```
numCourses=2, prerequisites=[[1,0]] -> True
numCourses=2, prerequisites=[[1,0],[0,1]] -> False
```
*Microsoft (2026): "topological sort variations". Apple 6-mo 62.5% (Course Schedule II at 75%).*
