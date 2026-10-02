# Hash map with linear probing and tombstones

**Medium** · Hash map from scratch — open addressing: probe `h, h+1, h+2, ...` and mark deletions with tombstones

## Goal
Build an integer-keyed hash map in one flat array of `capacity` slots, without `dict` or `set`.
Practise open addressing with linear probing, and see why deletion needs tombstones.

## Contract
`LinearProbingMap(capacity: int)` creates `capacity` EMPTY slots. The table never resizes in this drill.
The probe sequence of `key` is `h, h+1, ..., h+capacity-1` (all mod `capacity`), with `h = key % capacity`.

- `put(key: int, value: int) -> bool`: if `key` is present, overwrite its value and return `True`.
  Otherwise store it in the **first non-LIVE slot (EMPTY or DELETED) on its probe sequence** and return `True`.
  If every slot is LIVE, store nothing and return `False`.
- `get(key: int) -> int`: the value, or `-1` if absent.
- `remove(key: int) -> bool`: turn the key's slot into a DELETED tombstone; `True` if it was present.
- `slot_of(key: int) -> int`: index of the slot holding `key`, or `-1` if absent.
- `size() -> int`: number of LIVE keys.

A search walks the probe sequence and stops at the first EMPTY slot or after `capacity` probes. DELETED slots never stop a search.

## Edge cases
- Full table: `put` of a new key returns `False`; `put` of an existing key still overwrites.
- Long collision chains, including wrap-around past the last slot.
- Removing a key in the middle of a chain must not hide the keys after it.
- `get` / `remove` / `slot_of` on missing keys, negative keys, `capacity == 1`.

## Examples
`LinearProbingMap(5)`; `put(1,10)`, `put(6,60)`, `put(11,110)` fill slots 1, 2, 3 (all hash to 1).
`slot_of(11)` → `3`. `remove(6)` → `true` leaves a tombstone in slot 2, and `get(11)` still finds `110` by walking past it.
`slot_of(6)` → `-1`. `put(16,160)` → `true` reuses slot 2, so `slot_of(16)` → `2`.
Output: `[null, true, true, true, 3, true, 110, -1, true, 2]`.

## Constraints
- `1 <= capacity <= 16`
- `-10^6 <= key <= 10^6`, `0 <= value <= 10^9`
- At most 1500 operations after the constructor.

## Target complexity
Time O(1) expected per op, O(capacity) worst; space O(capacity).
