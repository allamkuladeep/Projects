# Iterative postorder with one stack

**Medium** · Binary tree traversals — peek before popping; a `last` pointer tells you the right subtree is done

## Goal
Return the postorder (left, right, node) value sequence without recursion, using a single stack.
Practise the one-stack postorder template: a node is emitted only after its right subtree is finished, which you detect by comparing its right child with the last node you emitted.

## Contract
`postorder_iterative(root: Optional[TreeNode]) -> List[int]`

- Trees use the LeetCode level-order wire format with `null` for missing children.
- The two-stack trick (reverse of a modified preorder) also produces the right answer, but the one-stack version is the one worth knowing.

## Edge cases
- Empty tree returns `[]`.
- Single node.
- Skewed trees up to 1500 deep.
- Nodes with only a right child (the `last` check matters most here).

## Examples
`root = [1, null, 2, 3]` → `[3, 2, 1]`.

`root = []` → `[]`.

`root = [4, 2, 6, 1, 3, 5, 7]` → `[1, 3, 2, 5, 7, 6, 4]`.

## Constraints
- `0 <= number of nodes <= 1500`
- `-1000 <= node.val <= 1000`

## Target complexity
Time O(n), space O(h).
