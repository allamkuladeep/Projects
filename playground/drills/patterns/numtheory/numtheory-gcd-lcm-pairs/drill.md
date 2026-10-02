# gcd and lcm of number pairs (Euclid)
**Easy** · Number theory & modular arithmetic — Euclid's algorithm, lcm via gcd
## Goal
For each pair `[a, b]` return `[gcd(a, b), lcm(a, b)]`. Practise the Euclidean algorithm by hand.
## Contract
`gcd_lcm(pairs: List[List[int]]) -> List[List[int]]`
- One `[gcd, lcm]` entry per input pair, in input order.
- Implement Euclid yourself (no `math.gcd` / `math.lcm`).
## Edge cases
- Empty `pairs` returns `[]`.
- `a == b` gives `[a, a]`; coprime pairs give `[1, a * b]`.
- One value dividing the other.
## Examples
`pairs = [[12, 18], [7, 5]]` → `[[6, 36], [1, 35]]`. `gcd(12, 18)`: `(12, 18) → (18, 12) → (12, 6) → (6, 0)`.
`pairs = [[1, 1]]` → `[[1, 1]]`.
## Constraints
- `0 <= len(pairs) <= 1500`
- `1 <= a, b <= 10^6`
## Target complexity
Time O(q log max), space O(q).
