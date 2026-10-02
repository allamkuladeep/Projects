# LFU cache with O(1) get and put

**Hard** · LFU cache — key → (value, freq), freq → keys in recency order, and a min-freq pointer

## Goal
Implement the least-frequently-used cache (LeetCode 460) with O(1) `get` and `put`, breaking frequency ties by least recent use.

## Contract
`LFUCache(capacity: int)` (`capacity >= 1`).

- `get(key: int) -> int`: the value if cached, else `-1`. A hit counts as one use of `key`.
- `put(key: int, value: int) -> None`: if `key` is cached, overwrite its value and count one use. Otherwise, if the cache is full, evict the key with the **lowest use count**; among keys tied on that count, evict the **least recently used** one. Then insert `key` with a use count of 1.

## Edge cases
- `capacity == 1`.
- Ties on frequency (the least recently used key among them goes).
- A new key (count 1) is the next eviction candidate even if older keys have been used more.
- `get` on a missing key returns `-1` and changes nothing.

## Examples
`LFUCache(2)`: `put(1,1)`, `put(2,2)`, `get(1)` → `1` (key 1 count 2). `put(3,3)` evicts key 2 (count 1): `get(2)` → `-1`, `get(3)` → `3` (count 2).
`put(4,4)`: keys 1 and 3 both have count 2, and key 1 was used less recently, so it is evicted. `get(1)` → `-1`, `get(3)` → `3`, `get(4)` → `4`.
Output: `[null, null, null, 1, null, -1, 3, null, -1, 3, 4]`.

## Constraints
- `1 <= capacity <= 10`, `0 <= key <= 31`, `0 <= value <= 10^5`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) per op, space O(capacity).
