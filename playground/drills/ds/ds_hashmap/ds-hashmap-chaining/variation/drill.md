# Hash set with separate chaining

**Easy** · Hash map from scratch — the same bucket array, storing keys only

## Goal
Build an integer hash set without `dict` or `set`, using a fixed array of chains.

## Contract
`ChainingHashSet(capacity: int)` creates `capacity` empty buckets; key `k` lives in bucket `k % capacity`.

- `add(key: int) -> None` inserts `key` (no effect if already present).
- `remove(key: int) -> bool` deletes `key`; `True` if it was present.
- `contains(key: int) -> bool`
- `size() -> int` returns the number of distinct keys.

## Edge cases
- Adding a key that is already present.
- Removing a missing key returns `False`.
- Negative keys and a single bucket (`capacity == 1`).

## Examples
`ChainingHashSet(2)`, `add(1)`, `add(3)`, `add(1)`, `contains(3)`, `contains(2)`, `remove(1)`, `contains(1)`, `size()`
→ `[null, null, null, null, true, false, true, false, 1]`.

## Constraints
- `1 <= capacity <= 16`, `-10^6 <= key <= 10^6`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1 + n/capacity) per op, space O(n + capacity).
