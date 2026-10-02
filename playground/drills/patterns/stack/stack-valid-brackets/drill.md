# Valid brackets

**Easy** · Stack (matching / simulation) — push openers, pop and match on every closer

## Goal
Decide whether a string of brackets `()[]{}` is balanced: every closer matches the most recent unmatched opener of the same type.
Practise the matching-stack template: the stack holds the openers still waiting for their partner.

## Contract
`is_valid(s: str) -> bool`

- `s` contains only the characters `(`, `)`, `[`, `]`, `{`, `}`.
- Return `True` when the string is balanced, `False` otherwise.

## Edge cases
- Empty string is valid (`True`).
- Odd length is always invalid.
- A closer with nothing open (`")("`) is invalid.
- Only openers left at the end (`"(("`) is invalid.

## Examples
`s = "([]{})"` → `True`: `[` closes by `]`, `{` by `}`, then `(` by `)`.

`s = "([)]"` → `False`: `)` arrives while `[` is on top.

## Constraints
- `0 <= len(s) <= 10000`
- `s[i]` is one of `()[]{}`

## Target complexity
Time O(n), space O(n).
