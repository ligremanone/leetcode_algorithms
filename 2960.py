from typing import List


# https://leetcode.com/problems/count-tested-devices-after-test-operations/description/
class Solution:
    def countTestedDevices(self, batteryPercentages: List[int]) -> int:
        ans = 0
        for i in batteryPercentages:
            if i - ans > 0:
                ans += 1
        return ans
