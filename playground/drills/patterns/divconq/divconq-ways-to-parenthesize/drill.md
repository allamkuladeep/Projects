# Every result of parenthesizing an expression

**Medium** · Divide & Conquer / Recursion — split at each operator, combine sub-results

## Goal
Given an expression of non-negative integers and the operators `+`, `-`, `*`, return the value of every way to fully parenthesize it.
Practise divide and conquer over a string: each operator is a split point, and the results of both sides combine pairwise.

## Contract
`diff_ways_to_compute(expression: str) -> List[int]`
- One value per distinct parenthesization, so values may repeat (`2*3-4*5` yields `-10` twice).
- The order of the values does not matter.

## Edge cases
- A single number (no operator): `[number]`.
- One operator: one value.
- Zeros and multi-digit numbers.

## Examples
`expression = "2-1-1"` → `[0, 2]` (`(2-1)-1 = 0`, `2-(1-1) = 2`).
`expression = "2*3-4*5"` → `[-34, -14, -10, -10, 10]`.

## Constraints
- At most 8 operators; numbers are integers `0..99` written without leading zeros.

## Target complexity
Time and space O(Catalan(m) * m) for m operators.
