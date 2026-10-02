# Palindrome linked list

**Easy** · Singly linked list — middle + reverse second half + compare

## Goal
Decide whether the values read the same forwards and backwards, using O(1) extra space. The twist on the middle drill: once `slow` reaches the middle, reverse the second half in place and compare it against the first half.

## Contract
`is_palindrome(head: Optional[ListNode]) -> bool`
- Return `True` or `False`. You may rewire the nodes (the input is not checked afterwards).

## Edge cases
- Empty list and a single node are palindromes (`True`).
- Odd and even lengths both occur.
- Lists that differ only in the middle pair, e.g. `[1,2,3,1]`, are not palindromes.

## Examples
`head = [1,2,2,1]` → `true`.
`head = [1,2]` → `false`.

## Constraints
- `0 <= number of nodes <= 5000`
- `0 <= node.val <= 9`

## Target complexity
Time O(n), space O(1).
