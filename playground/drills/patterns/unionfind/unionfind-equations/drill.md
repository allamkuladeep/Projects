# Satisfiability of equality equations

**Medium** · Union-Find (DSU) — union all equalities, then test all inequalities

## Goal
Each equation is `"a==b"` or `"a!=b"` over single-letter variables. Decide whether all equations can hold at once.
Practise the two-pass DSU pattern: build components from the positive facts, then check the negative ones.

## Contract
`equations_possible(equations: List[str]) -> bool`
- Every equation has length 4: a letter, `==` or `!=`, a letter.

## Edge cases
- `"a!=a"` is always false.
- `"a==a"` is always true.
- Equalities can be chained (`a==b`, `b==c` force `a==c`).

## Examples
`equations = ["a==b","b!=a"]` â†’ `False`.
`equations = ["b==a","a==b"]` â†’ `True`.

## Constraints
- `1 <= len(equations) <= 500`

## Target complexity
Time O(n Î±(26)), space O(1).
