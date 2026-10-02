# Intersection node of two lists

**Easy** · Floyd cycle / middle / intersection — two pointers that swap heads to equalise path lengths

## Goal
Two singly linked lists may merge at some node and share every node after it. Return the first shared node, or `None` if they never meet.
Practise pointer alignment: switching each pointer to the other list's head after its end cancels the length difference.

## Contract
Implement `get_intersection_node(head_a: Optional[ListNode], head_b: Optional[ListNode]) -> Optional[ListNode]`.

- The entry point `intersect(a_prefix, b_prefix, common)` is test glue already written in the file: it builds `A = a_prefix + common` and `B = b_prefix + common` with the `common` nodes shared, calls your function, and returns the position of the node you returned inside `A`.
- So the expected output is `len(a_prefix)` when `common` is non-empty, and `-1` otherwise. Returning a node that is not the intersection gives `-2`.
- Values can repeat between the lists; identity matters, not values. Do not modify the lists.

## Edge cases
- No shared part (`common == []`): return `None`.
- One list is entirely shared (`a_prefix == []`): the head of A is the answer.
- Lists of very different lengths.
- Equal values before the real intersection.

## Examples
`a_prefix = [4, 1], b_prefix = [5, 6, 1], common = [8, 4, 5]` → `2`: the lists meet at the node `8`, position 2 in A (the earlier `1`s are different nodes).

`a_prefix = [2, 6, 4], b_prefix = [1, 5], common = []` → `-1`.

## Constraints
- `0 <= len(a_prefix) + len(b_prefix) + len(common) <= 5000`
- `1 <= node.val <= 9`

## Target complexity
Time O(m + n), space O(1).
