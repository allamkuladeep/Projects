# Calculator with + - * / precedence

**Medium** · Expression parsing / calculator — stack of signed terms; * and / fold into the top

## Goal
Evaluate an arithmetic expression with non-negative integers, `+`, `-`, `*`, `/` and spaces. `*` and `/` bind tighter than `+` and `-`; operators of equal precedence go left to right.
Practise single-stack precedence parsing: every finished term is pushed with its sign, and `*`/`/` combine with the term on top.

## Contract
`calculate(s: str) -> int`

- `s` is a valid expression; there are no parentheses and no unary operators.
- Integer division truncates toward zero. No division by zero occurs.

## Edge cases
- A single number (`"42"`) returns it.
- Spaces may appear anywhere between tokens, including leading and trailing.
- Results and intermediate terms may be negative after subtraction (`"1-7/2"` → `-2`).

## Examples
`s = "3+2*2"` → `7`: `2*2` is evaluated first.

`s = " 14 - 3 / 2 * 4"` → `10`: `3 / 2 = 1`, `1 * 4 = 4`, `14 - 4 = 10`.

## Constraints
- At most 2000 numbers, each `0 <= x <= 1000`; `len(s) <= 20000`
- Each `*`/`/` chain has at most 3 operators.

## Target complexity
Time O(n), space O(n).
