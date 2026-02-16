from typing import List


# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/description/
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        min_price = float("inf")
        for i in prices:
            min_price = min(min_price, i)
            ans = max(ans, i - min_price)
        return ans
