from typing import List


# https://leetcode.com/problems/count-hills-and-valleys-in-an-array/description/
class Solution:
    def countHillValley(self, nums: List[int]) -> int:
        count = 0
        prev = 0
        for i in range(1, len(nums)):
            if nums[i] == nums[prev]:
                continue
            if prev > 0:
                if (
                    nums[prev - 1] < nums[prev] > nums[i]
                    or nums[prev - 1] > nums[prev] < nums[i]
                ):
                    count += 1
            prev = i
        return count
