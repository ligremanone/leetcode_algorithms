from typing import List


# https://leetcode.com/problems/find-the-highest-altitude/description/
class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        ans = 0
        cur = 0
        for i in gain:
            cur += i
            ans = max(ans, cur)
        return ans
