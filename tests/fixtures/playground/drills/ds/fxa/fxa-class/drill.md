# Key counter

**Easy** · Fixture group A — dict of counts

## Goal
Implement a multiset of string keys.

## Contract
- `KeyCounter()` creates an empty counter.
- `add(key: str) -> None` increments the count of `key`.
- `get(key: str) -> int` returns the count, `0` for a missing key.
- `discard(key: str) -> bool` decrements and returns `True` when the count was positive, else returns `False`.

## Edge cases
- `get` and `discard` on a missing key return `0` and `False`.

## Examples
`add a, add a, get a -> 2, discard a -> true, get a -> 1, get b -> 0`.

## Constraints
At most 2000 ops; keys are single lowercase letters.

## Target complexity
Time O(1) per op, space O(k).
