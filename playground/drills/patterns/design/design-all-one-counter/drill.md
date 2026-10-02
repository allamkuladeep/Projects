# All O(1) key counter
**Hard** · Data-structure Design — doubly linked list of count buckets + key-to-bucket map
## Goal
Maintain string counters supporting increment, decrement, and "a key with the maximum / minimum
count", every operation in O(1). Practise linked buckets keyed by count, the structure behind LFU-style
designs.
## Contract
`AllOne()` creates an empty counter.
- `inc(key: str) -> None` adds 1 to `key`'s count (a new key starts at 1).
- `dec(key: str) -> None` subtracts 1; a key reaching 0 is removed. The tests only call `dec` on keys that are present.
- `get_max_key() -> str` returns any key with the maximum count, or `""` if there are no keys.
- `get_min_key() -> str` returns any key with the minimum count, or `""` if there are no keys.
## Edge cases
- Both getters return `""` on an empty counter.
- Ties: any key with the extreme count is accepted.
- A key decremented to 0 must disappear from the min/max answers.
## Examples
`ops = ["AllOne", "inc", "inc", "get_max_key", "get_min_key", "inc", "get_max_key", "get_min_key"]`,
`args = [[], ["hello"], ["hello"], [], [], ["leet"], [], []]`
→ `[null, null, null, "hello", "hello", null, "hello", "leet"]`.
## Constraints
- At most 1000 ops per case; keys are short lowercase strings
## Target complexity
Time O(1) per op, space O(n).
