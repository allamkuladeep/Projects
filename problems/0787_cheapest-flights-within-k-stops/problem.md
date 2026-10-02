# 787. Cheapest Flights Within K Stops

**Medium** · Graphs → *Dijkstra / weighted shortest path*

`flights[i] = [from, to, price]`. Return the cheapest price from `src` to `dst` using **at most k stops** (k+1 edges), or -1.

**Example**
```
n=4, flights=[[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src=0, dst=3, k=1 -> 700
n=3, flights=[[0,1,100],[1,2,100],[0,2,500]], src=0, dst=2, k=1 -> 200
n=3, flights=[[0,1,100],[1,2,100],[0,2,500]], src=0, dst=2, k=0 -> 500
```
