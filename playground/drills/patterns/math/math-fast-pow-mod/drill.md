# Fast modular exponentiation
**Medium** · Math / Number handling — binary exponentiation (square and multiply)
## Goal
Compute `base^exp mod mod` without building the huge power. Practise square-and-multiply: one
squaring per bit of `exp`, one extra multiply per set bit.
## Contract
`pow_mod(base: int, exp: int, mod: int) -> int`
- Return a value in `[0, mod)`.
- Do not call the three-argument built-in `pow`; that is the technique being practised.
## Edge cases
- `exp = 0` returns `1 % mod`.
- `mod = 1` always returns `0`.
- `base = 0` with `exp > 0` returns `0`; `base` may be larger than `mod`.
## Examples
`base = 2, exp = 10, mod = 1000` → `24` (`2^10 = 1024`).
`base = 7, exp = 13, mod = 1000000007` → `889009735`.
## Constraints
- `0 <= base <= 10^9`
- `0 <= exp < 2^60`
- `1 <= mod <= 10^9 + 7`
## Target complexity
Time O(log exp), space O(1).
