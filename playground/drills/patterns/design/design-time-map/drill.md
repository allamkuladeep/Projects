# Time-based key-value store
**Medium** · Data-structure Design — per-key sorted timestamps + binary search
## Goal
Store values with timestamps and answer "what was the value of `key` at time `t`?". Practise a
hash map of sorted lists searched with `bisect`.
## Contract
`TimeMap()` creates an empty store.
- `set(key: str, value: str, timestamp: int) -> None` records `value` for `key` at `timestamp`.
- `get(key: str, timestamp: int) -> str` returns the value from the `set` on `key` with the largest timestamp `<= timestamp`, or `""` if there is none (unknown key, or every set is later).
- Timestamps passed to `set` are strictly increasing across all calls.
## Edge cases
- `get` on an unknown key returns `""`.
- `get` earlier than the first `set` of that key returns `""`.
- `get` exactly at a set timestamp returns that value.
## Examples
`ops = ["TimeMap", "set", "get", "get", "set", "get", "get"]`,
`args = [[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]]`
→ `[null, null, "bar", "bar", null, "bar2", "bar2"]`.
At time 3 the latest set of `foo` is `"bar"` (time 1).
## Constraints
- At most 1000 ops per case; keys and values are short lowercase strings
- `1 <= timestamp <= 10^7`
## Target complexity
Time O(1) set, O(log n) get; space O(n).
