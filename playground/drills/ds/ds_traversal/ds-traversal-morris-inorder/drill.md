# Morris inorder traversal in O(1) space

**Hard** · Binary tree traversals — temporary right-pointer threads replace the stack

## Goal
Return the inorder value sequence using O(1) extra space: no recursion, no stack, no queue.
Practise Morris threading: link each node's inorder predecessor back to it, use the link to climb back up, then remove it.

## Contract
`morris_inorder(root: Optional[TreeNode]) -> List[int]`

- The checked output is `[inorder_values, tree_after_the_call]`. The tree must be restored exactly: every thread you add has to be removed before you return.
- A thread left behind makes the tree cyclic, which shows up as "tree has a cycle or shared node".
- Trees use the LeetCode level-order wire format with `null` for missing children.

## Edge cases
- Empty tree returns `[]` (and the tree stays `[]`).
- Single node.
- Left-skewed chains (every node needs a thread) and right-skewed chains (no threads at all).
- Duplicate values: compare nodes with `is`, never by value.

## Examples
`root = [1, null, 2, 3]` → `[[1, 3, 2], [1, null, 2, 3]]`: inorder is `1, 3, 2` and the tree comes back unchanged.

`root = []` → `[[], []]`.

`root = [4, 2, 6, 1, 3, 5, 7]` → `[[1, 2, 3, 4, 5, 6, 7], [4, 2, 6, 1, 3, 5, 7]]`.

## Constraints
- `0 <= number of nodes <= 1200`
- `-1000 <= node.val <= 1000`

## Target complexity
Time O(n), space O(1).
