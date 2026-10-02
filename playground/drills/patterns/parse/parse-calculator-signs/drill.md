# Calculator with parentheses and unary minus

**Hard** · Expression parsing / calculator — sign stack: push (result, sign) on '('

## Goal
Evaluate an expression with non-negative integers, `+`, `-`, parentheses and spaces. `-` may also be unary: at the very start or right after `(`.
Practise sign tracking with a stack: each `(` saves the running result and the sign applied to the group.

## Contract
`calculate_signs(s: str) -> int`

- `s` is valid. `+` is never unary. `-` is unary only as the first token of the whole expression or of a parenthesised group.
- Do not use `eval`.

## Edge cases
- A single number returns it.
- Leading unary minus: `"-(2 + 3)"` → `-5`, `"-7"` → `-7`.
- Unary minus inside a group: `"1-(-2)"` → `3`.
- Spaces may appear between any tokens.

## Examples
`s = "(1+(4+5+2)-3)+(6+8)"` → `23`.

`s = "-(2 + 3)"` → `-5`.

## Constraints
- At most 2000 numbers, each `0 <= x <= 10^4`; `len(s) <= 30000`
- Nesting depth at most 6

## Target complexity
Time O(n), space O(n).
