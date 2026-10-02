# Randomized set

**Medium** · Fixture group B — array + index map

## Goal
Implement a set with O(1) insert, remove and uniform random pick.

## Contract
- `RandomizedSet(rng: random.Random)`: the seeded rng is passed to the constructor; use it for `get_random`.
- `insert(val: int) -> bool`: `True` if `val` was absent.
- `remove(val: int) -> bool`: `True` if `val` was present.
- `get_random() -> int`: any current member. Only called when the set is non-empty.

## Edge cases
- Removing a missing value returns `False`; inserting a present value returns `False`.

## Examples
`insert 1 -> true, insert 2 -> true, remove 1 -> true, get_random -> 2, insert 2 -> false`.

## Constraints
At most 2000 ops; values in `0..20`.

## Target complexity
Time O(1) per op, space O(n).
