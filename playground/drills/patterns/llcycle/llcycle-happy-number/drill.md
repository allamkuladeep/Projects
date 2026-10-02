# Happy number

**Easy** · Floyd cycle / middle / intersection — Floyd cycle detection on an implicit sequence

## Goal
A number is happy if repeatedly replacing it by the sum of the squares of its digits eventually reaches `1`. Return whether `n` is happy.
Practise fast/slow pointers on a sequence defined by a function instead of `next` pointers.

## Contract
`is_happy(n: int) -> bool`

- Use O(1) extra space (no `seen` set) — the tests only check the answer.

## Edge cases
- `n == 1` is happy.
- Unhappy numbers fall into the loop `4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4`.
- Large inputs up to `2^31 - 1`.

## Examples
`n = 19` → `True`: `19 -> 82 -> 68 -> 100 -> 1`.

`n = 2` → `False`: it reaches the loop through 4.

## Constraints
- `1 <= n <= 2^31 - 1`

## Target complexity
Time O(log n), space O(1).
