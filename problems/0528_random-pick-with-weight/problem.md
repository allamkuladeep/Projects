# 528. Random Pick with Weight

**Medium** · Design & Simulation → *Randomized / sampling*

`Solution(w)` receives positive weights. `pickIndex()` returns index `i` with probability `w[i] / sum(w)`.

The harness calls `pickIndex` 20,000 times (as `pickCheck`) and verifies the empirical distribution is within tolerance.

**Example**
```
w=[1,3] -> index 1 about 75% of the time
```
*Meta 6-month frequency 75%.*
