# 297. Serialize and Deserialize Binary Tree

**Hard** · Trees → *Construct / serialize tree*

Design `serialize(root) -> str` and `deserialize(data) -> root` for a binary tree so that `deserialize(serialize(root))` reproduces the tree. Any format.

The harness calls `serialize` with a tree built from the given list, then `deserialize` on the result, and compares the rebuilt tree.

**Example**
```
[1,2,3,null,null,4,5] -> (any string) -> [1,2,3,null,null,4,5]
```
