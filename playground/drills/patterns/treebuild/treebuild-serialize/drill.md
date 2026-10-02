# Serialize a tree with null markers

**Medium** · Construct / serialize tree — preorder with a marker for every null child

## Goal
Encode a binary tree as a string: preorder values joined by commas, with `#` for each null child.
The null markers make the encoding unambiguous; the Variation decodes it.

## Contract
`serialize(root: Optional[TreeNode]) -> str`
- Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.
- Output format: preorder tokens separated by `,` with no spaces; a value is written with `str(val)`, a null child as `#`.
- The empty tree is `"#"`.

## Edge cases
- Empty tree returns `"#"`.
- A single node `[5]` returns `"5,#,#"`.
- Negative values keep their minus sign.

## Examples
`root = [1,2,3,null,null,4,5]` → `"1,2,#,#,3,4,#,#,5,#,#"`.
`root = []` → `"#"`.

## Constraints
- `0 <= number of nodes <= 3000`
- `-1000 <= node.val <= 1000`

## Target complexity
Time O(n), space O(n).
