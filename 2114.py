from typing import List


# https://leetcode.com/problems/maximum-number-of-words-found-in-sentences/description/
class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        ans = 0
        for i in sentences:
            lenn = len(i.split())
            if lenn > ans:
                ans = lenn
        return ans
