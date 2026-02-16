from typing import List


# https://leetcode.com/problems/longest-continuous-increasing-subsequence/description/
class Solution:
    def findLengthOfLCIS(self, nums: List[int]) -> int:
        ans = 0
        cur = 0
        prev = float("-inf")
        for i in nums:
            if i > prev:
                cur += 1
            else:
                cur = 1
            prev = i
            ans = max(ans, cur)
        return ans
