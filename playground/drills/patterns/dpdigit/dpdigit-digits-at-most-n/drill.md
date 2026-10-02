# Numbers at most n from a digit set

**Hard** · Digit DP — shorter lengths are free, the full length is a tight walk down n

## Goal
Using only the characters in `digits` (each as often as you like), count the positive integers you can write that are `<= n`.
Practise the digit-DP split: lengths below n's length count freely, and n's own length is a walk with the `tight` flag.

## Contract
`at_most_n_given_digit_set(digits: List[str], n: int) -> int`

- `digits` holds distinct characters from `'1'..'9'` in ascending order (no `'0'`).

## Edge cases
- Every allowed digit is larger than n's first digit.
- n consists only of allowed digits (n itself counts).
- A single allowed digit.

## Examples
`digits = ["1", "3", "5", "7"], n = 100` → `20` (4 one-digit and 16 two-digit numbers).

`digits = ["1", "4", "9"], n = 1000000000` → `29523`.

## Constraints
- `1 <= len(digits) <= 9`
- `1 <= n < 10^10`

## Target complexity
Time O(D * k), space O(D), where D is the number of digits of n and k = len(digits).
