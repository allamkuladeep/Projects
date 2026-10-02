# Generate balanced parentheses

**Medium** · Constraint backtracking (board / string) — prune with open/close counters

## Goal
Return every string of `n` pairs of parentheses that is balanced.
Practise constraint pruning on a string: only extend a prefix in ways that can still finish balanced.

## Contract
`generate_parenthesis(n: int) -> List[str]`
- Each string has length `2n`; the order of the strings does not matter.

## Edge cases
- `n = 1`: `["()"]`.
- The count grows as the Catalan numbers (1, 2, 5, 14, 42, ...).

## Examples
`n = 3` → `["((()))", "(()())", "(())()", "()(())", "()()()"]`.
`n = 1` → `["()"]`.

## Constraints
- `1 <= n <= 8`

## Target complexity
Time O(4^n / sqrt(n)), space O(n) besides the output.
