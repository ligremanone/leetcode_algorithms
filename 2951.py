from typing import List


# https://leetcode.com/problems/find-the-peaks/description/
class Solution:
    def findPeaks(self, mountain: List[int]) -> List[int]:
        ans = []
        for i in range(1, len(mountain) - 1):
            if mountain[i] > mountain[i + 1] and mountain[i] > mountain[i - 1]:
                ans.append(i)
        return ans
