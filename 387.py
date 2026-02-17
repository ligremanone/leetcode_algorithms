from typing import List


# https://leetcode.com/problems/first-unique-character-in-a-string/description/
class Solution:
    def firstUniqChar(self, s: str) -> int:
        ans = {}
        for i in s:
            ans[i] = ans.get(i, 0) + 1
        for i in range(len(s)):
            if ans.get(s[i]) == 1:
                return i
        return -1
