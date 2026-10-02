# 1570. Dot Product of Two Sparse Vectors

**Medium** · Arrays & Hashing → *Hash Map / Set lookup*

Implement class `SparseVector(nums)` with method `dotProduct(vec)` returning the dot product with another `SparseVector`. Vectors are mostly zeros and can be huge - store them efficiently.

**Example**
```
v1 = SparseVector([1,0,0,2,3]); v2 = SparseVector([0,3,0,4,0])
v1.dotProduct(v2) -> 8      (2*4)
```
The harness calls: `SparseVector(nums1)`, then `dotProduct` with a second `SparseVector(nums2)` built from the given list.

*Meta / Apple favourite. Discuss: dict of index->value vs. sorted list of (index, value) pairs with two pointers (better when both are sparse and you must avoid hashing).*
