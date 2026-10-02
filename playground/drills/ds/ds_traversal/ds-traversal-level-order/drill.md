# Level-order traversal grouped by level

**Easy** · Binary tree traversals — queue-based BFS, one level per outer iteration

## Goal
Return the node values level by level, left to right, as a list of lists.
Practise the BFS level template: snapshot the queue length, drain exactly that many nodes, enqueue their children.

## Contract
`level_order(root: Optional[TreeNode]) -> List[List[int]]`

- Trees use the LeetCode level-order wire format with `null` for missing children.
- Use `collections.deque` (popping from the front of a list is O(n)).

## Edge cases
- Empty tree returns `[]`.
- Single node returns `[[val]]`.
- Skewed trees: one value per level, up to 2000 levels.
- Complete trees with a very wide last level.

## Examples
`root = [3, 9, 20, null, null, 15, 7]` → `[[3], [9, 20], [15, 7]]`.

`root = []` → `[]`.

`root = [1, 2, null, 3, null, 4]` → `[[1], [2], [3], [4]]` (a left chain).

## Constraints
- `0 <= number of nodes <= 2000`
- `-1000 <= node.val <= 1000`

## Target complexity
Time O(n), space O(w) for the widest level.
