from typing import List


# https://leetcode.com/problems/max-consecutive-ones/description/
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        ans = 0
        cur = 0
        for i in nums:
            if i:
                cur += 1
            else:
                cur = 0
            ans = max(ans, cur)
        return ans
