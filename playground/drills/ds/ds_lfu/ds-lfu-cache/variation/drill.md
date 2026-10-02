# LFU cache with delete

**Hard** · LFU cache — removing a key from its frequency bucket without breaking the min-freq pointer

## Goal
Add explicit deletion to the LFU cache.

## Contract
`DeletableLFUCache(capacity: int)` (`capacity >= 1`).

- `get(key: int) -> int` and `put(key: int, value: int) -> None` behave exactly like LeetCode 460: evict the lowest use count when full, ties broken by least recent use; a new key starts at count 1.
- `delete(key: int) -> bool`: remove `key` entirely; `True` if it was cached. Deleting is not a use of any key.

## Edge cases
- Deleting a missing key returns `False`.
- Deleting frees a slot: the next new key evicts nothing.
- A deleted key that is put again starts over at count 1.

## Examples
`DeletableLFUCache(2)`: `put(1,1)`, `put(2,2)`, `get(2)` → `2`, `delete(1)` → `true`. `put(3,3)` fits without eviction. `put(4,4)` evicts key 3 (count 1, versus key 2 at count 2).
`get(3)` → `-1`, `get(2)` → `2`, `delete(5)` → `false`, `get(4)` → `4`.
Output: `[null, null, null, 2, true, null, null, -1, 2, false, 4]`.

## Constraints
- `1 <= capacity <= 10`, `0 <= key <= 31`, `0 <= value <= 10^5`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) per op, space O(capacity).
