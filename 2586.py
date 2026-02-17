from typing import List


# https://leetcode.com/problems/count-the-number-of-vowel-strings-in-range/description/
class Solution:
    def vowelStrings(self, words: List[str], left: int, right: int) -> int:
        vowel = "aeiou"
        ans = 0
        for i in range(left, right + 1):
            if words[i][0] in vowel and words[i][-1] in vowel:
                ans += 1
        return ans
