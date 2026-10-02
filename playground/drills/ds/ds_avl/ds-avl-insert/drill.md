# AVL insert with rebalancing

**Hard** · AVL tree — store heights, rebalance on the way up with single or double rotations

## Goal
Implement an AVL tree of distinct integer keys: BST insertion that keeps every node's balance factor in `{-1, 0, 1}`.
Practise the four rebalancing cases (LL, RR, LR, RL), height maintenance after rotations, and returning the new subtree root up the recursion.

## Contract
```python
class AVLTree:
    def __init__(self) -> None
    def insert(self, key: int) -> None      # duplicates are ignored
    def contains(self, key: int) -> bool
    def height(self) -> int                 # empty tree 0, single node 1
    def tree(self) -> Optional[TreeNode]    # the root (None when empty), checked in level order
```

- Standard AVL insertion: after inserting, walk back up and rebalance the first node whose `|h(left) - h(right)| > 1`. The resulting shape is unique, and `tree()` is compared exactly in LeetCode level order.
- Nodes may be `TreeNode` with an extra `height` attribute, or your own class with `val`, `left` and `right`.

## Edge cases
- Increasing or decreasing key sequences (a plain BST would become a chain).
- Zig-zag sequences that need double rotations.
- Duplicate inserts (no change).
- `height`, `contains`, `tree` on an empty tree.

## Examples
Insert 1, 2, 3 → the right-right case rotates left at 1: `tree()` → `[2,1,3]`, `height()` → `2`.

Insert 3, 1, 2 → the left-right case: `tree()` → `[2,1,3]`. Then insert 5 and 4 → the right-left case at 3: `tree()` → `[2,1,4,null,null,3,5]`, `height()` → `3`.

## Constraints
- `1 <= len(ops) <= 500`
- `-10^6 <= key <= 10^6`

## Target complexity
Time O(log n) per insert/contains, O(1) height (O(n) for `tree`); space O(n).
