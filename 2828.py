from typing import List


# https://leetcode.com/problems/check-if-a-string-is-an-acronym-of-words/description/
class Solution:
    def isAcronym(self, words: List[str], s: str) -> bool:
        ans = ""
        for i in words:
            ans += i[0]
        return ans == s
