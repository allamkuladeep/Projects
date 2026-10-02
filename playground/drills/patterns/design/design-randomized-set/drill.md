# Randomized set with O(1) insert, remove, get_random
**Medium** · Data-structure Design — array + index map, swap-with-last removal
## Goal
Implement a set of integers supporting insert, remove and uniform random choice, each in O(1)
average time. Practise pairing a dense list with a value-to-index map.
## Contract
`RandomizedSet(rng: random.Random)` creates an empty set. `rng` is a seeded `random.Random`; store it and use it for every random choice (do not use the global `random` module).
- `insert(val: int) -> bool` adds `val`; returns `True` if it was absent, `False` otherwise.
- `remove(val: int) -> bool` removes `val`; returns `True` if it was present, `False` otherwise.
- `get_random() -> int` returns a member chosen uniformly at random. The tests call it only while the set is non-empty, and accept any current member.
## Edge cases
- Inserting a present value or removing an absent one returns `False` and changes nothing.
- Removing the value stored in the last list slot.
- Re-inserting a value after removing it.
## Examples
`ops = ["RandomizedSet", "insert", "remove", "insert", "get_random", "remove", "insert", "get_random"]`,
`args = [[], [1], [2], [2], [], [1], [2], []]` → `[null, true, false, true, 2, true, false, 2]`.
The first `get_random` may return `1` or `2`; the second must return `2`, the only member.
## Constraints
- At most 1000 ops per case; `-1000 <= val <= 1000`
## Target complexity
Time O(1) average per op, space O(n).
