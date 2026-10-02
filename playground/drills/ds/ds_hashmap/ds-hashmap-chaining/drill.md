# Hash map with separate chaining

**Easy** · Hash map from scratch — bucket array where colliding keys share a chain

## Goal
Build an integer-keyed hash map without using `dict` or `set`.
Practise separate chaining: a fixed array of buckets, each holding the `[key, value]` pairs whose hash lands there.

## Contract
`ChainingHashMap(capacity: int)` creates `capacity` empty buckets. The bucket count never changes in this drill.

- `put(key: int, value: int) -> None` inserts the pair, or overwrites the value if `key` is already present.
- `get(key: int) -> int` returns the stored value, or `-1` if `key` is absent.
- `remove(key: int) -> bool` deletes `key`; returns `True` if it was present, `False` otherwise.
- `size() -> int` returns the number of stored keys.
- `bucket_lengths() -> List[int]` returns the chain length of every bucket, index `0 .. capacity - 1`.

The bucket of `key` is `key % capacity` (Python modulo, so negative keys map into `0 .. capacity - 1`).

## Edge cases
- `get` / `remove` on a missing key (`-1` / `False`).
- `put` on an existing key overwrites and does not change `size()`.
- Negative keys, and many keys colliding in one bucket (`capacity` can be `1`).
- Removing the same key twice.

## Examples
`ChainingHashMap(4)`, then `put(1, 10)`, `put(5, 50)`, `put(2, 20)`, `get(5)`, `get(9)`, `bucket_lengths()`, `remove(1)`, `remove(1)`, `size()`, `put(5, 55)`, `get(5)`
→ `[null, null, null, null, 50, -1, [0, 2, 1, 0], true, false, 2, null, 55]`.
Keys 1 and 5 both hash to bucket 1, so it holds a chain of two; 2 sits alone in bucket 2.

## Constraints
- `1 <= capacity <= 16`
- `-10^6 <= key <= 10^6`, `0 <= value <= 10^9`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1 + n/capacity) per op, space O(n + capacity).
