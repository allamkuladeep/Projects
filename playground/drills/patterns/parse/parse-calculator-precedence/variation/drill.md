# Calculator with parentheses and precedence

**Hard** · Expression parsing / calculator — recursion on '(' around the precedence stack

## Goal
Evaluate an expression with non-negative integers, `+ - * /`, parentheses and spaces, with the usual precedence.
The twist: a parenthesised group is evaluated by a recursive call and then used as a single number by the operator in front of it.

## Contract
`calculate_full(s: str) -> int`

- `s` is valid; there are no unary operators.
- Integer division truncates toward zero, also for negative intermediate values. No division by zero occurs.

## Edge cases
- A single number or a fully parenthesised number (`"(((7)))"`) returns it.
- Spaces may appear between any tokens.
- A group can be negative: `"(1-5)/2"` → `-2`, `"(1-5)*3"` → `-12`.

## Examples
`s = "2*(5+5*2)/3+(6/2+8)"` → `21`: `2*15/3 = 10`, `6/2+8 = 11`.

`s = "(1-5)/2"` → `-2` (truncation toward zero).

## Constraints
- At most about 1520 numbers, each `0 <= x <= 1000`; `len(s) <= 20000`
- Nesting depth at most 4; every divisor is a literal `1..9`

## Target complexity
Time O(n), space O(n).
