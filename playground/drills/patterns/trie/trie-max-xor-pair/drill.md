# Maximum XOR of two numbers (bit trie)

**Medium** · Trie (prefix tree) — greedy walk down a binary trie, preferring the opposite bit

## Goal
Return the maximum of `nums[i] XOR nums[j]` over all pairs (`i` may equal `j`).
Practise the bit trie: a trie over the binary digits of the numbers, walked greedily from the top bit.

## Contract
`find_maximum_xor(nums: List[int]) -> int`
- All values are in `[0, 2^16)`; use 16 bits (bit 15 down to bit 0).

## Edge cases
- A single number returns `0` (it XORs with itself).
- Duplicates.
- All numbers equal returns `0`.

## Examples
`nums = [3,10,5,25,2,8]` → `28` (`5 XOR 25`).
`nums = [0]` → `0`.

## Constraints
- `1 <= len(nums) <= 1000`
- `0 <= nums[i] < 2^16`

## Target complexity
Time O(n * B), space O(n * B).
