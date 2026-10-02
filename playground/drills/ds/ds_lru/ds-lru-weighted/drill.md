# Weighted LRU cache (evict until it fits)

**Medium** · LRU cache — recency list plus a running weight total; evict from the LRU end in a loop

## Goal
Generalise LRU eviction from "one key out per new key" to a total-weight budget, the way byte-sized caches work.

## Contract
`WeightedLRUCache(capacity: int)`: `capacity` is the maximum total weight.

- `put(key: int, value: int, weight: int) -> None`: insert `key`, or overwrite both its value and its weight; either way `key` becomes most recently used. Then, while the total weight exceeds `capacity`, evict the least recently used key.
- `get(key: int) -> int`: the value if cached (marks `key` most recent), else `-1`.
- `total_weight() -> int`: sum of the weights of cached keys.
- `size() -> int`: number of cached keys.

Every `weight` satisfies `1 <= weight <= capacity`, so the key just put is never evicted by its own `put`.

## Edge cases
- One `put` evicting several keys, or none.
- Overwriting a key with a larger weight can evict other keys; with a smaller weight it evicts nothing.
- A key whose weight equals `capacity` evicts everything else.
- `get` on a missing key returns `-1` and changes nothing.

## Examples
`WeightedLRUCache(5)`: `put(1,10,2)`, `put(2,20,2)`, `put(3,30,1)` fill the budget exactly. `get(1)` → `10`, so the order is `1, 3, 2` (most recent first).
`put(4,40,3)` raises the total to 8: evict `2` (total 6), then `3` (total 5). `get(2)` → `-1`, `get(3)` → `-1`, `total_weight()` → `5`, `size()` → `2`.
`put(1,11,4)` makes the total 7, so `4` is evicted: `get(4)` → `-1`, `get(1)` → `11`.
Output: `[null, null, null, null, 10, null, -1, -1, 5, 2, null, -1, 11]`.

## Constraints
- `1 <= capacity <= 50`, `1 <= weight <= capacity`
- `0 <= key <= 40`, `0 <= value <= 10^5`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) amortised per op, space O(n).
