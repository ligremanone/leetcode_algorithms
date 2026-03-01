from typing import List


# https://leetcode.com/problems/squares-of-a-sorted-array/description/
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        ans = [0] * len(nums)
        k = len(nums) - 1
        left, r = 0, len(nums) - 1
        while left <= r:
            l_sqr, r_sqr = nums[left] ** 2, nums[r] ** 2
            if l_sqr > r_sqr:
                ans[k] = l_sqr
                left += 1
            else:
                ans[k] = r_sqr
                r -= 1
            k -= 1
        return ans
