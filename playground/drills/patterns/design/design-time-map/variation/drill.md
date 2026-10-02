# Time-based store with out-of-order sets
**Medium** · Data-structure Design — keep each key's timestamps sorted with insort
## Goal
Same queries as the time-based key-value store, but `set` calls may arrive in any time order.
The twist: appending no longer keeps the timestamps sorted, so insert at the bisect position and
handle an existing timestamp by overwriting.
## Contract
`TimeMapAnyOrder()` creates an empty store.
- `set(key: str, value: str, timestamp: int) -> None`; a repeated `(key, timestamp)` overwrites the old value.
- `get(key: str, timestamp: int) -> str` returns the value with the largest timestamp `<= timestamp` for `key`, or `""`.
## Edge cases
- Unknown key or no timestamp `<= t` returns `""`.
- Overwriting the same timestamp.
## Examples
`ops = ["TimeMapAnyOrder", "set", "set", "get", "get", "get"]`,
`args = [[], ["k", "late", 10], ["k", "early", 2], ["k", 5], ["k", 1], ["k", 10]]`
→ `[null, null, null, "early", "", "late"]`.
## Constraints
- At most 1000 ops per case
- `1 <= timestamp <= 1000`
## Target complexity
Time O(n) set, O(log n) get; space O(n).
