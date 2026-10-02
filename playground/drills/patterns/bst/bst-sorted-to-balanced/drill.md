# Sorted array to height-balanced BST

**Easy** · BST properties & inorder — divide at the middle so both halves differ by at most one

## Goal
Turn a strictly increasing list into a height-balanced binary search tree.
Practise using the BST property constructively: the inorder of the result must be exactly `nums`.

## Contract
`sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]`
- `nums` is strictly increasing. Return the root of any height-balanced BST whose inorder traversal is `nums`.
- The result is read in level order: Trees use LeetCode level order with `null` for missing children (`[1,null,2]`); `[]` is the empty tree. Any valid answer is accepted.

## Edge cases
- Empty list returns `None` (`[]`).
- Even lengths have two valid middles; either is fine.

## Examples
`nums = [-10,-3,0,5,9]` → `[0,-3,9,-10,null,5]` (`[0,-10,5,null,-3,null,9]` is also accepted).
`nums = []` → `[]`.

## Constraints
- `0 <= len(nums) <= 5000`
- `-10^4 <= nums[i] <= 10^4`, strictly increasing

## Target complexity
Time O(n), space O(log n).
