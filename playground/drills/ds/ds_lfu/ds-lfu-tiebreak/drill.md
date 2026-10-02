# LFU eviction order with LRU tie-break

**Hard** · LFU cache — each frequency bucket is itself an LRU list

## Goal
Make the LFU tie-break visible: `put` reports which key it evicted, and `bucket(f)` lists the keys at count `f` in eviction order.

## Contract
`TieBreakLFU(capacity: int)` (`capacity >= 1`).

- `get(key: int) -> int`: the value if cached (one use), else `-1`.
- `put(key: int, value: int) -> int`: if `key` is cached, overwrite its value, count one use and return `-1`. Otherwise, if full, evict the key with the lowest count (ties: least recently used) and return it; if not full return `-1`. The new key starts at count 1.
- `bucket(f: int) -> List[int]`: the cached keys whose count is exactly `f`, from least recently used to most recently used. `[]` if none. Not a use.

A key's recency inside a bucket is the moment it reached that count.

## Edge cases
- `bucket` of an empty or unseen frequency returns `[]`.
- Overwriting a key returns `-1` and moves it to the next bucket.
- `capacity == 1`.

## Examples
`TieBreakLFU(3)`: three puts return `-1`; `bucket(1)` → `[1, 2, 3]`. `get(1)` → `1`: `bucket(1)` → `[2, 3]`, `bucket(2)` → `[1]`.
`get(2)` → `2`: `bucket(2)` → `[1, 2]`. `put(4,4)` → `3` (the only count-1 key). `put(5,5)` → `4`. `get(1)` → `1` (count 3). `put(6,6)` → `5`.
`bucket(1)` → `[6]`, `bucket(2)` → `[2]`, `bucket(3)` → `[1]`.
Output: `[null, -1, -1, -1, [1, 2, 3], 1, [2, 3], [1], 2, [1, 2], 3, 4, 1, 5, [6], [2], [1]]`.

## Constraints
- `1 <= capacity <= 10`, `0 <= key <= 31`, `0 <= value <= 10^5`, `1 <= f <= 8`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) per get/put, O(k) per bucket call; space O(capacity).
