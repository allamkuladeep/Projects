# Modular inverse with extended Euclid
**Medium** · Number theory & modular arithmetic — Bezout coefficients from extended Euclid
## Goal
Return `x` in `[0, m)` with `a * x ≡ 1 (mod m)`, or `-1` if no inverse exists (`gcd(a, m) != 1`).
Practise the iterative extended Euclidean algorithm; it works for any modulus, prime or not.
## Contract
`mod_inverse(a: int, m: int) -> int`
- Do not use `pow(a, -1, m)`; that is the technique being practised.
## Edge cases
- `gcd(a, m) > 1` (including `a = 0` or `a` a multiple of `m`) returns `-1`.
- `a >= m` is allowed; only `a mod m` matters.
## Examples
`a = 3, m = 11` → `4` (`3 * 4 = 12 = 11 + 1`).
`a = 6, m = 9` → `-1` (`gcd = 3`).
## Constraints
- `0 <= a <= 10^9`
- `2 <= m <= 10^9 + 7`
## Target complexity
Time O(log m), space O(1).
