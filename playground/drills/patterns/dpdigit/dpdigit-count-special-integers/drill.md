# Count integers with all distinct digits

**Hard** · Digit DP — the state carries a bitmask of used digits

## Goal
Return how many integers `x` with `1 <= x <= n` have no repeated digit.
Practise digit DP with a set-valued state: a 10-bit mask of the digits used so far, plus the `started` flag for leading zeros.

## Contract
`count_special_numbers(n: int) -> int`

- Numbers are written without leading zeros; `0` is not counted.

## Edge cases
- Single-digit `n` returns `n`.
- `n` with a repeated digit itself, e.g. `11`.
- `n = 987654321`, the largest 9-digit number with distinct digits.

## Examples
`n = 20` → `19` (every number except `11`).

`n = 135` → `110`.

## Constraints
- `1 <= n < 10^9` (checking every number up to n is too slow)

## Target complexity
Time O(D * 2^10 * 10), space O(D * 2^10), where D is the number of digits of n.
