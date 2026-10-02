# 121. Best Time to Buy and Sell Stock

**Easy** · Arrays & Hashing → *Kadane / running best*

`prices[i]` is the price of a stock on day `i`. Choose one day to buy and a **later** day to sell to maximise profit. Return the max profit, or 0 if no profitable trade exists.

**Example**
```
[7,1,5,3,6,4] -> 5    (buy at 1, sell at 6)
[7,6,4,3,1]   -> 0
```
**Constraints:** 1 <= len(prices) <= 10^5.
