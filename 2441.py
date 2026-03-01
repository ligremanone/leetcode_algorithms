from typing import List


# https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/description/
class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        nums = sorted(nums)
        left, right = 0, len(nums) - 1
        while left < right:
            if nums[right] > 0 and nums[left] < 0 and abs(nums[left]) == nums[right]:
                return nums[right]
            elif abs(nums[left]) > nums[right]:
                left += 1
            else:
                right -= 1
        return -1
