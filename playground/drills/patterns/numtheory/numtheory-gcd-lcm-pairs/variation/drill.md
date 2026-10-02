# Add fractions and reduce with gcd
**Medium** · Number theory & modular arithmetic — keep a running fraction in lowest terms
## Goal
Return the sum of the fractions `[num, den]` as a reduced fraction `[p, q]`.
The twist: reduce with gcd after every addition so the numbers stay small.
## Contract
`add_fractions(fracs: List[List[int]]) -> List[int]`
- `q > 0` and `gcd(|p|, q) == 1`. A zero sum is `[0, 1]`.
## Edge cases
- A single fraction is returned reduced.
- Negative numerators; sums that cancel to zero.
## Examples
`fracs = [[1, 2], [1, 3]]` → `[5, 6]`.
`fracs = [[1, 2], [-1, 2]]` → `[0, 1]`.
## Constraints
- `1 <= len(fracs) <= 200`
- `-10 <= num <= 10`, `1 <= den <= 10`
## Target complexity
Time O(k log V), space O(1).
