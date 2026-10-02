# BST insert, search, min and max

**Easy** · Binary search tree — walk left or right by key; insert where the walk falls off

## Goal
Implement an unbalanced binary search tree of distinct integer keys on `TreeNode`.
Practise the bounded descent every BST operation is built on: compare, go left or right, stop at the key or at an empty slot.

## Contract
```python
class BST:
    def __init__(self) -> None
    def insert(self, key: int) -> bool      # False (and no change) if key is already present
    def search(self, key: int) -> bool
    def min_key(self) -> Optional[int]      # None when empty
    def max_key(self) -> Optional[int]      # None when empty
    def tree(self) -> Optional[TreeNode]    # the root, checked in level order
```

- Plain BST insertion with no rebalancing: the shape is fully determined by the insertion order, and `tree()` is compared in the LeetCode level-order wire format (`[5, 3, 8]`, `null` for a missing child).
- Build the tree from `core.structures.TreeNode` (or any node with `val`, `left`, `right`).

## Edge cases
- `min_key` / `max_key` / `search` / `tree` on an empty tree (`tree()` returns `None`, shown as `null`).
- Duplicate inserts return `False`.
- Keys inserted in increasing or decreasing order make a chain (depth up to the number of inserts).
- Negative keys.

## Examples
`ops = ["BST","insert","insert","insert","insert","search","search","min_key","max_key","tree"]`,
`args = [[],[5],[3],[8],[3],[8],[4],[],[],[]]` → `[null,true,true,true,false,true,false,3,8,[5,3,8]]`.
The second `insert(3)` is a duplicate; `search(4)` falls off below 3.

Inserting 1, 2, 3 builds a right chain: `tree()` → `[1,null,2,null,3]`.

## Constraints
- `1 <= len(ops) <= 500`
- `-10^6 <= key <= 10^6`

## Target complexity
Time O(h) per operation (O(n) for `tree`), space O(n).
