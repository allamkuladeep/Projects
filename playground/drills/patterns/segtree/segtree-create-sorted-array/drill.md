# Cost to build a sorted array by insertions

**Hard** · Segment Tree / Fenwick (BIT) — order statistics of a growing multiset

## Goal
Insert `instructions` one by one, left to right, into an initially empty sorted container. Each insertion of `x` costs the smaller of: how many values already inside are strictly less than `x`, and how many are strictly greater. Return the total cost.
Practise a Fenwick tree as a dynamic counter: one point update and two prefix queries per insertion.

## Contract
`create_sorted_array(instructions: List[int]) -> int`
- Return the exact total (no modulus).

## Edge cases
- One instruction: cost `0`.
- Equal values cost nothing against each other.
- Ascending input: every cost is `0`.

## Examples
`instructions = [1, 5, 6, 2]` → `1`.
Inserting 1, 5 and 6 costs 0 each; inserting 2 has one smaller (1) and two greater (5, 6), so costs 1.
`instructions = [1, 2, 3, 6, 5, 4]` → `3`.

## Constraints
- `1 <= len(instructions) <= 2500`
- `1 <= instructions[i] <= 10^5`

## Target complexity
Time O(n log M) with M the largest value, space O(M).
