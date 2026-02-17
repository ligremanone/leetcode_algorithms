from typing import List


# https://leetcode.com/problems/merge-strings-alternately/description/
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        p_word1, p_word2 = 0, 0
        ans = ""
        while p_word1 < len(word1) or p_word2 < len(word2):
            if p_word1 < len(word1):
                ans += word1[p_word1]
                p_word1 += 1
            if p_word2 < len(word2):
                ans += word2[p_word2]
                p_word2 += 1
        return ans
