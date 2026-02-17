# https://leetcode.com/problems/alternating-digit-sum/description/
class Solution:
    def alternateDigitSum(self, n: int) -> int:
        n = str(n)
        ans = 0
        for i, d in enumerate(n):
            if i % 2 == 0:
                ans += int(d)
            else:
                ans -= int(d)
        return ans
