from typing import List


# https://leetcode.com/problems/buy-two-chocolates/description/
class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        prices.sort()
        ans = money - (prices[0] + prices[1])
        if ans >= 0:
            return ans
        return money
