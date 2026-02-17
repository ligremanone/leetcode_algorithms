from typing import List


# https://leetcode.com/problems/count-the-number-of-consistent-strings/description/
class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        ans = 0
        for word in words:
            ans += 0 if set(word) - set(allowed) else 1
        return ans
