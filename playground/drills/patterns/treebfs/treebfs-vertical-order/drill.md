# Vertical order traversal

**Hard** · Tree BFS / level order — BFS carrying (row, col), then group and sort by column

## Goal
Return the vertical order of the tree: one list per column from the leftmost column to the rightmost.
Inside a column, nodes are ordered top to bottom; nodes in the same row and column are ordered by value.
Practise carrying coordinates through a BFS and grouping the results.

## Contract
`vertical_traversal(root: Optional[TreeNode]) -> List[List[int]]`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.
- The root is at row 0, column 0. The left child of `(r, c)` is at `(r + 1, c - 1)`, the right child at `(r + 1, c + 1)`.

## Edge cases
- Empty tree returns `[]`.
- Two nodes can share a row and column; the smaller value comes first.

## Examples
`root = [3,9,20,null,null,15,7]` → `[[9],[3,15],[20],[7]]`.
`root = [1,2,3,4,6,5,7]` → `[[4],[2],[1,5,6],[3],[7]]` (5 and 6 share row 2, column 0).

## Constraints
- `0 <= number of nodes <= 3000`
- `0 <= node.val <= 1000`

## Target complexity
Time O(n log n), space O(n).
