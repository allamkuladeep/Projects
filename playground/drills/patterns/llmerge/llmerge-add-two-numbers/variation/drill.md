# Add two numbers, most significant digit first

**Medium** · Merge / sort linked lists — stacks to reverse the walk, head insertion for the result

## Goal
Same addition, but both lists store the most significant digit first. Return the sum in the same order, without reversing the input lists.
The twist: addition must start at the tail, so read the digits into stacks and build the result from the back by inserting at the head.

## Contract
`add_two_numbers_forward(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]`

- Each list is non-empty, digits `0..9`, no leading zeros except `[0]`.
- Do not modify the input lists.
- Lists use the wire format `[1, 2, 3]` for `1 -> 2 -> 3`; `[]` is `None`.

## Edge cases
- `0 + 0` returns `[0]`.
- A carry out of the most significant digit (`99 + 1` → `[1, 0, 0]`).
- Lists of very different lengths.

## Examples
`l1 = [7, 2, 4, 3], l2 = [5, 6, 4]` → `[7, 8, 0, 7]`: `7243 + 564 = 7807`.

`l1 = [9, 9], l2 = [1]` → `[1, 0, 0]`.

## Constraints
- `1 <= len(l1), len(l2)` and `len(l1) + len(l2) <= 5000`
- `0 <= digit <= 9`

## Target complexity
Time O(m + n), space O(m + n).
