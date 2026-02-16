from typing import List

# https://leetcode.com/problems/sign-of-the-product-of-an-array/description/
class Solution:
    def arraySign(self, nums: List[int]) -> int:
        if 0 in nums:
            return 0
        return 1 if sum([1 for i in nums if i < 0]) % 2 == 0 else -1

