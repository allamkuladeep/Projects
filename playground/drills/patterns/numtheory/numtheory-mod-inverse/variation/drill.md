# Inverses of 1..n modulo a prime in O(n)
**Medium** · Number theory & modular arithmetic — the inv[i] = -(p // i) * inv[p % i] recurrence
## Goal
Return `[inv(1), inv(2), ..., inv(n)]` modulo the prime `p`.
The twist: one modular exponentiation per value would be O(n log p); the recurrence gives every
inverse in O(1) from a smaller one.
## Contract
`inverse_table(n: int, p: int) -> List[int]`
- Entry `i - 1` is the inverse of `i`, a value in `[1, p)`.
## Edge cases
- `n = 1` returns `[1]`.
- `n = p - 1` (every non-zero residue) is allowed for small primes.
## Examples
`n = 4, p = 7` → `[1, 4, 5, 2]` (`2 * 4 = 8`, `3 * 5 = 15`, `4 * 2 = 8`, all `≡ 1 mod 7`).
`n = 1, p = 2` → `[1]`.
## Constraints
- `p` is prime, `2 <= p <= 10^9 + 7`
- `1 <= n <= min(5000, p - 1)`
## Target complexity
Time O(n), space O(n).
