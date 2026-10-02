# BST range query: keys in [lo, hi]

**Medium** · Binary search tree — pruned inorder that skips subtrees outside the range

## Goal
Return every key `x` with `lo <= x <= hi`, in ascending order.
The twist: don't visit the whole tree. A subtree can be skipped when the BST order proves it lies entirely outside `[lo, hi]`.

## Contract
`range_query(root: Optional[TreeNode], lo: int, hi: int) -> List[int]`

- `lo <= hi`. The result is sorted ascending.
- Keys are distinct. Trees use the LeetCode level-order wire format.

## Edge cases
- Empty tree returns `[]`.
- Range below all keys, above all keys, or between two adjacent keys returns `[]`.
- Range covering every key returns the full sorted list.
- `lo == hi` returns `[lo]` or `[]`.

## Examples
`root = [10, 5, 15, 3, 7, null, 18], lo = 7, hi = 15` → `[7, 10, 15]`.

`root = [], lo = 0, hi = 5` → `[]`.

## Constraints
- `0 <= number of nodes <= 2000`, keys distinct
- `-10^6 - 5 <= lo <= hi <= 10^6 + 5`

## Target complexity
Time O(h + m) for m reported keys, space O(h).
