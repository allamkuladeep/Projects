# LRU cache that reports evictions and can shrink

**Medium** · LRU cache — evictions always leave from the least-recent end, in order

## Goal
Make eviction observable: `put` and `resize` return exactly which keys were evicted, in the order they left.

## Contract
`EvictingLRUCache(capacity: int)` (`capacity >= 1`).

- `get(key: int) -> int`: the value if cached (marks `key` most recent), else `-1`.
- `put(key: int, value: int) -> List[int]`: insert or overwrite `key`, marking it most recent. If a new key would exceed the capacity, the least recently used key is evicted first. Return the evicted keys (`[]` or one key).
- `resize(new_capacity: int) -> List[int]`: set the capacity to `new_capacity` (`>= 1`), evicting least recently used keys until the cache fits. Return them in eviction order.

## Edge cases
- Overwriting a key never evicts (`[]`).
- Growing the capacity evicts nothing.
- Shrinking to 1 keeps only the most recent key.

## Examples
`EvictingLRUCache(3)`: three puts return `[]`. `get(1)` → `1` (order `1, 3, 2`). `put(4,4)` → `[2]`.
`resize(1)` → `[3, 1]`, `get(4)` → `4`, `put(5,5)` → `[4]`, `resize(2)` → `[]`, `put(6,6)` → `[]`.
Output: `[null, [], [], [], 1, [2], [3, 1], 4, [4], [], []]`.

## Constraints
- `1 <= capacity, new_capacity <= 12`, `0 <= key <= 40`, `0 <= value <= 10^5`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) per get/put, O(evicted) per resize; space O(capacity).
