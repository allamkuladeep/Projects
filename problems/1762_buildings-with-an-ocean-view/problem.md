# 1762. Buildings With an Ocean View

**Medium** · Stack & Queue → *Monotonic Stack*

Buildings stand in a row; the ocean is to the **right** of the last one. Building `i` has an ocean view iff every building to its right is strictly shorter. Return the indices with a view in increasing order.

**Example**
```
[4,2,3,1] -> [0,2,3]
[4,3,2,1] -> [0,1,2,3]
[1,3,2,4] -> [3]
```
*Meta phone-screen staple (often paired with Lowest Common Ancestor).*
