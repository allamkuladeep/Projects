# BST to greater-sum tree

**Medium** · BST properties & inorder — reverse inorder with a running sum

## Goal
Replace every node's value with itself plus the sum of all values greater than it.
Practise reverse inorder: visiting right subtree first produces values from largest to smallest.

## Contract
`convert_bst(root: Optional[TreeNode]) -> None`
- Modify values in place; the return value is ignored. The tree is compared afterwards in level order.
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree. Values are distinct.

## Edge cases
- Empty tree stays `[]`.
- The largest node keeps its value.
- Negative values make some sums smaller than the original value.

## Examples
`root = [4,1,6,0,2,5,7,null,null,null,3,null,null,null,8]` → `[30,36,21,36,35,26,15,null,null,null,33,null,null,null,8]`.
`root = [0,null,1]` → `[1,null,1]`.

## Constraints
- `0 <= number of nodes <= 3000`
- `-10^4 <= node.val <= 10^4`, distinct

## Target complexity
Time O(n), space O(h).
