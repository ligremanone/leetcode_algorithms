from typing import List


# https://leetcode.com/problems/neither-minimum-nor-maximum/description/
class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        minn = min(nums)
        maxx = max(nums)
        for i in nums:
            if minn < i < maxx:
                return i
        return -1
