# Kth largest in a stream

**Easy** · Top-K / Kth element — a size-k min-heap that survives between calls

## Goal
Design a class that is built with `k` and some initial values, then receives values one at a time and reports the `k`-th largest value seen so far after each one.
The twist: the heap is state on the object, so each `add` is O(log k) instead of re-scanning.

## Contract
- `KthLargest(k: int, nums: List[int])` stores `k` and the initial values.
- `add(val: int) -> Optional[int]` adds `val` and returns the `k`-th largest of all values added so far (initial values included).
- When fewer than `k` values have been seen, `add` returns `None`.

## Edge cases
- Empty initial list.
- Fewer than `k` values so far: `None`.
- Duplicates count separately.
- `k = 1` tracks the running maximum.

## Examples
`KthLargest(3, [4, 5, 8, 2])`, then `add(3)` → `4`, `add(5)` → `5`, `add(10)` → `5`, `add(9)` → `8`, `add(4)` → `8`.
Output list: `[null, 4, 5, 5, 8, 8]`.
`KthLargest(2, [])`, `add(1)` → `null` (only one value), `add(2)` → `1`, `add(0)` → `1`.

## Constraints
- At most 2000 ops in total.
- `1 <= k <= 10`, `0 <= len(nums) <= 50`
- `-10^4 <= val, nums[i] <= 10^4`

## Target complexity
Time O(log k) per add, space O(k).
