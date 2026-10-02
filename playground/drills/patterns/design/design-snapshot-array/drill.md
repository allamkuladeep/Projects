# Snapshot array
**Medium** · Data-structure Design — per-index version history + binary search by snap id
## Goal
An array of `length` zeros supports writes, snapshots, and reads of any past snapshot. Practise
storing only the changes (copy-on-write history) instead of copying the array per snapshot.
## Contract
`SnapshotArray(length: int)` creates the array, all values `0`.
- `set(index: int, val: int) -> None` writes `val` at `index`.
- `snap() -> int` takes a snapshot and returns its id: `0` for the first, then `1`, `2`, ...
- `get(index: int, snap_id: int) -> int` returns the value at `index` when snapshot `snap_id` was taken. `snap_id` is always an id that `snap()` has already returned.
## Edge cases
- Reading an index never written returns `0`.
- Several writes to one index between two snaps: only the last counts.
- Several snaps with no writes in between.
## Examples
`ops = ["SnapshotArray", "set", "snap", "set", "get"]`, `args = [[3], [0, 5], [], [0, 6], [0, 0]]`
→ `[null, null, 0, null, 5]`. The write of 6 happens after snapshot 0, so snapshot 0 still sees 5.
## Constraints
- `1 <= length <= 1000`; at most 2000 ops per case
- `0 <= index < length`, `0 <= val <= 10^9`
## Target complexity
Time O(1) set/snap, O(log s) get; space O(n + writes).
