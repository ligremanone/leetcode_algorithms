from typing import List


# https://leetcode.com/problems/two-furthest-houses-with-different-colors/
class Solution:
    def maxDistance(self, colors: List[int]) -> int:
        ans = 0
        ans_1 = 0
        for i in range(1, len(colors)):
            result = 0
            if colors[i] != colors[0]:
                result = i
            ans = max(ans, result)

        for i in range(len(colors) - 1, -1, -1):
            result = 0
            if colors[i] != colors[-1]:
                result = len(colors) - 1 - i
            ans_1 = max(ans_1, result)
        return max(ans, ans_1)
