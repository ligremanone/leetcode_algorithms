from typing import List


# https://leetcode.com/problems/find-subarrays-with-equal-sum/description/
class Solution:
    def findSubarrays(self, nums: List[int]) -> bool:
        amounts = set()
        for i in range(len(nums) - 1):
            s = nums[i] + nums[i + 1]
            if s in amounts:
                return True
            amounts.add(s)
        return False
