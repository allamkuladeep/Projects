# Sequentially ordinal rank tracker

**Hard** · Two Heaps / running median — a split point that moves one step per query

## Goal
Track scenic locations and answer queries whose rank grows by one each time: the `i`-th call to `get` returns the `i`-th best location added so far.
Practise two heaps around a moving boundary: one holds the best `i - 1` locations, the other holds the rest.

## Contract
- `SORTracker()` starts empty.
- `add(name: str, score: int) -> None` adds a location. Names are unique.
- `get() -> str` returns the name of the `i`-th best location, where `i` counts calls to `get` including this one.
- Better means a higher `score`; equal scores rank the lexicographically smaller name better.
- Every `get` is called only when at least `i` locations have been added.

## Edge cases
- A new location that outranks the ones already returned shifts the answers (see the example).
- Many equal scores: ties go to the smaller name.
- Names that are prefixes of each other (`"ab"` is better than `"abc"` at equal score).

## Examples
`add("bradford", 2), add("branford", 3), get() -> "branford", add("alps", 2), get() -> "alps"`.
After that ranking, `add("orland", 2)` and the third `get()` returns `"bradford"` (order: branford, alps, bradford, orland).
Full output of the first sample: `[null, null, null, "branford", null, "alps", null, "bradford", null, "bradford", null, "bradford", "orland"]`.

## Constraints
- At most 1500 ops.
- Names are 1 to 10 lowercase letters; `1 <= score <= 10^5`.

## Target complexity
Time O(log n) per op, space O(n).
