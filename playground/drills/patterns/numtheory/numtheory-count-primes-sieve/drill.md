# Count primes below n (sieve of Eratosthenes)
**Medium** · Number theory & modular arithmetic — cross out multiples of each prime from p * p
## Goal
Return how many primes are strictly less than `n`. Practise the sieve of Eratosthenes.
## Contract
`count_primes(n: int) -> int`
## Edge cases
- `n <= 2` returns `0`.
- `n = 3` returns `1` (only `2`).
## Examples
`n = 10` → `4` (`2, 3, 5, 7`).
`n = 100` → `25`.
## Constraints
- `0 <= n <= 100000`
## Target complexity
Time O(n log log n), space O(n).
