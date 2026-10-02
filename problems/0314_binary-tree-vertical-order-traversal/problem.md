# 314. Binary Tree Vertical Order Traversal

**Medium** · Trees → *Tree BFS / level order*

Return the vertical order traversal: group nodes by column (root at column 0, left child col-1, right child col+1), columns left to right, and within a column **top to bottom, left to right** (BFS order - NOT sorted by value).

**Example**
```
[3,9,20,null,null,15,7] -> [[9],[3,15],[20],[7]]
[3,9,8,4,0,1,7] -> [[4],[9],[3,0,1],[8],[7]]
```
*Meta 6-month frequency 75%.*
