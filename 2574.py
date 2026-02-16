from typing import List


# https://leetcode.com/problems/left-and-right-sum-differences/description/
class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        left = 0
        right = sum(nums)
        ans = []
        for i in nums:
            ans.append(abs(left - (right - i)))
            left += i
            right -= i
        return ans
