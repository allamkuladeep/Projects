# Evaluate reverse Polish notation

**Medium** · Expression parsing / calculator — operand stack; operators pop two and push one

## Goal
Evaluate an expression given in postfix (reverse Polish) notation as a list of tokens.
Practise the operand stack: the order of the two popped operands matters for `-` and `/`.

## Contract
`eval_rpn(tokens: List[str]) -> int`

- Each token is an integer (possibly negative, e.g. `"-2"`) or one of `+ - * /`.
- The expression is valid. Division truncates toward zero and never divides by zero.

## Edge cases
- A single number returns it.
- Negative literals look like operators with a digit after the minus: `"-2"` is a number.
- Truncation toward zero: `7 / -2` is `-3`, not `-4`.

## Examples
`tokens = ["2", "1", "+", "3", "*"]` → `9`: `(2 + 1) * 3`.

`tokens = ["4", "13", "5", "/", "+"]` → `6`: `4 + 13 / 5`.

## Constraints
- `1 <= len(tokens) <= 4000`
- `-200 <= literal <= 200`; every intermediate value has absolute value `<= 10^9`

## Target complexity
Time O(n), space O(n).
