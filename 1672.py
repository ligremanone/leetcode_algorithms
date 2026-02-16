from typing import List


# https://leetcode.com/problems/richest-customer-wealth/description/
class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        ans = 0
        for i in accounts:
            if sum(i) > ans:
                ans = sum(i)
        return ans
