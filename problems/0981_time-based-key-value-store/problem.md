# 981. Time Based Key-Value Store

**Medium** · Design & Simulation → *Data-structure Design*

Design a time-based key-value store: `set(key, value, timestamp)` (timestamps strictly increase per key) and `get(key, timestamp)` returning the value with the largest `timestamp_prev <= timestamp`, or `""`.

**Example**
```
set("foo","bar",1); get("foo",1)->"bar"; get("foo",3)->"bar"; set("foo","bar2",4); get("foo",4)->"bar2"; get("foo",5)->"bar2"
```
*Apple 6-mo 50%; Amazon (2026 intern loop) asked to build a custom time-keyed structure with eviction.*
