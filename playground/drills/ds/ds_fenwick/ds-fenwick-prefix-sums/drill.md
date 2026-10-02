# Fenwick tree: point add, prefix sum

**Easy** · Fenwick tree (BIT) — `i += i & -i` to update, `i -= i & -i` to query

## Goal
Implement the two core Fenwick tree loops over an implicit array that starts as all zeros.

## Contract
`FenwickTree(n: int)`: an array `nums` of `n` zeros (0-indexed in the API).

- `add(i: int, delta: int) -> None`: `nums[i] += delta`.
- `prefix_sum(i: int) -> int`: `nums[0] + ... + nums[i]`.

Always `0 <= i < n`.

## Edge cases
- `n == 1`.
- Negative deltas and repeated adds to the same index.
- Prefix queries before any add (`0`).

## Examples
`FenwickTree(6)`; `add(0, 5)`, `add(3, 2)`, `add(5, -1)` give `[5, 0, 0, 2, 0, -1]`.
`prefix_sum(2)` → `5`, `prefix_sum(3)` → `7`, `prefix_sum(5)` → `6`. After `add(3, 4)`, `prefix_sum(4)` → `11`.
Output: `[null, null, null, null, 5, 7, 6, null, 11]`.

## Constraints
- `1 <= n <= 1000`, `-10^4 <= delta <= 10^4`
- At most 600 operations after the constructor.

## Target complexity
Time O(log n) per op, space O(n).
