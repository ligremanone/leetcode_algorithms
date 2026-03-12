# https://leetcode.com/problems/daily-temperatures/
from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = [0] * len(temperatures)
        for day, temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                last_day = stack.pop()
                ans[last_day] = day - last_day
            stack.append(day)
        return ans


print(Solution().dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]))
