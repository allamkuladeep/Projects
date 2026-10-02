# Rotate a list to the right by k

**Medium** · Linked List manipulation — length + tail, close the ring, cut at n - k

## Goal
Rotate the list to the right by `k` places: the last `k` nodes move to the front, in order.
Practise length-based pointer arithmetic on a list and the "make it a ring, then cut" trick.

## Contract
`rotate_right(head: Optional[ListNode], k: int) -> Optional[ListNode]`

- `k >= 0` and may be much larger than the length.
- Lists use the wire format `[1, 2, 3]` for `1 -> 2 -> 3`; `[]` is `None`.

## Edge cases
- Empty list returns `[]` for any `k`.
- `k == 0` or `k` a multiple of the length: unchanged.
- `k` far larger than the length (`k = 2 * 10^9`).

## Examples
`head = [1, 2, 3, 4, 5], k = 2` → `[4, 5, 1, 2, 3]`.

`head = [0, 1, 2], k = 4` → `[2, 0, 1]` (4 % 3 == 1).

## Constraints
- `0 <= length <= 5000`
- `0 <= k <= 2 * 10^9`
- `-100 <= node.val <= 100`

## Target complexity
Time O(n), space O(1).
