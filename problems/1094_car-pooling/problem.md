# 1094. Car Pooling

**Medium** · Arrays & Hashing → *Intervals / Sweep Line*

Each trip is `[numPassengers, from, to]` on a one-way road (drop-off at `to` happens before pick-up at `to`). Return `True` iff a car with `capacity` seats can complete all trips.

**Example**
```
trips=[[2,1,5],[3,3,7]], capacity=4 -> False
trips=[[2,1,5],[3,3,7]], capacity=5 -> True
```
**Constraints:** 1 <= trips <= 1000, 0 <= from < to <= 1000.

*Amazon SDE2 onsite (Feb 2026): candidate solved with a TreeMap in O(n log n); interviewer pushed for O(n) using a difference array, then asked how to scale if trips lived in a distributed DB.*
