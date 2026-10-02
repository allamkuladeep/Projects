# Running median with two heaps

**Hard** · Two Heaps / running median — max-heap low half, min-heap high half

## Goal
Design a structure that accepts numbers one at a time and reports the median of everything added so far.
Practise the two-heap balance: the low half lives in a max-heap, the high half in a min-heap, and their tops straddle the median.

## Contract
- `MedianFinder()` starts empty.
- `add_num(num: int) -> None` adds a value.
- `find_median() -> Optional[float]` returns the median: the middle value for an odd count, the mean of the two middle values for an even count. On an empty structure it returns `None`.
- Use `heapq` (negate values for the max-heap).

## Edge cases
- `find_median()` before any `add_num` returns `None`.
- One value: the median is that value.
- Duplicates and negative values.
- Values arriving in sorted or reverse-sorted order.

## Examples
`add_num(1), add_num(2), find_median() -> 1.5, add_num(3), find_median() -> 2.0`.
Output list: `[null, null, null, 1.5, null, 2.0]`.
`find_median()` on a new object → `null`; after `add_num(-5)` it is `-5.0`.

## Constraints
- At most 2000 ops.
- `-10^5 <= num <= 10^5`

## Target complexity
Time O(log n) per add and O(1) per median, space O(n).
