# Trim a BST to [low, high]

**Medium** · BST properties & inorder — prune whole subtrees using the BST ordering

## Goal
Remove every node whose value is outside `[low, high]`, keeping the relative structure of the remaining nodes.
The BST property tells you which entire subtree to discard at each step.

## Contract
`trim_bst(root: Optional[TreeNode], low: int, high: int) -> Optional[TreeNode]`
- Return the root of the trimmed tree. Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.
- Values are distinct; `low <= high`.

## Edge cases
- Every node is out of range: return `None` (`[]`).
- The root itself is trimmed, so the new root is a descendant.

## Examples
`root = [1,0,2], low = 1, high = 2` → `[1,null,2]`.
`root = [3,0,4,null,2,null,null,1], low = 1, high = 3` → `[3,2,null,1]`.

## Constraints
- `0 <= number of nodes <= 3000`
- `-10^4 <= node.val, low, high <= 10^4`

## Target complexity
Time O(n), space O(h).
