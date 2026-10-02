# Matrix chain multiplication order

**Medium** · Interval / partition DP — best split point of every sub-chain

## Goal
Matrix `i` has shape `dims[i] × dims[i+1]`. Multiplying a `p×q` by a `q×r` matrix costs `p*q*r` scalar multiplications. Return the minimum cost to multiply the whole chain.
Practise the textbook interval DP over sub-chains `i..j` and their last split.

## Contract
`matrix_chain(dims: List[int]) -> int`

- There are `len(dims) - 1` matrices; their order is fixed, only the parenthesisation changes.

## Edge cases
- A single matrix (`len(dims) == 2`) returns `0`.
- Two matrices return `dims[0] * dims[1] * dims[2]`.
- Dimensions of `1`.

## Examples
`dims = [10, 30, 5, 60]` → `4500` (`(A·B)·C`: `10·30·5 + 10·5·60`).

`dims = [40, 20, 30, 10, 30]` → `26000`.

## Constraints
- `2 <= len(dims) <= 51`
- `1 <= dims[i] <= 500`

## Target complexity
Time O(n^3), space O(n^2).
