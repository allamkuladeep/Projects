# LRU cache from scratch: delete and recency order

**Medium** · LRU cache — your own doubly linked list with sentinels; expose the recency order to check every pointer

## Goal
Build the LRU cache's doubly linked list by hand (no `OrderedDict`) and prove it is wired correctly: `keys()` reports the whole recency order after every kind of operation.

## Contract
`LRUCache(capacity: int)` (`capacity >= 1`).

- `get(key: int) -> int`: the value if cached (marks `key` most recent), else `-1`.
- `put(key: int, value: int) -> None`: insert or overwrite, marking `key` most recent. If a **new** key would exceed `capacity`, first evict the least recently used key.
- `delete(key: int) -> bool`: remove `key`; `True` if it was cached. Deleting is not a use of any other key.
- `keys() -> List[int]`: all cached keys, most recently used first.

## Edge cases
- `keys()` on an empty cache returns `[]`.
- Deleting a missing key returns `False`; deleting frees a slot so the next new key evicts nothing.
- `capacity == 1`, overwriting existing keys, `get` on missing keys (no change to the order).

## Examples
`LRUCache(3)`: `put(1,1)`, `put(2,2)`, `put(3,3)`, `keys()` → `[3, 2, 1]`. `get(1)` → `1`, `keys()` → `[1, 3, 2]`.
`delete(3)` → `true`. `put(4,4)` fits; `put(5,5)` evicts `2`: `keys()` → `[5, 4, 1]`. `delete(3)` → `false`.
Output: `[null, null, null, null, [3, 2, 1], 1, [1, 3, 2], true, null, null, [5, 4, 1], false]`.

## Constraints
- `1 <= capacity <= 10`, `0 <= key <= 32`, `0 <= value <= 10^5`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) per op, O(n) for `keys()`; space O(capacity).
