from typing import List


# https://leetcode.com/problems/squares-of-a-sorted-array/description/
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        ans = [0] * len(nums)
        k = len(nums) - 1
        l, r = 0, len(nums) - 1
        while l <= r:
            l_sqr, r_sqr = nums[l] ** 2, nums[r] ** 2
            if l_sqr > r_sqr:
                ans[k] = l_sqr
                l += 1
            else:
                ans[k] = r_sqr
                r -= 1
            k -= 1
        return ans
