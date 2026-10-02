# 1146. Snapshot Array

**Medium** · Design & Simulation → *Data-structure Design*

`SnapshotArray(length)` starts as zeros. `set(index, val)`, `snap() -> snap_id` (0-based, increments each call), `get(index, snap_id)` returns the value at that index as of that snapshot.

**Example**
```
SnapshotArray(3); set(0,5); snap()->0; set(0,6); get(0,0)->5
```
*Apple 6-month frequency 75%.*
