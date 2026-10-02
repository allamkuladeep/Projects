# BST strict predecessor and successor

**Medium** · Binary search tree — floor/ceil descent where an equal key does not count

## Goal
For each query `q`, return `[predecessor, successor]`: the largest key strictly `< q` and the smallest key strictly `> q`.
The twist: `q` may itself be in the tree, and then it is neither its own predecessor nor its own successor. Keep walking past it.

## Contract
`pred_succ(root: Optional[TreeNode], queries: List[int]) -> List[List[Optional[int]]]`

- One `[predecessor, successor]` pair per query, in query order; `None` when no key qualifies.
- Keys are distinct. Trees use the LeetCode level-order wire format.

## Edge cases
- Empty tree.
- `q` is the minimum key (predecessor `None`) or the maximum key (successor `None`).
- `q` is present and has two children (the answers are inside its subtrees).
- `q` is absent (between keys, below all, above all).

## Examples
`root = [8, 4, 12, 2, 6, 10, 14], queries = [8, 5, 2, 14]` → `[[6, 10], [4, 6], [None, 4], [12, None]]`.

`root = [5], queries = [5, 9]` → `[[None, None], [5, None]]`.

## Constraints
- `0 <= number of nodes <= 1000`, keys distinct
- `1 <= len(queries) <= max(1, number of nodes)`
- `-10^6 - 5 <= q, node.val <= 10^6 + 5`

## Target complexity
Time O(q * h), space O(1) besides the output.
