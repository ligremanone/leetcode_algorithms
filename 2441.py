from typing import List


# https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/description/
class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        nums = sorted(nums)
        l, r = 0, len(nums) - 1
        while l < r:
            if nums[r] > 0 and nums[l] < 0 and abs(nums[l]) == nums[r]:
                return nums[r]
            elif abs(nums[l]) > nums[r]:
                l += 1
            else:
                r -= 1
        return -1
