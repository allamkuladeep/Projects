# Binary tree cameras

**Hard** · Tree DP / rerooting — three states per subtree combined bottom-up

## Goal
A camera on a node watches the node, its parent and its children. Return the minimum number of cameras so that every node is watched.
Practise multi-state tree DP: each subtree reports the cheapest cost for each state of its root.

## Contract
`min_camera_cover(root: Optional[TreeNode]) -> int`

- Tree input uses LeetCode level order with `null` for missing children; node values are all `0` and carry no meaning.

## Edge cases
- A single node needs `1` camera.
- A path of length 3 needs `1` camera (in the middle).
- Deep, path-shaped trees.

## Examples
`root = [0, 0, null, 0, 0]` → `1` (a camera on the root's left child watches all four nodes).

`root = [0, 0, null, 0, null, 0, null, null, 0]` → `2`.

## Constraints
- `1 <= number of nodes <= 2000`
- `node.val == 0`

## Target complexity
Time O(n), space O(h).
