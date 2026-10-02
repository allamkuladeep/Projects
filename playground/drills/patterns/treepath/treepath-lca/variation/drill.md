# Distance between two nodes

**Medium** · Root-to-leaf paths & LCA — LCA first, then add the two depths below it

## Goal
Return the number of edges on the path between the nodes with values `p` and `q`.
The path between two tree nodes always goes through their LCA, so reuse the LCA template and add depths.

## Contract
`node_distance(root: TreeNode, p: int, q: int) -> int`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.
- All values are distinct; `p != q` and both are in the tree.

## Edge cases
- Parent and child are at distance `1`.
- The deepest two leaves may be far apart; the path still goes through one LCA.

## Examples
`root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 0` → `3` (`5 → 3 → 1 → 0`).
`root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 7` → `2`.

## Constraints
- `2 <= number of nodes <= 3000`
- `0 <= node.val <= 30000`, all distinct

## Target complexity
Time O(n), space O(n).
