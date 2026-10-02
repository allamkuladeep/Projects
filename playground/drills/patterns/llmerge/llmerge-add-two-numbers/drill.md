# Add two numbers stored as digit lists

**Medium** · Merge / sort linked lists — walk both lists with a carry

## Goal
Two non-negative integers are stored as linked lists of digits, least significant digit first. Return their sum in the same format.
Practise walking two lists of different lengths in lockstep with a dummy-headed output chain and a carry.

## Contract
`add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]`

- Each list is non-empty, every node holds a digit `0..9`, and there are no leading zeros except the number 0 itself (`[0]`).
- The result has no leading zeros either.
- Lists use the wire format `[1, 2, 3]` for `1 -> 2 -> 3`; `[]` is `None`.

## Edge cases
- `0 + 0` returns `[0]`.
- Lists of very different lengths.
- A final carry adds a new most significant digit (`9999 + 99`).

## Examples
`l1 = [2, 4, 3], l2 = [5, 6, 4]` → `[7, 0, 8]`: `342 + 465 = 807`.

`l1 = [9, 9, 9, 9], l2 = [9, 9]` → `[8, 9, 0, 0, 1]`.

## Constraints
- `1 <= len(l1), len(l2)` and `len(l1) + len(l2) <= 5000`
- `0 <= digit <= 9`

## Target complexity
Time O(max(m, n)), space O(1) besides the output.
