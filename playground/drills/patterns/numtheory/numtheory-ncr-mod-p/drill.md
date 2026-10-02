# nCr mod 1e9+7 with factorial tables
**Medium** · Number theory & modular arithmetic — factorials, Fermat inverse, inverse factorials
## Goal
Answer each query `[n, r]` with `C(n, r) mod 1000000007`. Practise precomputing factorial and
inverse-factorial tables once, then answering each query in O(1).
## Contract
`ncr_mod(queries: List[List[int]]) -> List[int]`
- One answer per query, in order. `C(n, r) = 0` when `r > n`.
## Edge cases
- Empty `queries` returns `[]`.
- `r = 0` or `r = n` gives `1`; `C(0, 0) = 1`.
- `r > n` gives `0`.
## Examples
`queries = [[5, 2], [10, 0], [3, 5]]` → `[10, 1, 0]`.
`queries = [[50, 25]]` → `[605552882]` (`C(50, 25) = 126410606437752`).
## Constraints
- `0 <= len(queries) <= 1000`
- `0 <= n <= 10^4`, `0 <= r <= n + 2`
## Target complexity
Time O(N + q) with `N = max n`, space O(N).
