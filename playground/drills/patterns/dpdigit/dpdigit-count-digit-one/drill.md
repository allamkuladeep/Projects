# Count the digit 1 in 0..n

**Hard** · Digit DP — memo over (position, tight, count) scanning digits most-significant first

## Goal
Return the total number of times the digit `1` appears when you write out every integer from `0` to `n`.
Practise the digit-DP template: walk n's digits with a `tight` flag and a small state, never looping over all numbers.

## Contract
`count_digit_one(n: int) -> int`

- `11` contributes two ones; `0` contributes none.

## Edge cases
- `n == 0` returns `0`.
- Powers of ten such as `100` and all-nines such as `999`.
- Repdigits such as `1111`.

## Examples
`n = 13` → `6` (the ones in `1, 10, 11, 12, 13`: `1 + 1 + 2 + 1 + 1`).

`n = 100` → `21`.

## Constraints
- `0 <= n < 10^12` (looping over every number is too slow)

## Target complexity
Time O(D^2 * 10), space O(D^2), where D is the number of digits of n.
