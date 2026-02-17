# https://leetcode.com/problems/split-a-string-in-balanced-strings/description/
class Solution:
    def balancedStringSplit(self, s: str) -> int:
        balance = 0
        ans = 0
        for i in s:
            if i == "L":
                balance += 1
            elif i == "R":
                balance -= 1
            if not balance:
                ans += 1
        return ans
