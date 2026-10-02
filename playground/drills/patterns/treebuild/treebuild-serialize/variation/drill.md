# Deserialize a tree from null markers

**Medium** · Construct / serialize tree — consume preorder tokens with one shared cursor

## Goal
Decode the string produced by the main drill back into a tree.
Each recursive call consumes exactly the tokens of its subtree, so one shared iterator is enough.

## Contract
`deserialize(data: str) -> Optional[TreeNode]`
- `data` is preorder tokens separated by `,`; `#` is a null child. `"#"` is the empty tree.
- The result is compared in level order: Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree.

## Edge cases
- `"#"` returns `None` (`[]`).
- Negative numbers such as `-12`.

## Examples
`data = "1,2,#,#,3,4,#,#,5,#,#"` → `[1,2,3,null,null,4,5]`.
`data = "#"` → `[]`.

## Constraints
- `0 <= number of nodes <= 3000`
- `-1000 <= node.val <= 1000`

## Target complexity
Time O(n), space O(n).
