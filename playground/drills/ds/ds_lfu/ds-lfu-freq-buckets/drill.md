# LFU frequency buckets and the min-freq pointer

**Medium** · LFU cache — frequency → keys buckets; the min-freq pointer moves by +1 or resets to 1

## Goal
Implement the LFU cache and expose its bookkeeping: each key's use count and the current minimum count, so the bucket moves are checked directly.

## Contract
`LFUCache(capacity: int)` (`capacity >= 1`).

- `get(key: int) -> int` and `put(key: int, value: int) -> None`: LeetCode 460 semantics. A `get` hit or a `put` on an existing key is one use. When full, a new key evicts the key with the lowest count, ties broken by least recent use. New keys start at count 1.
- `freq(key: int) -> int`: the use count of `key`, or `0` if it is not cached.
- `min_freq() -> int`: the smallest use count among cached keys, or `0` if the cache is empty.

`freq` and `min_freq` are not uses.

## Edge cases
- `min_freq()` on an empty cache returns `0`; `freq` of a missing or evicted key returns `0`.
- A `put` that overwrites an existing key increments its count.
- `capacity == 1`.

## Examples
`LFUCache(3)`: `put(1,1)`, `put(2,2)`, `get(1)` twice → `1, 1`. `freq(1)` → `3`, `freq(2)` → `1`, `min_freq()` → `1`.
`get(2)` → `2` empties bucket 1, so `min_freq()` → `2`. `freq(9)` → `0`. `put(3,3)` → `min_freq()` → `1`.
`put(4,4)` evicts key 3 (the only key at count 1): `freq(3)` → `0`, `min_freq()` → `1`.
Output: `[null, null, null, 1, 1, 3, 1, 1, 2, 2, 0, null, 1, null, 0, 1]`.

## Constraints
- `1 <= capacity <= 10`, `0 <= key <= 31`, `0 <= value <= 10^5`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) per op, space O(capacity).
