# LRU cache with O(1) get and put

**Medium** · LRU cache — hash map to doubly-linked-list nodes; move to front on use, evict from the tail

## Goal
Implement the classic least-recently-used cache (LeetCode 146) with O(1) `get` and `put`.
Practise wiring a hash map to a doubly linked list with sentinels.

## Contract
`LRUCache(capacity: int)` (`capacity >= 1`).

- `get(key: int) -> int`: the value if `key` is cached (this marks `key` most recently used), else `-1`.
- `put(key: int, value: int) -> None`: insert or overwrite `key` and mark it most recently used. If inserting a **new** key would exceed `capacity`, first evict the least recently used key.

## Edge cases
- `capacity == 1`: every new key evicts the previous one.
- Overwriting an existing key never evicts anything, and refreshes its recency.
- `get` on a missing or already evicted key returns `-1` (and changes nothing).

## Examples
`LRUCache(2)`: `put(1,1)`, `put(2,2)`, `get(1)` → `1` (1 is now most recent). `put(3,3)` evicts key 2, so `get(2)` → `-1`.
`put(4,4)` evicts key 1: `get(1)` → `-1`, `get(3)` → `3`, `get(4)` → `4`.
Output: `[null, null, null, 1, null, -1, null, -1, 3, 4]`.

## Constraints
- `1 <= capacity <= 12`, `0 <= key <= 40`, `0 <= value <= 10^5`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) per op, space O(capacity).
