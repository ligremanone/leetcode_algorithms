from typing import List


# https://leetcode.com/problems/number-of-senior-citizens/description/
class Solution:
    def countSeniors(self, details: List[str]) -> int:
        ans = 0
        for i in details:
            if int(i[11:13]) > 60:
                ans += 1
        return ans
