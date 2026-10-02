# Cycle entry and length of a functional graph

**Medium** · Floyd cycle / middle / intersection — Floyd: meet, restart, then measure the loop

## Goal
Each node `i` of a graph has exactly one outgoing edge `i -> nxt[i]`. Walking from `start` must eventually loop. Return `[entry, length]`: the first node on the walk that belongs to the cycle, and the cycle's length.
The twist: there is no list to rewire; the "next pointer" is an array lookup, and the answer includes the cycle length.

## Contract
`cycle_entry_and_length(nxt: List[int], start: int) -> List[int]`

- `0 <= nxt[i] < len(nxt)`, `0 <= start < len(nxt)`.
- Use O(1) extra space.

## Edge cases
- A self-loop (`nxt[i] == i`) has length 1.
- `start` already on the cycle: the entry is `start`.
- A long tail before a short cycle.

## Examples
`nxt = [1, 2, 3, 4, 2], start = 0` → `[2, 3]`: the walk `0, 1, 2, 3, 4, 2, ...` enters the cycle `2 -> 3 -> 4` at node 2.

`nxt = [0], start = 0` → `[0, 1]`.

## Constraints
- `1 <= len(nxt) <= 8000`

## Target complexity
Time O(n), space O(1).
