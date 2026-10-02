# Growable hash map with load-factor rehash

**Medium** · Hash map from scratch — double the bucket array and rehash every key when the load factor passes 3/4

## Goal
Extend a chaining hash map so it grows. Practise the resize step: allocate a bigger bucket array and re-insert every pair with the new modulus.

## Contract
`ResizingHashMap()` starts with `capacity() == 8` empty buckets. Key `k` lives in bucket `k % capacity`.

- `put(key: int, value: int) -> None`: overwrite an existing key, or insert a new one. **After inserting a new key**, if `4 * size() > 3 * capacity()`, double the capacity and rehash all pairs.
- `get(key: int) -> int`: the value, or `-1` if absent.
- `remove(key: int) -> bool`: delete `key`; `True` if it was present. Never shrinks.
- `size() -> int`, `capacity() -> int`
- `chain_length(key: int) -> int`: number of pairs currently in the bucket `key` maps to (`key` need not be present).

No `dict` or `set`.

## Edge cases
- Overwrites and removals never resize.
- Several doublings in one test (8 → 16 → 32 → ...).
- `get` / `remove` on a missing key; negative keys.

## Examples
Insert keys `0, 8, 16, 1, 2, 3` into a fresh map: 6 keys, `4*6 = 24` is not `> 24`, so `capacity()` is `8` and bucket 0 holds `0, 8, 16` (`chain_length(0)` → `3`).
`put(4, 7)` makes `4*7 = 28 > 24`: the table doubles to 16. Now `0` and `16` share bucket 0 (`2`) and `8` is alone in bucket 8 (`1`).
Output: `[null, null, null, null, null, null, null, 8, 3, null, 16, 2, 1, 3, 7]`.

## Constraints
- `-10^6 <= key <= 10^6`, `0 <= value <= 10^9`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) amortised per op, space O(n).
