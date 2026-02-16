from typing import List


# https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/description/
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = 0
        for i in nums:
            if i > max1:
                max2 = max1
                max1 = i
            elif i > max2:
                max2 = i
        return (max1 - 1) * (max2 - 1)
